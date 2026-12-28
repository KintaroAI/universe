// One device per process, with an atomic claim on each matched ID.
#pragma once
#include "measure.cuh"
#include <chrono>
#include <filesystem>
#include <iostream>

using namespace universe;
namespace fs = std::filesystem;

template<class Runner>
int run_queue(int argc, char **argv, Runner execute) {
    if (argc != 6) {
        std::cerr << "usage: " << argv[0] << " FIRST END_EXCLUSIVE LAST_POWER OUTPUT cpu|gpu\n";
        return 2;
    }
    unsigned first = std::stoul(argv[1]), end = std::stoul(argv[2]);
    int power = std::stoi(argv[3]);
    fs::path out(argv[4]);
    std::string backend(argv[5]);
    if (first >= end || power < 12 || power > 20 || power % 2 ||
        (backend != "cpu" && backend != "gpu") || !fs::is_directory(out))
        return 2;
    Accelerator device;
    Accelerator *gpu = backend == "cpu" ? nullptr : &device;
    if (gpu) {
        cudaDeviceProp info{};
        checked(cudaGetDeviceProperties(&info, 0));
        std::cout << info.name << std::endl;
    }
    // An atomic mkdir claims a whole matched ID on either worker.
    #pragma omp parallel for schedule(dynamic)
    for (unsigned id = first; id < end; ++id) {
        const auto path = out/std::to_string(id);
        if (!fs::create_directory(path)) continue;
        auto start = std::chrono::steady_clock::now();
        execute(id, power, path, gpu);
        double sec = std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
        if (!fs::create_directory(path/"done")) throw std::runtime_error("cannot finish");
        #pragma omp critical
        std::cout << id << ' ' << sec << std::endl;
    }
    return 0;
}
