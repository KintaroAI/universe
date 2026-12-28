// U-001d.01. Four rules, paired event types, all original marker pairs.
#include "bfs.hpp"
#include <array>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>

using namespace universe;

struct Trial {
    Shape shape;
    Rule rule;
    unsigned n, p, id;
};

struct Totals {
    int64_t pairs = 0, coincident = 0, initial = 0, current = 0;
    void add(int a, int b) {
        ++pairs;
        coincident += b == 0;
        initial += a;
        current += b;
    }
};

std::ostream &operator<<(std::ostream &out, const Totals &t) {
    return out << ',' << t.pairs << ',' << t.coincident
               << ',' << t.initial << ',' << t.current << '\n';
}

struct Rows {
    std::ostringstream summary, bins, degrees, balls;
};

int initial_distance(Shape shape, int a, int b) {
    if (shape == Path) return b - a;
    int d = 0;
    while (a != b) {
        if (a < b) std::swap(a, b);
        a = (a - 1) / 2;
        ++d;
    }
    return d;
}

void observe(Rows &rows, const Network &net, Trial trial, unsigned horizon) {
    auto [shape, rule, n, p, id] = trial;
    Snapshot g = net.snapshot(n);
    int count = g.size();
    std::ostringstream key;
    key << name(shape) << ',' << n << ',' << p << ',' << name(rule)
        << ',' << id << ',' << horizon;
    std::string keystr = key.str();

    std::map<int, int> degrees;
    for (int i = 0; i < count; ++i) ++degrees[g.degree(i)];
    for (auto [degree, freq] : degrees)
        rows.degrees << keystr << ',' << degree << ',' << freq << '\n';

    Search search(count);
    Totals total;
    std::array<Totals, 10> bins{};
    for (unsigned a = 0; a + 1 < n; ++a) {
        search.run(g, g.markers[a]);
        for (unsigned b = a + 1; b < n; ++b) {
            int d0 = initial_distance(shape, a, b);
            int d1 = search.distance[g.markers[b]];
            total.add(d0, d1);
            bins.at(31 - __builtin_clz(unsigned(d0))).add(d0, d1);
        }
    }
    for (unsigned k = 0; k < bins.size(); ++k) {
        if (bins[k].pairs) rows.bins << keystr << ',' << (1 << k) << bins[k];
    }
    rows.summary << keystr << ',' << count << ',' << net.edges() << ','
                 << net.splits << ',' << net.fallback << total;

    Random probes{shape, n, p, id, unsigned(rule) + 5, horizon};
    for (int root : probes.sample(count, 32)) {
        search.run(g, root);
        rows.balls << keystr << ',' << root << ',' << search.eccentricity;
        for (int r = 1; r <= 128; r *= 2) rows.balls << ',' << search.ball(r);
        rows.balls << '\n';
    }
}

Rows run(Trial trial) {
    auto [shape, rule, n, p, id] = trial;
    Random events{shape, n, p, id, 0};
    Random sites{shape, n, p, id, unsigned(rule) + 1};
    Network net(shape, n);
    Rows rows;
    for (unsigned step = 1; step <= 16 * n; ++step) {
        if (net.edges()) net.update(rule, unsigned(events.draw(100)) < p, sites);
        if (step == n || step == 4 * n || step == 16 * n)
            observe(rows, net, trial, step / n);
    }
    return rows;
}

int main(int argc, char **argv) {
    if (argc != 4) {
        std::cerr << "usage: screen FIRST_ID END_EXCLUSIVE NEW_OUTPUT_DIRECTORY\n";
        return 2;
    }
    unsigned start = std::stoul(argv[1]), end = std::stoul(argv[2]);
    std::filesystem::path dir(argv[3]);
    if (start >= end || !std::filesystem::create_directory(dir)) return 2;
    std::ofstream summary(dir/"summary.csv"), bins(dir/"bins.csv"),
                  degrees(dir/"degrees.csv"), balls(dir/"balls.csv");
    std::string key = "shape,n,p,rule,id,t";
    std::string counts = ",pairs,coincident,initial,current\n";
    summary << key << ",vertices,edges,splits,fallback" << counts;
    bins << key << ",lower" << counts;
    degrees << key << ",degree,frequency\n";
    balls << key << ",origin,ecc,B1,B2,B4,B8,B16,B32,B64,B128\n";
    std::vector<Trial> jobs;
    for (unsigned id = start; id < end; ++id)
        for (unsigned n : {127u, 511u})
            for (Shape shape : {Path, Tree})
                for (unsigned p : {60u, 80u, 95u})
                    for (Rule rule : {Leaf, Share, Transfer, Both})
                        jobs.push_back({shape, rule, n, p, id});

    #pragma omp parallel for ordered schedule(dynamic)
    for (int i = 0; i < int(jobs.size()); ++i) {
        Rows rows = run(jobs[i]);
        #pragma omp ordered
        {
            summary << rows.summary.str();
            bins << rows.bins.str();
            degrees << rows.degrees.str();
            balls << rows.balls.str();
        }
    }
    for (auto stream : {&summary, &bins, &degrees, &balls}) {
        stream->close();
        if (!*stream) return 1;
    }
    std::cout << jobs.size() << " trials recorded in " << dir << '\n';
}
