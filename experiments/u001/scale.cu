// U-001e.01. Each output directory is one complete independent trial.
#include "measure.cuh"
#include <filesystem>
#include <fstream>
#include <iostream>
#include <sstream>

using namespace universe;
namespace fs = std::filesystem;

constexpr int initial = 127;
constexpr int probes = 256;
enum class Arm { Control, Parent, Periodic, Inheritance };

struct Trial {
    Shape shape;
    unsigned p, id;

    std::string key() const {
        return std::string(name(shape)) + "-" + std::to_string(p) + "-" + std::to_string(id);
    }
};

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

void observe(Log &log, const Network &net, int steps, Trial trial, Accelerator *gpu,
             const std::vector<int> &locations) {
    int n = net.size();
    Snapshot g = net.snapshot(initial, locations);
    Random sample{unsigned(trial.shape), initial, trial.p, trial.id, Both + 5, unsigned(n)};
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

void run(Trial trial, int last, const fs::path &dir, Accelerator *gpu, Arm arm) {
    auto [shape, p, id] = trial;
    Network net(shape, initial);
    Random events{unsigned(shape), initial, p, id, 0};
    Random sites{unsigned(shape), initial, p, id, Both + 1};
    Random coins{unsigned(shape), initial, p, id, 9};
    std::vector<int> locations;
    if (arm == Arm::Inheritance) {
        locations.resize(initial);
        std::iota(locations.begin(), locations.end(), 0);
    }
    int period = 100 / (100 - int(p));
    int phase = arm == Arm::Periodic ? events.draw(period) : 0;
    Log log;
    int steps = 0;
    for (int size = 4096; size <= last; size *= 4) {
        while (net.size() < size && net.edges() && steps < 4 * last) {
            bool split = arm == Arm::Periodic ? (steps+phase)%period != 0
                                              : unsigned(events.draw(100)) < p;
            Event e = net.update(Both, split, sites, arm == Arm::Parent);
            if (arm == Arm::Inheritance) {
                if (!split) std::replace(locations.begin(), locations.end(), e.x, e.v);
                else if (coins.draw(2))
                    std::replace(locations.begin(), locations.end(), e.v, initial+net.splits-1);
            }
            ++steps;
        }
        if (net.size() < size) {
            std::cerr << "Stopped at " << net.size() << " for " << trial.key() << '\n';
            break;
        }
        observe(log, net, steps, trial, gpu, locations);
    }
    auto temp = dir / (trial.key() + ".partial");
    log.save(temp);
    fs::rename(temp, dir / trial.key());
}

int main(int argc, char **argv) {
    if (argc < 6 || argc > 8) {
        std::cerr << "usage: scale FIRST END_EXCLUSIVE STRIDE LAST_POWER OUTPUT "
                     "[cpu] [parent|periodic|inheritance]\n";
        return 2;
    }
    unsigned first = std::stoul(argv[1]), end = std::stoul(argv[2]), stride = std::stoul(argv[3]);
    int power = std::stoi(argv[4]);
    fs::path out(argv[5]);
    if (first >= end || !stride || power < 12 || power > 20 || power % 2 || !fs::is_directory(out))
        return 2;
    Accelerator device;
    Accelerator *gpu = &device;
    Arm arm = Arm::Control;
    for (int j = 6; j < argc; ++j) {
        std::string arg(argv[j]);
        if (arg == "cpu") gpu = nullptr;
        else if (arg == "parent") arm = Arm::Parent;
        else if (arg == "periodic") arm = Arm::Periodic;
        else if (arg == "inheritance") arm = Arm::Inheritance;
        else return 2;
    }
    if (gpu) {
        cudaDeviceProp info{};
        checked(cudaGetDeviceProperties(&info, 0));
        std::cout << info.name << std::endl;
    }
    std::vector<Trial> jobs;
    for (unsigned id = first; id < end; id += stride)
        for (Shape shape : {Path, Tree})
            for (unsigned p : {80u, 95u}) {
                Trial trial{shape, p, id};
                if (fs::exists(out/trial.key())) return 2;
                jobs.push_back(trial);
            }
    #pragma omp parallel for schedule(dynamic)
    for (int i = 0; i < int(jobs.size()); ++i) {
        run(jobs[i], 1 << power, out, gpu, arm);
        #pragma omp critical
        std::cout << jobs[i].key() << std::endl;
    }
}
