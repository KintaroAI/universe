// Select disjoint degree-matched triangles using the graph at detection only.
#pragma once
#include "../u001/network.hpp"
#include <array>
#include <map>

namespace patterns {
using namespace universe;
using Triple = std::array<int, 3>;
struct Match {
    Triple supported, isolated; // roles 0 and 1 form the supported edge
};
struct Sample {
    int isolated = 0, supported = 0, other = 0;
    std::vector<Match> pairs;
};

inline void shuffle_sites(std::vector<Triple> &v, Random &rng) {
    for (int i = int(v.size()); i > 1; --i) std::swap(v[i-1], v[rng.draw(i)]);
}

inline int common(const Snapshot &g, int a, int b) {
    int i = g.offsets[a], j = g.offsets[b], total = 0;
    while (i < g.offsets[a+1] && j < g.offsets[b+1]) {
        int u=g.neighbors[i], v=g.neighbors[j];
        total += u == v;
        i += u <= v;
        j += u >= v;
    }
    return total;
}

inline Sample select_pairs(const Network &net, unsigned id, int limit, bool inverse=false) {
    int n = net.size();
    Random rng{inverse ? 66u : 20u, id, 10, unsigned(n)};
    auto sites = net.live_ids();
    Snapshot g = net.snapshot(0);
    for (int v = 0; v < n; ++v) {
        std::sort(g.neighbors.begin()+g.offsets[v], g.neighbors.begin()+g.offsets[v+1]);
    }
    Sample sample;
    std::vector<Triple> candidates;
    std::map<Triple, std::vector<Triple>> controls;
    auto degrees = [&](Triple t) {
        Triple d{g.degree(t[0]), g.degree(t[1]), g.degree(t[2])};
        std::sort(d.begin(), d.end());
        return d;
    };
    for (int a = 0; a < n; ++a) {
        for (int i=g.offsets[a]; i<g.offsets[a+1]; ++i) {
            int b=g.neighbors[i];
            if (b <= a) continue;
            for (int j=i+1; j<g.offsets[a+1]; ++j) {
                int c=g.neighbors[j];
                if (!std::binary_search(g.neighbors.begin()+g.offsets[b],
                                        g.neighbors.begin()+g.offsets[b+1], c)) continue;
                bool ab=common(g, a, b)>1, ac=common(g, a, c)>1, bc=common(g, b, c)>1;
                if (ab+ac+bc == 0) {
                    controls[degrees({a,b,c})].push_back({a,b,c});
                    ++sample.isolated;
                } else if (ab+ac+bc == 1) {
                    candidates.push_back(ab ? Triple{a,b,c} : ac ? Triple{a,c,b} : Triple{b,c,a});
                    ++sample.supported;
                } else ++sample.other;
            }
        }
    }

    shuffle_sites(candidates, rng);
    for (auto &group : controls) shuffle_sites(group.second, rng);
    std::vector<bool> used(n);
    auto occupied = [&](Triple t) { return used[t[0]] || used[t[1]] || used[t[2]]; };
    for (auto candidate : candidates) {
        if (int(sample.pairs.size()) == limit) break;
        if (occupied(candidate)) continue;
        if (inverse && (g.degree(candidate[0])<4 || g.degree(candidate[1])<4)) continue;
        auto &pool = controls[degrees(candidate)];
        // A control touching this particular candidate can serve later.
        int pos = int(pool.size())-1;
        while (pos >= 0) {
            auto t = pool[pos];
            if (occupied(t)) {
                pool.erase(pool.begin()+pos--);
            } else if (std::any_of(t.begin(), t.end(), [&](int v) {
                return std::find(candidate.begin(), candidate.end(), v) != candidate.end();
            })) --pos;
            else break;
        }
        if (pos < 0) continue;
        Triple control = pool[pos];
        pool.erase(pool.begin()+pos);
        if (rng.draw(2)) std::swap(candidate[0], candidate[1]);
        // Randomize ties before aligning corner degrees.
        std::swap(control[2], control[rng.draw(3)]);
        std::swap(control[1], control[rng.draw(2)]);
        for (int k=0; k<3; ++k) {
            int j=k;
            while (j<3 && g.degree(control[j]) != g.degree(candidate[k])) ++j;
            assert(j<3);
            std::swap(control[j], control[k]);
            used[control[k]] = used[candidate[k]] = true;
            control[k] = sites[control[k]];
            candidate[k] = sites[candidate[k]];
        }
        sample.pairs.push_back({candidate, control});
    }
    return sample;
}

struct World {
    Network net{Path, 1};
    Random events, sites;
    Selection selection;
    explicit World(unsigned id, Selection policy = Selection::Edge)
        : events{20, id, 0}, sites{20, id, 4}, selection(policy) {}

    void grow(int size) {
        while (net.size() < size) {
            bool split = events.draw(100) < 95;
            if (net.edges()) net.update(Both, split, sites, selection);
            else if (split) net.split_singleton();
        }
    }
};
}  // namespace patterns
