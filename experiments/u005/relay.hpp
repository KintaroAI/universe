// A diagnostic bit. Transmission observes a completed event and never
// changes site selection, orientation, event type or graph connectivity.
#pragma once
#include "../u001/bfs.hpp"

namespace universe {
class Relay {
    std::vector<unsigned char> active;
    std::vector<int> seen, queue;
    int stamp=0;
public:
    explicit Relay(const Network &g, int sender) : active(g.births(),0) {
        active[sender]=1;
    }

    bool has(int v) const { return active[v]; }

    void observe(Event e) {
        bool bit=has(e.v) || has(e.x);
        active[e.v]=bit;
        if (e.split) {
            active[e.x]=bit;
            active.push_back(bit);
        } else {
            active[e.x]=0;
        }
    }

    int distance(const Network &g, int target) {
        if (has(target)) return 0;
        // Stop at the first BFS layer which contains a carrier.
        assert(int(active.size())==g.births());
        ++stamp;
        seen.resize(g.births(),0);
        seen[target]=stamp;
        queue.assign(1,target);
        int depth=0;
        size_t first=0;
        while (first<queue.size()) {
            ++depth;
            size_t end=queue.size();
            while (first<end) {
                int v=queue[first++];
                bool found=false;
                g.visit_neighbors(v,[&](int w) {
                    if (has(w)) found=true;
                    else if (seen[w]!=stamp) {
                        seen[w]=stamp;
                        queue.push_back(w);
                    }
                });
                if (found) return depth;
            }
        }
        throw std::logic_error("lost all carriers");
    }
};
}  // namespace universe
