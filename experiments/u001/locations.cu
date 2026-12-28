// U-001g.07. Hold every accepted event time fixed and replace only the
// contraction draws. Also compare expected one-step drift on the same state.
#include "device_queue.cuh"
#include "fair.hpp"
#include "../u005/rate.hpp"
#include <fstream>
#include <iomanip>

constexpr int initial = 127;

struct Replay {
    Network net;
    Random sites, share, merges;
    bool sham;

    Replay(const Process &s, unsigned id, bool sham)
        : net(s.net), sites(s.sites), share(s.share), merges{62,id,4}, sham(sham) {}

    void advance(const Process &s, Event e) {
        if (!net.edges()) {
            if (e.split) net.split_singleton();
        } else {
            int i = sites.draw(net.edges());
            bool flip = sites.draw(2);
            if (e.v != -1) {
                if (!e.split && !sham) {
                    i = merges.draw(net.edges());
                    flip = merges.draw(2);
                }
                auto action = net.propose(e.split, false, i, flip, share);
                if (sham && (action.v != e.v || action.x != e.x || action.y != e.y))
                    throw std::logic_error("sham draw changed");
            }
        }
        if (net.size() != s.net.size() || net.births() != s.net.births())
            throw std::logic_error("history mismatch");
    }
};

void measure(std::ofstream &out, const char *arm, const Process &s, const Snapshot &g,
             Accelerator *gpu, bool inverse) {
    std::vector<int> labels;
    auto ptr = inverse ? &labels : nullptr;
    auto rows = gpu ? gpu->run(g, g.markers, ptr) : reference(g, g.markers, ptr);
    int64_t sum = 0;
    int coincident = 0, maximum = 0;
    for (int i = 0; i < initial; ++i) {
        auto row = rows.data()+i*width(initial);
        if (row[initial] < 0 || row[i] != 0) throw std::logic_error("invalid BFS");
        for (int j = i+1; j < initial; ++j) {
            if (row[j] < 0 || row[j] != rows[j*width(initial)+i])
                throw std::logic_error("asymmetric distance");
            sum += row[j];
            coincident += row[j] == 0;
        }
    }
    for (int v = 0; v < g.size(); ++v) maximum = std::max(maximum, g.degree(v));
    out << arm << ',' << g.size() << ',' << s.attempts << ',' << s.net.splits << ','
        << s.merges << ',' << g.neighbors.size()/2 << ',' << maximum << ',' << sum << ','
        << coincident;
    if (inverse) {
        auto weights = direction_weights(g);
        auto t = rate_totals(g, labels, &weights);
        if (sum != t.D || coincident != t.coincident)
            throw std::logic_error("distance sum mismatch");
        const auto allowed = std::accumulate(weights.begin(), weights.end(), int64_t(0));
        assert(!(allowed%2) && 3*allowed <= 4*int64_t(g.neighbors.size()));
        out << ',' << allowed/2 << ',' << t.M << ',' << t.S << ',' << t.twice_union
            << ',' << t.twice_common << ',' << t.negative;
    } else out << ",,,,,,";
    out << '\n';
}

void trial(unsigned id, int power, const fs::path &path, Accelerator *gpu, bool sham) {
    std::ofstream out(path/"paired.csv");
    out << std::setprecision(17)
        << "arm,n,t,splits,merges,m,max_degree,D,coincident,allowed,M,S,twice_U,twice_C,negative\n";
    Process s(Arm::Inverse, id);
    int last = 1<<power;
    while (s.attempts < 8*last && s.net.size() < initial) s.step();
    if (s.net.size() == initial) {
        Replay copy(s, id, sham);
        const auto marks = s.net.live_ids();
        for (int n = initial; n <= last; n = n == initial ? 4096 : 4*n) {
            while (s.attempts < 8*last && s.net.size() < n) {
                Event e = s.step();
                copy.advance(s, e);
            }
            if (s.net.size() < n) break;
            s.check();
            auto g = s.net.snapshot(initial, marks), h = copy.net.snapshot(initial, marks);
            if ((sham || n == initial) && (g.markers != h.markers || g.neighbors != h.neighbors ||
                                         g.offsets != h.offsets || s.net.live_ids() != copy.net.live_ids()))
                throw std::logic_error("sham graph mismatch");
            measure(out, "inverse", s, g, gpu, true);
            measure(out, "replay", s, h, gpu, false);
        }
    }
    s.check();
    out.close();
    std::ofstream stop(path/"stop.txt");
    stop << s.net.size() << ' ' << s.attempts << ' ' << s.net.splits << ' ' << s.merges << ' '
         << s.rejected << ' ' << s.empty << '\n';
    stop.close();
    if (!out || !stop) throw std::runtime_error("write failed");
}

int main(int argc, char **argv) {
    const bool sham = argc == 7 && std::string(argv[6]) == "sham";
    return run_queue(argc-sham, argv, [sham](unsigned id, int p, const fs::path &dir, Accelerator *gpu) {
        trial(id, p, dir, gpu, sham);
    });
}
