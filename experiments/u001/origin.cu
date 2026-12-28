// U-001f.02. Matched post-arrival histories with different starts.
#include "scale_log.cuh"

enum Start : unsigned { PreparedPath=0, PreparedTree=1, One=3, Pair=4, Bare=5 };
const char *label(Start type) {
    switch (type) {
        case PreparedPath: return "path";
        case PreparedTree: return "tree";
        case One: return "one";
        case Pair: return "pair";
        case Bare: return "bare";
    }
    throw std::runtime_error("invalid start");
}

struct Trial {
    Start type;
    unsigned p, id;
    std::string key() const {
        return std::string(label(type)) + "-" + std::to_string(p) + "-" + std::to_string(id);
    }
};

bool step(Network &net, Start type, unsigned p, Random &events, Random &sites) {
    if (!net.edges() && type == Bare) return false;
    bool split = unsigned(events.draw(100)) < p;
    if (net.edges()) net.update(Both, split, sites);
    else if (split) net.split_singleton();
    return true;
}

void save(const fs::path &path, const std::ostringstream &contents) {
    std::ofstream file(path);
    file << contents.str();
    file.close();
    if (!file) throw std::runtime_error("write failed");
}

void run(Trial trial, int last, const fs::path &dir, Accelerator *gpu) {
    auto [type, p, id] = trial;
    auto temp = dir/(trial.key()+".partial");
    bool prepared = type == PreparedPath || type == PreparedTree;
    Network net(type == PreparedTree ? Tree : Path, prepared ? initial : type == One ? 1 : 2);
    Random early{unsigned(type), initial, p, id, 0}, local{unsigned(type), initial, p, id, Both+1};
    int arrival = 0, returns = 0;
    while (net.size() < initial && arrival < 512) {
        int before = net.size();
        if (!step(net, type, p, early, local)) break;
        returns += before == 2 && net.size() == 1;
        ++arrival;
    }
    std::ostringstream start;
    start << "size,edges,attempts,returns\n" << net.size() << ',' << net.edges()
          << ',' << arrival << ',' << returns << '\n';
    Log log;
    if (net.size() == initial) {
        // The ordered list assigns compact marker numbers without changing links.
        auto locations = net.live_ids();
        Snapshot g = net.snapshot(initial, locations);
        auto distances = reference(g, g.markers);
        if (gpu && gpu->run(g, g.markers) != distances)
            throw std::runtime_error("initial distances disagree");
        std::ostringstream matrix;
        for (int i = 0; i < initial; ++i) {
            assert(g.markers[i] == i);
            for (int j = 0; j < initial; ++j)
                matrix << distances[i*width(initial)+j] << (j+1 == initial ? '\n' : ',');
        }
        net.splits = net.fallback = 0;
        Random events{6, initial, p, id, 0}, sites{6, initial, p, id, Both+1};
        int steps = 0;
        for (int size = 4096; size <= last; size *= 4) {
            while (net.size() < size && steps < 4 * last) {
                if (!step(net, type, p, events, sites)) break;
                ++steps;
            }
            if (net.size() != size) break;
            observe(log, net, steps, 6, p, id, gpu, locations);
        }
        log.save(temp);
        save(temp/"initial.csv", matrix);
    } else if (!fs::create_directory(temp)) {
        throw std::runtime_error("output exists");
    }
    save(temp/"arrival.csv", start);
    fs::rename(temp, dir/trial.key());
}

int main(int argc, char **argv) {
    if (argc < 6 || argc > 7 || (argc == 7 && std::string(argv[6]) != "cpu")) {
        std::cerr << "usage: origin FIRST END_EXCLUSIVE STRIDE LAST_POWER OUTPUT [cpu]\n";
        return 2;
    }
    unsigned first = std::stoul(argv[1]), end = std::stoul(argv[2]), stride = std::stoul(argv[3]);
    int power = std::stoi(argv[4]);
    fs::path out(argv[5]);
    if (first >= end || !stride || power < 12 || power > 20 || power % 2 || !fs::is_directory(out))
        return 2;
    Accelerator device;
    Accelerator *gpu = argc == 7 ? nullptr : &device;
    if (gpu) {
        cudaDeviceProp info{};
        checked(cudaGetDeviceProperties(&info, 0));
        std::cout << info.name << std::endl;
    }
    std::vector<Trial> jobs;
    for (unsigned id = first; id < end; id += stride)
        for (Start type : {PreparedPath, PreparedTree, One, Pair, Bare})
            for (unsigned p : {80u, 95u}) {
                Trial trial{type, p, id};
                if (fs::exists(out/trial.key())) return 2;
                jobs.push_back(trial);
            }
    #pragma omp parallel for schedule(dynamic)
    for (int i = 0; i < int(jobs.size()); ++i) {
        run(jobs[i], 1 << power, out, gpu);
        #pragma omp critical
        std::cout << jobs[i].key() << std::endl;
    }
}
