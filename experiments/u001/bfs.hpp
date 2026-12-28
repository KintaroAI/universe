// CPU breadth-first reference on the compact adjacency snapshot.
#pragma once
#include "network.hpp"

namespace universe {

struct Search {
    std::vector<int> distance, queue;
    int eccentricity;
    explicit Search(int n) : distance(n), queue(n) {}

    void run(const Snapshot &g, int root) {
        std::fill(distance.begin(), distance.end(), -1);
        queue[0] = root;
        distance[root] = 0;
        int tail = 1;
        for (int head = 0; head < tail; ++head) {
            int v = queue[head];
            for (int i = g.offsets[v]; i < g.offsets[v+1]; ++i) {
                int w = g.neighbors[i];
                if (distance[w] == -1) {
                    queue[tail++] = w;
                    distance[w] = distance[v] + 1;
                }
            }
        }
        assert(tail == g.size());
        eccentricity = distance[queue.back()];
    }

    // The queue is ordered by increasing distance.
    int ball(int radius) const {
        return int(std::upper_bound(queue.begin(), queue.end(), radius,
            [&](int r, int v) { return r < distance[v]; }) - queue.begin());
    }
};
}  // namespace universe
