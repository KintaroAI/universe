// Replay actual event traces with a set-of-pairs implementation.
// Check the quotient graph, markers, shortest paths and ball counts at each step.
#include "bfs.hpp"
#include <iostream>
#include <set>
#include <map>

using namespace universe;
using Links = std::set<std::pair<int,int>>;

std::pair<int,int> edge(int a, int b) { return std::minmax(a,b); }

void check(const Snapshot &s, const std::vector<int> &marks, const Links &links) {
    std::set<int> live(marks.begin(), marks.end());
    std::map<int,int> index;
    int n = 0;
    for (int v : live) index[v] = n++;
    assert(s.size() == n);
    for (size_t i = 0; i < marks.size(); ++i)
        assert(s.markers[i] == index.at(marks[i]));

    std::vector<std::vector<int>> dist(n, std::vector<int>(n, n));
    for (auto [v, w] : links) dist[index.at(v)][index.at(w)] = dist[index.at(w)][index.at(v)] = 1;
    for (int v = 0; v < n; ++v) dist[v][v] = 0;
    for (int k = 0; k < n; ++k)
        for (int v = 0; v < n; ++v)
            for (int w = 0; w < n; ++w)
                dist[v][w] = std::min(dist[v][w], dist[v][k] + dist[k][w]);

    Search search(n);
    assert(s.neighbors.size() == 2 * links.size());
    for (int v = 0; v < n; ++v) {
        search.run(s, v);
        assert(search.distance == dist[v]);
        for (int r = 0; r <= n; ++r)
            assert(search.ball(r) == std::count_if(dist[v].begin(), dist[v].end(),
                                                   [r](int d){ return d <= r; }));
    }
}

int main() {
    int steps = 0;
    for (Rule rule : {Leaf, Share, Transfer, Both}) {
        for (unsigned seed = 0; seed < 72; ++seed) {
            Network net(Tree, 7);
            std::vector<int> marks{0, 1, 2, 3, 4, 5, 6};
            Links links;
            for (int i = 1; i < 7; ++i) links.insert(edge(i, (i-1)/2));
            Random rng{42, seed};
            for (int t = 0; t < 120 && net.edges() > 0; ++t) {
                bool birth = net.size() < 24 && rng.draw(10) < 6;
                Selection policy = seed < 24 ? Selection::Edge :
                                   seed < 48 ? Selection::Parent : Selection::Redundancy;
                auto [split, v, x, y] = net.update(rule, birth, rng, policy);
                assert(split == birth && links.count(edge(v, x)));
                if (split) {
                    int w = int(marks.size());
                    marks.push_back(w);
                    if (rule == Both || rule == Transfer) links.erase(edge(v, x));
                    if (rule == Both) {
                        bool other = false;
                        for (auto [a,b] : links) other |= a == v || b == v;
                        assert((y >= 0) == other && y != x);
                    } else assert(y == (rule == Share ? x : -1));
                    if (y != -1) assert(links.count(edge(v, y)));
                    links.insert(edge(v, w));
                    if (rule == Both || rule == Transfer) links.insert(edge(w, x));
                    if (y != -1) links.insert(edge(w, y));
                } else {
                    for (int &i : marks) if (i == x) i = v;
                    Links quotient;
                    for (auto [a,b] : links) {
                        int u = a == x ? v : a, w = b == x ? v : b;
                        if (u != w) quotient.insert(edge(u, w));
                    }
                    links.swap(quotient);
                }
                check(net.snapshot(int(marks.size())), marks, links);
                ++steps;
            }
        }
    }
    std::cout << steps << " events checked\n";
}
