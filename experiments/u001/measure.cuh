// Exact, independent breadth-first searches on a fixed compact adjacency.
// One block per source. Rows contain distances to all selected sites,
// eccentricity, and B(1), B(2), ... B(4096). All counts fit in int32.
#pragma once

#include "bfs.hpp"
#include <cuda_runtime.h>
#include <mutex>
#include <stdexcept>

namespace universe {
constexpr int ball_columns = 13;
inline int width(int sources) { return sources + 1 + ball_columns; }

inline std::vector<int> reference(const Snapshot &g, const std::vector<int> &roots,
                                  std::vector<int> *labels=nullptr) {
    int k = int(roots.size());
    std::vector<int> result(k * width(k));
    if (labels) labels->resize(size_t(k)*g.size());
    Search bfs(g.size());
    for (int i = 0; i < k; ++i) {
        int *out = result.data() + i * width(k);
        bfs.run(g, roots[i]);
        if (labels) std::copy(bfs.distance.begin(), bfs.distance.end(),
                              labels->begin()+size_t(i)*g.size());
        for (int j = 0; j < k; ++j) out[j] = bfs.distance[roots[j]];
        out[k] = bfs.eccentricity;
        for (int p = 0; p < ball_columns; ++p) out[k+1+p] = bfs.ball(1 << p);
    }
    return result;
}

__global__ void search_kernel(const int *offsets, const int *neighbors, int n,
                              const int *roots, int k, int *seen, int *queue, int *rows) {
    int i = blockIdx.x, tid = threadIdx.x;
    int *dist = seen + size_t(i) * n;
    int *order = queue + size_t(i) * n;
    int *out = rows + i * (k + 1 + ball_columns);
    __shared__ int tail;
    if (tid == 0) {
        tail = 1;
        order[0] = roots[i];
        dist[roots[i]] = 0;
    }
    __syncthreads();
    int first = 0, end = 1, depth = 0, column = 0;
    while (end < n && end > first) {
        // All threads read the same [first,end) frontier. The second
        // barrier prevents appends before every thread has copied tail.
        ++depth;
        for (int j = first + tid; j < end; j += blockDim.x) {
            int v = order[j];
            for (int off = offsets[v]; off < offsets[v+1]; ++off) {
                int u = neighbors[off];
                if (atomicCAS(dist + u, -1, depth) == -1)
                    order[atomicAdd(&tail, 1)] = u;
            }
        }
        __syncthreads();
        first = end;
        end = tail;
        if (column < ball_columns && depth == (1 << column)) {
            if (tid == 0) out[k + 1 + column] = end;
            ++column;
        }
        __syncthreads();
    }
    if (tid == 0) {
        out[k] = end == n ? depth : -1;
        for (int p = column; p < ball_columns; ++p) out[k + 1 + p] = end;
    }
    for (int j = tid; j < k; j += blockDim.x) out[j] = dist[roots[j]];
}

inline void checked(cudaError_t status) {
    if (status != cudaSuccess) throw std::runtime_error(cudaGetErrorString(status));
}

class Buffer {
    size_t allocated = 0;
public:
    int *device = nullptr;
    Buffer() = default;
    Buffer(const Buffer &) = delete;
    Buffer &operator=(const Buffer &) = delete;
    ~Buffer() { if (device) cudaFree(device); }

    void reserve(size_t count) {
        if (count <= allocated) return;
        if (device) checked(cudaFree(device));
        device = nullptr;
        checked(cudaMalloc(&device, count * sizeof(int)));
        allocated = count;
    }

    void upload(const std::vector<int> &source) {
        if (source.empty()) return;
        reserve(source.size());
        checked(cudaMemcpy(device, source.data(), source.size()*sizeof(int), cudaMemcpyHostToDevice));
    }
};

// Several host workers can grow graphs concurrently. Share one set of
// reusable work arrays on the single visible GPU.
class Accelerator {
    std::mutex lock;
    Buffer offsets, neighbors, sources, seen, queue, rows;
public:
    std::vector<int> run(const Snapshot &g, const std::vector<int> &roots,
                                  std::vector<int> *labels=nullptr) {
        std::lock_guard<std::mutex> guard(lock);
        int k = int(roots.size());
        std::vector<int> result(k * width(k));
        size_t work = size_t(k) * g.size();
        offsets.upload(g.offsets);
        neighbors.upload(g.neighbors);
        sources.upload(roots);
        seen.reserve(work);
        queue.reserve(work);
        rows.reserve(result.size());
        checked(cudaMemset(seen.device, 0xff, work * sizeof(int)));
        search_kernel<<<k, 128>>>(offsets.device, neighbors.device, g.size(),
                                  sources.device, k, seen.device, queue.device, rows.device);
        checked(cudaGetLastError());
        checked(cudaMemcpy(result.data(), rows.device, result.size() * sizeof(int),
                           cudaMemcpyDeviceToHost));
        if (labels) {
            labels->resize(work);
            checked(cudaMemcpy(labels->data(), seen.device, work*sizeof(int),
                               cudaMemcpyDeviceToHost));
        }
        return result;
    }
};
}  // namespace universe
