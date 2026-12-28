// Common output format for size-controlled measurements.
#pragma once
#include "measure.cuh"
#include <filesystem>
#include <fstream>
#include <iostream>
#include <sstream>

using namespace universe;
namespace fs = std::filesystem;

constexpr int initial = 127;
constexpr int probes = 256;

struct Log {
    std::ostringstream stats, markers, balls;

    Log() {
        stats << "size,steps,edges,splits,fallback,max_degree\n";
        markers << "size,id,site";
        for (int j = 0; j < initial; ++j) markers << ",d" << j;
        markers << '\n';
        balls << "size,site,degree,ecc,probe_sum";
        for (int j = 0; j < ball_columns; ++j) balls << ",B" << (1<<j);
        balls << '\n';
    }

    void save(const fs::path &dir) const {
        if (!fs::create_directory(dir)) throw std::runtime_error(dir.string());
        using Record = std::pair<const char*, const std::ostringstream*>;
        for (auto [name, stream] : {Record{"stats", &stats}, Record{"markers", &markers},
                                    Record{"balls", &balls}}) {
            std::ofstream out(dir/(std::string(name) + ".csv"));
            out << stream->str();
            out.close();
            if (!out) throw std::runtime_error("write failed");
        }
    }
};

void observe(Log &log, const Network &net, int steps, unsigned code, unsigned p,
             unsigned id, Accelerator *gpu,
             const std::vector<int> &locations) {
    int n = net.size();
    Snapshot g = net.snapshot(initial, locations);
    Random sample{code, initial, p, id, Both + 5, unsigned(n)};
    auto sites = sample.sample(n, probes);
    std::vector<int> roots = g.markers;
    roots.insert(roots.end(), sites.begin(), sites.end());
    auto rows = gpu ? gpu->run(g, roots) : reference(g, roots);
    int k = int(roots.size()), max_degree = 0;
    for (int i = 0; i < n; ++i) max_degree = std::max(max_degree, g.degree(i));
    log.stats << n << ',' << steps << ',' << net.edges() << ',' << net.splits
              << ',' << net.fallback << ',' << max_degree << '\n';
    for (int i = 0; i < k; ++i) {
        auto row = rows.data() + i * width(k);
        if (row[i] != 0 || row[k] < 1) throw std::runtime_error("invalid BFS result");
        for (int j = 0; j < i; ++j)
            if (row[j] < 0 || row[j] != rows[j*width(k)+i])
                throw std::runtime_error("asymmetric distances");
        if (i < initial) {
            log.markers << n << ',' << i << ',' << roots[i];
            for (int j = 0; j < initial; ++j) log.markers << ',' << row[j];
            log.markers << '\n';
        } else {
            int64_t sum = std::accumulate(row + initial, row + k, int64_t(0));
            log.balls << n << ',' << roots[i] << ',' << g.degree(roots[i]) << ','
                      << row[k] << ',' << sum;
            for (int j = 0; j < ball_columns; ++j) log.balls << ',' << row[k+1+j];
            log.balls << '\n';
        }
    }
}
