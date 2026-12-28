// Exercise the actual U-002b update against the exact edge distribution
// on a single graph with varied numbers of common neighbors.
#include "../u001/network.hpp"
#include <cmath>
#include <iostream>
#include <map>
#include <set>

using namespace universe;
using Pair = std::pair<int,int>;

int main() {
    Random prep{240}, draws{241};
    Network base(Path, 8);
    std::map<Pair, double> weights;
    std::set<int> categories;
    // No mergers here, so compact IDs are birth IDs.
    while (!categories.count(0) || !categories.count(1) || !categories.count(2)) {
        if (base.size() > 48) throw std::runtime_error("missing categories");
        base.update(Both, true, prep);
        auto g = base.snapshot(0);
        std::vector<std::set<int>> adj;
        for (int i=0; i<g.size(); ++i)
            adj.emplace_back(g.neighbors.begin()+g.offsets[i], g.neighbors.begin()+g.offsets[i+1]);
        categories.clear();
        weights.clear();
        for (int v=0; v<g.size(); ++v) {
            for (int x : adj[v]) {
                if (x <= v) continue;
                int n=0;
                for (int u : adj[v]) n += adj[x].count(u);
                weights[{v,x}] = 1./(1+n);
                categories.insert(n);
            }
        }
    }
    double norm = 0;
    for (auto &kv : weights) norm += kv.second;
    std::cout << base.size() << " sites, " << base.edges() << " edges\n";
    for (bool split : {false,true}) {
        std::map<Pair,int> freq;
        constexpr int trials = 1000000;
        for (int i=0; i<trials; ++i) {
            Network copy(base);
            Event e = copy.update(Both, split, draws, Selection::Redundancy);
            if (!split && e.x < e.v) std::swap(e.v,e.x);
            ++freq[{e.v,e.x}];
        }
        double worst = 0;
        if (freq.size() != weights.size()*(1+int(split))) return 1;
        for (auto [edge,count] : freq) {
            double p = weights.at(std::minmax(edge.first,edge.second))/norm/(1+int(split));
            double z = std::abs(count-trials*p)/std::sqrt(trials*p*(1-p));
            worst = std::max(worst, z);
        }
        std::cout << (split ? "split" : "merge") << " max absolute residual / SE " << worst << '\n';
        if (worst>5) return 1;
    }
}
