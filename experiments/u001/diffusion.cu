// U-001e.05. One independent lazy walk per GPU thread on a frozen graph.
#include "measure.cuh"
#include <curand_kernel.h>
#include <array>
#include <chrono>
#include <fstream>
#include <iostream>

using namespace universe;
using Generator = curandStatePhilox4_32_10_t;
constexpr int columns = 13, length = 1 << (columns-1), words = length+32;

// Accept an equal number of random words per outcome. The multiply
// gives the outcome in its high bits. Only a low tail needs rejection.
__device__ unsigned draw(Generator &rng, unsigned bound) {
    for (;;) {
        uint64_t product = uint64_t(curand(&rng))*bound;
        unsigned low = unsigned(product);
        if (low >= bound || low >= (-bound)%bound) return unsigned(product >> 32);
    }
}

__global__ void walk(const int *offset, const int *adj, int n, uint64_t seed,
                     int *hits, int *masks) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    Generator rng;
    curand_init(seed, i, 0, &rng);
    int root = int(draw(rng, n)), v = root, mask = 0;
    for (int j = 0, t = 0; j < columns; ++j) {
        while (t < (1<<j)) {
            int start = offset[v], degree = offset[v+1] - start;
            int choice = int(draw(rng, 2 * degree));
            if (choice < degree) v = adj[start + choice];
            ++t;
        }
        unsigned same = __ballot_sync(0xffffffff, v == root);
        if (same && i%32 == 0) atomicAdd(hits+j, __popc(same));
        if (v == root) mask |= 1<<j;
    }
    if (masks) masks[i] = mask;
}

__global__ void random_inputs(uint64_t seed, unsigned *out) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    Generator rng;
    curand_init(seed, i, 0, &rng);
    for (int j = 0; j < words; ++j) out[j * gridDim.x * blockDim.x + i] = curand(&rng);
}

using Histogram = std::array<int,columns>;

// Recreate every validation walk from the same raw inputs on the host.
void verify(const Snapshot &g, uint64_t seed, int count, int *masks, const Histogram &hits) {
    Buffer input;
    input.reserve(words*count);
    random_inputs<<<count/128,128>>>(seed, reinterpret_cast<unsigned *>(input.device));
    checked(cudaGetLastError());
    std::vector<unsigned> data(count * words);
    std::vector<int> expected(count);
    checked(cudaMemcpy(data.data(), input.device, data.size()*sizeof(unsigned), cudaMemcpyDeviceToHost));
    checked(cudaMemcpy(expected.data(), masks, count*sizeof(int), cudaMemcpyDeviceToHost));
    Histogram tally{};
    for (int i = 0; i < count; ++i) {
        int j = 0;
        auto choice = [&](int bound) {
            while (j < words) {
                uint64_t x = uint64_t(data[i + count*(j++)]) * bound;
                if (uint32_t(x) >= (uint64_t(1)<<32)%bound) return int(x>>32);
            }
            throw std::runtime_error("validation input exhausted");
        };
        int origin = choice(g.size()), v = origin, mask = 0;
        for (int t = 1; t <= length; ++t) {
            int d = g.degree(v);
            int index = choice(2*d);
            if (index < d) v = g.neighbors[g.offsets[v]+index];
            if (!(t & (t-1)) && v == origin) {
                mask |= t;
                ++tally[__builtin_ctz(unsigned(t))];
            }
        }
        if (mask != expected[i]) throw std::runtime_error("walk mismatch");
    }
    if (tally != hits) throw std::runtime_error("tally mismatch");
}

Histogram measure(const Snapshot &g, uint64_t seed, int count, bool test=false) {
    Buffer offsets, adj, hits, masks;
    offsets.upload(g.offsets);
    adj.upload(g.neighbors);
    if (test) masks.reserve(count);
    hits.upload(std::vector<int>(columns, 0));
    walk<<<count/128,128>>>(offsets.device, adj.device, g.size(), seed, hits.device, masks.device);
    checked(cudaGetLastError());
    Histogram values{};
    checked(cudaMemcpy(values.data(), hits.device, columns*sizeof(int), cudaMemcpyDeviceToHost));
    if (test) verify(g, seed, count, masks.device, values);
    return values;
}

Snapshot grid(int dim) {
    int side = dim == 1 ? 4096 : dim == 2 ? 256 : 128;
    Snapshot g;
    int n = 1;
    for (int i = 0; i < dim; ++i) n *= side;
    for (int v = 0; v < n; ++v) {
        g.offsets.push_back(int(g.neighbors.size()));
        for (int s=1; s<n; s*=side) {
            int x = (v/s)%side;
            g.neighbors.push_back(v + s*(x == 0 ? side-1 : -1));
            g.neighbors.push_back(v + s*(x+1 == side ? 1-side : 1));
        }
    }
    g.offsets.push_back(int(g.neighbors.size()));
    return g;
}

void record(const Snapshot &g, unsigned kind, unsigned id, int count) {
    auto start = std::chrono::steady_clock::now();
    uint64_t seed = (uint64_t(id)<<32) | (uint64_t(kind)<<24) | g.size();
    auto hits = measure(g, seed, count);
    auto seconds = std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
    std::cout << kind << ',' << id << ',' << g.size() << ',' << count;
    for (int value : hits) std::cout << ',' << value;
    std::cout << std::endl;
    std::cerr << kind << ' ' << id << ' ' << g.size() << " walk seconds " << seconds << '\n';
}

void controls(int count, unsigned id) {
    Network irregular(Tree, 31);
    Random rng{88};
    for (int i = 0; i < 1600; ++i) irregular.update(Both, rng.draw(100)<85, rng);
    measure(irregular.snapshot(0), 11011, 4096, true);
    measure(Network(Path, 257).snapshot(0), 11012, 4096, true);
    std::cerr << "8192 CPU walk histories verified\n";
    for (int d = 1; d <= 3; ++d) record(grid(d), d, id, count);
}

void experiment(unsigned id, unsigned p, std::ostream &balls) {
    Network net(Path, 1);
    Random events{7, p, id, 0}, sites{7, p, id, Both+1};
    int last = p == 95 ? 1<<22 : 1<<20;
    int steps = 0;
    Accelerator gpu;
    for (int n = 65536; n <= last; n *= 4) {
        while (net.size() < n && steps < 4*last) {
            bool split = unsigned(events.draw(100)) < p;
            if (net.edges()) net.update(Both, split, sites);
            else if (split) net.split_singleton();
            ++steps;
        }
        if (net.size() < n) throw std::runtime_error("missed target");
        Snapshot g = net.snapshot(0);
        record(g, p, id, n == (1<<22) ? 1<<25 : 1<<23);
        Random probes{7, p, id, 8, unsigned(n)};
        auto roots = probes.sample(n, 256);
        auto rows = gpu.run(g, roots);
        for (int i=0; i<256; ++i) {
            int *row = rows.data() + i * width(256);
            if (row[256] < 0 || row[i]) throw std::runtime_error("invalid search");
            balls << p << ',' << id << ',' << n << ',' << steps << ',' << roots[i]
                  << ',' << std::accumulate(row, row+256, int64_t(0));
            for (int j=256; j<width(256); ++j) balls << ',' << row[j];
            balls << '\n';
        }
        balls.flush();
        if (!balls) throw std::runtime_error("ball output failed");
    }
}

int main(int argc, char **argv) {
    bool check = argc == 4 && std::string(argv[1]) == "controls";
    if (!check && (argc != 6 || std::string(argv[1]) != "graphs")) {
        std::cerr << "usage: diffusion controls LOG2_WALKS ID | graphs FIRST END STRIDE BALLS\n";
        return 2;
    }
    std::cout << "kind,id,size,walks";
    for (int j = 0; j < columns; ++j) std::cout << ",t" << (1<<j);
    std::cout << '\n';
    if (check) {
        int power = std::stoi(argv[2]);
        if (power < 7 || power > 28) return 2;
        controls(1<<power, std::stoul(argv[3]));
    } else {
        unsigned first=std::stoul(argv[2]), end=std::stoul(argv[3]), stride=std::stoul(argv[4]);
        if (!stride || first>=end) return 2;
        std::ofstream balls(argv[5]);
        balls << "p,id,size,attempts,root,sum,ecc";
        for (int j=0; j<ball_columns; ++j) balls << ",B" << (1<<j);
        balls << '\n';
        for (unsigned id=first; id<end; id+=stride)
            for (unsigned p : {80u, 95u, 100u})
                experiment(id, p, balls);
    }
    if (!std::cout) return 1;
}
