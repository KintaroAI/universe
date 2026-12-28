// U-003a.02. A local ledger in half-sites with an independent full-search check.
#include "../u002/matches.hpp"
#include "../u001/bfs.hpp"
#include <iostream>
#include <sstream>

using namespace patterns;
constexpr int limit = 3;
using Counts = std::array<int,limit+1>;

struct Ball {
    std::vector<int> sites, d;
    Counts count{};

    int depth(int v) const { return v<int(d.size()) ? d[v] : limit+1; }

    void rebuild(const Network &g, int center) {
        for (int v : sites) d[v] = limit+1;
        d.resize(g.births(), limit+1);
        sites.clear();
        sites.push_back(center);
        d[center] = 0;
        count.fill(0);
        for (size_t i=0; i<sites.size(); ++i) {
            int v = sites[i];
            ++count[d[v]];
            if (d[v] == limit) continue;
            g.visit_neighbors(v, [&](int x) {
                if (d[x] > limit) {
                    d[x] = d[v]+1;
                    sites.push_back(x);
                }
            });
        }
        std::partial_sum(count.begin(), count.end(), count.begin());
    }

    void verify(const Network &g, int center) const {
        Snapshot snapshot = g.snapshot(0);
        auto ids = g.live_ids();
        Search full(g.size());
        full.run(snapshot, int(std::find(ids.begin(), ids.end(), center)-ids.begin()));
        for (int i=0; i<g.size(); ++i)
            assert(depth(ids[i]) == std::min(full.distance[i], limit+1));
        for (int r=0; r<=limit; ++r) assert(full.ball(r) == count[r]);
    }
};

struct Ledger {
    int center;
    Ball old, next;
    Counts initial, births{}, deaths{}, entries{}, exits{}, cross_births{}, cross_deaths{};
    explicit Ledger(const Network &net, int v) : center(v) {
        old.rebuild(net, center);
        initial = old.count;
    }

    void update(const Network &g, Event e) {
        int a=old.depth(e.v), b=old.depth(e.x), child=g.births()-1;
        // No old path of length <= limit uses either endpoint. The new
        // child or merged vertex cannot be reached within the radius either.
        if (a>limit && b>limit) return;
        if (!e.split && center == e.x) center = e.v;
        next.rebuild(g, center);

        Counts in{}, out{};
        // Entries from the new graph. The child inherits its parent,
        // and the merged site inherits one half of each endpoint.
        for (int v : next.sites) {
            int left = e.split && v==child ? a : old.depth(v);
            int right = !e.split && v==e.v ? b : left;
            for (int r=next.depth(v); r<=limit; ++r)
                in[r] += (left>r) + (right>r);
        }
        // Departures from the old graph. Count the parent's copy
        // separately, and halve the merging endpoints' contributions.
        for (int v : old.sites) {
            int target = !e.split && v==e.x ? e.v : v;
            int units = !e.split && (v==e.x || v==e.v) ? 1 : 2;
            for (int r=old.depth(v); r<next.depth(target); ++r) out[r] += units;
        }
        if (e.split)
            for (int r=a; r<next.depth(child); ++r) out[r] += 2;

        for (int r=0; r<=limit; ++r) {
            int plus = e.split ? 2*(a<=r) : 0;
            int minus = e.split ? 0 : (a<=r)+(b<=r);
            assert(2*(next.count[r]-old.count[r]) == plus-minus+in[r]-out[r]);
            assert(e.split ? !in[r] : !out[r]);
            births[r] += plus;
            deaths[r] += minus;
            entries[r] += in[r];
            exits[r] += out[r];
            if ((a<=r) != (b<=r)) {
                cross_births[r] += e.split;
                cross_deaths[r] += !e.split;
            }
        }
        std::swap(old, next);
    }

    void write(std::ostream &out, unsigned id, bool support, int attempts) const {
        for (int r=0; r<=limit; ++r) {
            assert(2*(old.count[r]-initial[r]) == births[r]-deaths[r]+entries[r]-exits[r]);
            out << id << ',' << support << ',' << attempts << ',' << r << ',' << initial[r]
                << ',' << old.count[r] << ',' << births[r] << ',' << deaths[r]
                << ',' << entries[r] << ',' << exits[r] << ',' << cross_births[r]
                << ',' << cross_deaths[r] << '\n';
        }
    }
};

std::string run(unsigned id, Selection selection, bool verify) {
    int n = verify ? 512 : 8192;
    World world(id, selection);
    auto &net = world.net;
    world.grow(n);
    Sample sample = select_pairs(net, id, 1);
    if (sample.pairs.empty()) throw std::runtime_error("no degree match");
    auto pair = sample.pairs.front();
    Ledger supported(net, pair.supported[0]), isolated(net, pair.isolated[0]);
    int steps = 0;
    while (net.size() < 4*n) {
        if (!net.edges()) throw std::runtime_error("post-detection collapse");
        Event e = net.update(Both, world.events.draw(100)<95, world.sites, selection);
        ++steps;
        for (auto ledger : {&supported,&isolated}) {
            ledger->update(net, e);
            if (verify) ledger->old.verify(net, ledger->center);
        }
    }
    std::ostringstream out;
    supported.write(out,id,true,steps);
    isolated.write(out,id,false,steps);
    return out.str();
}

int main(int argc, char **argv) {
    if (argc < 4 || argc > 5 || (argc == 5 && std::string(argv[4]) != "check")) {
        std::cerr << "usage: shells FIRST END_EXCLUSIVE uniform|weighted [check]\n";
        return 2;
    }
    int first=std::stoi(argv[1]), last=std::stoi(argv[2]);
    std::string arm=argv[3];
    if (first<0 || first>=last || (arm!="uniform" && arm!="weighted")) return 2;
    Selection mode = arm=="weighted" ? Selection::Redundancy : Selection::Edge;
    std::cout << "id,support,steps,r,initial,final,birth2,death2,in2,out2,split_cross,merge_cross\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int i=first; i<last; ++i) {
        auto rows = run(unsigned(i), mode, argc==5);
        #pragma omp ordered
        std::cout << rows;
    }
    return !std::cout;
}
