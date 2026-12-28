// Compare each ordered proposal with a labeled edge-set implementation.
// Reconstruct the removed endpoint by enumerating legal forward splits.
#include "fair.hpp"
#include <iostream>
#include <set>

using namespace universe;
using Edge = std::pair<int,int>;
using Links = std::set<Edge>;
Edge edge(int a, int b) { return std::minmax(a,b); }

Links links(const Network &net) {
    Links result;
    for (int u : net.live_ids())
        net.visit_neighbors(u, [&](int v) {
            assert(u != v && net.linked(v, u));
            result.insert(edge(u, v));
        });
    assert(int(result.size()) == net.edges());
    return result;
}

Links quotient(const Links &before, int v, int x) {
    Links result;
    for (auto [a,b] : before) {
        if (a == x) a = v;
        if (b == x) b = v;
        if (a != b) result.insert(edge(a, b));
    }
    return result;
}

bool recover(const Links &small, int v, int w, const Links &target) {
    if (small.empty()) return target == Links{edge(v, w)};
    std::vector<int> adj;
    for (auto [a,b] : small)
        if (a == v || b == v) adj.push_back(a == v ? b : a);
    for (int x : adj) {
        Links split(small);
        split.erase(edge(v,x));
        split.insert(edge(v,w));
        split.insert(edge(x,w));
        if (adj.size() == 1 && split == target) return true;
        for (int y : adj) {
            if (x == y) continue;
            split.insert(edge(w,y));
            if (split == target) return true;
            split.erase(edge(w,y));
        }
    }
    return false;
}

int main() {
    int accepted = 0, rejected = 0, asymmetric = 0;
    Random rng{61, 2000};
    for (Arm a : {Arm::Inverse, Arm::Unrestricted, Arm::Reference}) {
        for (int seed = 2000; seed < 2032; ++seed) {
            Process process(a, seed);
            const Network &net = process.net;
            for (int i = 0; i < 80 && net.size() <= 14; ++i) {
                const Links before = links(net);
                auto ids = net.live_ids();
                std::set<Edge> directions;
                for (int j = 0; j < net.edges(); ++j) {
                    bool prev = false;
                    std::vector<int> other;
                    for (bool flip : {false,true}) {
                        Network q(net), inv(net);
                        auto [split, v, x, y] = q.propose(false, false, j, flip, rng);
                        assert(!split && y == -1 && before.count(edge(v, x)));
                        assert(directions.emplace(v, x).second);
                        auto target = quotient(before, v, x);
                        assert(links(q) == target && q.size() == net.size()-1);
                        auto s = q.snapshot(net.births());
                        // Compare the quotient of every historical marker pair.
                        if (!flip) other = s.markers;
                        else for (int p = 0; p < net.births(); ++p)
                            for (int r = 0; r < p; ++r)
                                assert((s.markers[p] == s.markers[r]) == (other[p] == other[r]));
                        auto live = q.live_ids();
                        assert(!std::binary_search(live.begin(), live.end(), x));
                        assert(live.at(s.markers.at(x)) == v);
                        bool can = recover(target, v, x, before);
                        Event actual = inv.propose(false, true, j, flip, rng);
                        if (can) {
                            assert(actual.v == v && actual.x == x && links(inv) == target);
                            assert(inv.snapshot(net.births()).markers == s.markers);
                            ++accepted;
                        } else {
                            assert(actual.v == -1 && links(inv) == before && inv.live_ids() == ids);
                            ++rejected;
                        }
                        if (flip) asymmetric += can != prev;
                        prev = can;
                        Network f(net);
                        auto change = f.propose(true, true, j, flip, rng);
                        assert(change.v == v && change.x == x);
                        int w = net.births();
                        Links expected(before);
                        expected.erase(edge(v, x));
                        expected.insert(edge(v, w));
                        expected.insert(edge(w, x));
                        assert((change.y >= 0) == (net.degree(v) > 1));
                        if (change.y >= 0) {
                            assert(change.y != x && before.count(edge(v,change.y)));
                            expected.insert(edge(w, change.y));
                        }
                        assert(links(f) == expected && f.inverse_eligible(v,w));
                    }
                }
                assert(int(directions.size()) == net.edges()*2);
                process.step();
                process.check();
                if (net.size() == 1) assert(net.edges() == 0);
            }
        }
    }
    assert(accepted && rejected && asymmetric);
    std::cout << accepted << " recoverable, " << rejected << " rejected, "
              << asymmetric << " links with exactly one eligible orientation\n";
}
