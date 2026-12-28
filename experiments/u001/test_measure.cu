#include "measure.cuh"
#include <iostream>
#include <chrono>

using namespace universe;

Snapshot grid(int side, int dimensions) {
    Snapshot g;
    int n = 1;
    for (int d = 0; d < dimensions; ++d) n *= side;
    for (int v = 0; v < n; ++v) {
        g.offsets.push_back(int(g.neighbors.size()));
        for (int stride = 1; stride < n; stride *= side) {
            int x = (v / stride) % side;
            g.neighbors.push_back(v + (x ? -1 : side-1) * stride);
            g.neighbors.push_back(v + (x+1 < side ? 1 : 1-side) * stride);
        }
    }
    g.offsets.push_back(int(g.neighbors.size()));
    return g;
}

Snapshot star(int n) {
    Snapshot g;
    g.offsets.push_back(0);
    for (int v = 1; v < n; ++v) g.neighbors.push_back(v);
    for (int v = 1; v < n; ++v) {
        g.offsets.push_back(int(g.neighbors.size()));
        g.neighbors.push_back(0);
    }
    g.offsets.push_back(int(g.neighbors.size()));
    return g;
}

int main(int argc, char **argv) {
    cudaDeviceProp dev{};
    checked(cudaGetDeviceProperties(&dev, 0));
    std::cout << dev.name << '\n';
    Accelerator gpu;
    Random probes{18, 91, 21};
    int64_t values = 0;
    auto check = [&](const Snapshot &g, int count) {
        auto roots = probes.sample(g.size(), count);
        roots.push_back(0);
        roots.push_back(0); // Two markers at the same site.
        roots.push_back(g.size()-1);
        auto start = std::chrono::steady_clock::now();
        auto actual = gpu.run(g, roots);
        auto finish = std::chrono::steady_clock::now();
        for (int repeat = 0; repeat < 2; ++repeat)
            if (actual != gpu.run(g, roots)) throw std::runtime_error("GPU ordering");
        if (actual != reference(g, roots)) throw std::runtime_error("CPU mismatch");
        values += int64_t(actual.size());
        std::cout << g.size() << " sites " << roots.size() << " sources " << actual.size()
                  << " integers matched, GPU first pass "
                  << std::chrono::duration<double>(finish-start).count() << " s" << std::endl;
    };
    check(Network(Path, 1).snapshot(1), 1);
    check(Network(Path, 8193).snapshot(2), 40);
    check(star(12001), 90);
    check(grid(512, 1), 20);
    check(grid(80, 2), 64);
    check(grid(32, 3), 64);
    for (Rule rule : {Leaf, Share, Transfer, Both}) {
        Network net(Tree, 31);
        Random rng{700, unsigned(rule)};
        for (int i = 0; i < 4096; ++i) net.update(rule, rng.draw(100) < 75, rng);
        check(net.snapshot(31), 96);
    }
    Network net(Path, 127);
    Random rng{701};
    int limit = argc == 2 ? std::stoi(argv[1]) : 65536;
    while (net.size() < limit) net.update(Both, rng.draw(100) < 95, rng);
    check(net.snapshot(127), 380);
    std::cout << values << " integers verified, 3 identical GPU searches per graph\n";
}
