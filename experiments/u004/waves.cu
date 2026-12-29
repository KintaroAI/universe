// U-004a.05. Advance the local shortage memory on a cube of unit cells.
// The only inputs are the coefficients, sparse losses and read addresses.
// Compile as plain C++ with -x c++ -fopenmp, or as CUDA with nvcc.
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

#ifdef __CUDACC__
#include <cuda_runtime.h>
#define BOTH __host__ __device__
#else
#define BOTH
#endif

using std::vector;

void require(bool ok, const char* message) {
    if (!ok) throw std::runtime_error(message);
}

struct Grid {
    int width;
    double keep, gain;
};

struct Entry {
    int index;
    double amount;
};

template<bool extended>
BOTH inline double update(const Grid g, const double* p, double lag, int i) {
    int n = g.width, nn = n*n;
    double a = p[i-1]+p[i+1], b = p[i-n]+p[i+n], c = p[i-nn]+p[i+nn];
    double lap = (a+b+c) - 6*p[i];
    if (extended) {
        double xy = (p[i-n-1]+p[i-n+1]) + (p[i+n-1]+p[i+n+1]);
        double xz = (p[i-nn-1]+p[i-nn+1]) + (p[i+nn-1]+p[i+nn+1]);
        double yz = (p[i-nn-n]+p[i-nn+n]) + (p[i+nn-n]+p[i+nn+n]);
        lap = (2*lap + ((xy+xz+yz) - 12*p[i]))/6;
    }
    return ((1+g.keep)*p[i] - g.keep*lag) + g.gain*lap;
}

#ifdef __CUDACC__

void gpu(cudaError_t error) {
    if (error != cudaSuccess) throw std::runtime_error(cudaGetErrorString(error));
}

template<class T>
struct Buffer {
    T* data = nullptr;
    explicit Buffer(size_t n) {
        if (n) gpu(cudaMalloc(&data, n*sizeof(T)));
    }
    explicit Buffer(const vector<T>& input) : Buffer(input.size()) {
        if (data) gpu(cudaMemcpy(data, input.data(), input.size()*sizeof(T),
                                 cudaMemcpyHostToDevice));
    }
    Buffer(const Buffer&) = delete;
    Buffer& operator=(const Buffer&) = delete;
    ~Buffer() { if (data) cudaFree(data); }
};

template<bool extended>
__global__ void evolve(Grid g, int offset, int w, const double* p, double* lag) {
    int x = blockIdx.x * blockDim.x + threadIdx.x;
    int y = blockIdx.y * blockDim.y + threadIdx.y;
    int z = blockIdx.z * blockDim.z + threadIdx.z;
    if (x >= w || y >= w || z >= w) return;
    int i = x+offset + g.width * (y+offset + g.width*(z+offset));
    lag[i] = update<extended>(g, p, lag[i], i);
}

__global__ void inject(double* p, double gain, const Entry* entries, int lo, int hi) {
    int i = lo + blockIdx.x*blockDim.x + threadIdx.x;
    if (i < hi) p[entries[i].index] += entries[i].amount*gain;
}

__global__ void sample(const double* p, const int* pos, double* output, int lo, int hi) {
    int i = lo + blockIdx.x*blockDim.x + threadIdx.x;
    if (i < hi) output[i] = p[pos[i]];
}
#endif

struct Input {
    int wall, steps, stencil, span = 0;
    Grid grid{};
    vector<Entry> source;
    vector<int> reads, src_off, read_off;

    explicit Input(std::istream& in) {
        int nsrc, nread;
        double dt, speed, damp;
        require(bool(in >> wall >> steps >> stencil >> dt >> speed >> damp >> nsrc >> nread),
                "missing header");
        require(wall > 1 && wall <= 620 && steps > 0 && steps <= 1000000, "mesh size");
        require(stencil == 7 || stencil == 19, "stencil");
        require(nsrc >= 0 && nsrc < 50000000 && nread > 0 && nread < 50000000, "counts");
        require(dt > 0 && speed > 0 && damp >= 0 && std::isfinite(damp*dt), "coefficients");
        double alpha = dt*dt*speed*speed;
        require(alpha*(stencil == 7 ? 6 : 4) < 2, "stability");
        double m = 1+damp*dt/2;
        grid = {2*wall+1, (2-m)/m, alpha/m};
        src_off.assign(steps+2, 0);
        read_off.assign(steps+2, 0);
        for (bool loss : {true, false}) {
            int last_t = -1, last_i = -1;
            for (int e = 0; e < (loss ? nsrc : nread); ++e) {
                int t, x, y, z;
                require(bool(in >> t >> x >> y >> z), "missing event");
                require(t >= 0 && t <= steps - int(loss), "time");
                for (int k : {x, y, z})
                    require(k >= -wall+int(loss) && k <= wall-int(loss), "cell");
                int i = x+wall + grid.width * (y+wall + grid.width*(z+wall));
                require(t > last_t || (t == last_t && i > last_i), "order or duplicate");
                last_t = t;
                last_i = i;
                if (loss) {
                    double value;
                    require(bool(in >> value) && std::isfinite(value), "source");
                    span = std::max({span, std::abs(x), std::abs(y), std::abs(z)});
                    source.push_back({i, value});
                    ++src_off[t+1];
                } else {
                    reads.push_back(i);
                    ++read_off[t+1];
                }
            }
        }
        std::string extra;
        require(!(in >> extra), "unexpected event");
        for (int i = 1; i <= steps+1; ++i) {
            src_off[i] += src_off[i-1];
            read_off[i] += read_off[i-1];
        }
    }
};

template<bool extended> void simulate(const Input& in, vector<double>& output) {
    Grid grid = in.grid;
    const size_t size = size_t(grid.width)*grid.width*grid.width;
#ifdef __CUDACC__
    cudaDeviceProp props{};
    gpu(cudaGetDeviceProperties(&props, 0));
    size_t free, total;
    gpu(cudaMemGetInfo(&free, &total));
    const size_t bytes = 2*size*sizeof(double) + in.source.size()*sizeof(Entry)
                         + in.reads.size()*(sizeof(int)+sizeof(double));
    require(bytes + (size_t(1)<<30) < free, "insufficient GPU memory");
    std::cerr << props.name << " bytes=" << bytes;
    Buffer<double> a(size), b(size), out(output.size());
    Buffer<Entry> src(in.source);
    Buffer<int> pos(in.reads);
    double* p = a.data;
    double* lag = b.data;
    gpu(cudaMemset(p, 0, size*sizeof(double)));
    gpu(cudaMemset(lag, 0, size*sizeof(double)));
#else
    std::cerr << "CPU cells=" << size;
    vector<double> a(size, 0), b(size, 0);
    double* p = a.data();
    double* lag = b.data();
#endif
    std::uint64_t cells = 0;
    for (int t = 0; t <= in.steps; ++t) {
        int r = in.read_off[t], end = in.read_off[t+1];
#ifdef __CUDACC__
        if (end > r) sample<<<(end-r+255)/256,256>>>(p, pos.data, out.data, r, end);
#else
        for (int j = r; j < end; ++j) output[j] = p[in.reads[j]];
#endif
        if (t == in.steps) break;
        // The disturbance cannot leave this coordinate box in the elapsed updates.
        int half = std::min(in.wall-1, in.span+t);
        int w = 2*half+1, offset = in.wall-half;
        cells += std::uint64_t(w)*w*w;
        int s = in.src_off[t], finish = in.src_off[t+1];
#ifdef __CUDACC__
        dim3 threads(32, 4, 2), blocks((w+31)/32, (w+3)/4, (w+1)/2);
        evolve<extended><<<blocks,threads>>>(grid, offset, w, p, lag);
        if (finish > s)
            inject<<<(finish-s+255)/256,256>>>(lag, grid.gain, src.data, s, finish);
        gpu(cudaGetLastError());
#else
        #pragma omp parallel for collapse(2) schedule(static)
        for (int z = offset; z < w+offset; ++z)
            for (int y = offset; y < w+offset; ++y) {
                int first = offset + grid.width*(y + grid.width*z);
                for (int i = first; i < first+w; ++i)
                    lag[i] = update<extended>(grid, p, lag[i], i);
            }
        for (int j = s; j < finish; ++j)
            lag[in.source[j].index] += grid.gain*in.source[j].amount;
#endif
        std::swap(p, lag);
    }
#ifdef __CUDACC__
    gpu(cudaGetLastError());
    gpu(cudaMemcpy(output.data(), out.data, output.size()*sizeof(double),
                   cudaMemcpyDeviceToHost));
#endif
    std::cerr << " updates=" << cells;
}

int main() {
    try {
        std::ios::sync_with_stdio(false);
        std::cin.tie(nullptr);
        Input in(std::cin);
        vector<double> result(in.reads.size());
        auto start = std::chrono::steady_clock::now();
        if (in.stencil == 7) simulate<false>(in, result);
        else simulate<true>(in, result);
        double secs = std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
        std::cerr << " side=" << in.grid.width << " steps=" << in.steps
                  << " rule=" << in.stencil << " inputs=" << in.source.size()
                  << " samples=" << result.size() << " seconds=" << secs << '\n';
        for (double x : result) require(std::isfinite(x), "nonfinite output");
        require(std::fwrite(result.data(), sizeof(double), result.size(), stdout) == result.size(),
                "output failure");
    } catch (const std::exception& e) {
        std::cerr << "local solver: " << e.what() << '\n';
        return 1;
    }
}
