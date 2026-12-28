#pragma once
#include "../u001/bfs.hpp"
#include <array>

namespace neighborhoods {
using namespace universe;

template<int limit>
struct Ball {
    std::vector<int> sites, d;
    std::array<int,limit+1> count{};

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

}  // namespace neighborhoods
