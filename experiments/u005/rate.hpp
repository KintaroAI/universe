// Calculate the L-006 coefficients for every pair using source distances.
#pragma once
#include "../u001/bfs.hpp"

namespace universe {
struct Totals {
    int64_t D=0, M=0;
    double S=0;
};

inline Totals rate_totals(const Snapshot &g, const std::vector<int> &labels) {
    int n=g.size(), k=int(g.markers.size());
    assert(labels.size()==size_t(k)*n);
    struct Layer { int edges=0, left=-1, right=-1; };
    std::vector<Layer> layers;
    std::vector<int> seen(n,-1), front, next;
    Totals sum;
    for (int i=0; i<k; ++i) {
        const int *dist=labels.data()+size_t(i)*n;
        for (int j=i+1; j<k; ++j) {
            int b=g.markers[j], d=dist[b];
            if (!d) continue;
            if (d<0 || d>=n) throw std::logic_error("invalid distance");
            sum.D+=d;
            layers.assign(d+2,Layer{});
            front.assign(1,b);
            // Keep every edge along any decreasing path back to the root.
            // Process a shared predecessor just once per marker pair.
            int stamp=i*k+j;
            for (int l=d; l>0; --l) {
                auto &layer=layers[l];
                next.clear();
                for (int x : front)
                    for (int u=g.offsets[x]; u<g.offsets[x+1]; ++u) {
                        int y=g.neighbors[u];
                        if (dist[y]!=l-1) continue;
                        ++layer.edges;
                        layer.left=y;
                        layer.right=x;
                        if (seen[y]!=stamp) {
                            seen[y]=stamp;
                            next.push_back(y);
                        }
                    }
                if (!layer.edges) throw std::logic_error("missing shortest path");
                sum.M+=layer.edges;
                front.swap(next);
            }
            assert(front.size()==1 && front[0]==g.markers[i]);
            // Each path crosses each layer once. At a unique edge, *all*
            // edges in either adjacent layer meet the corresponding endpoint.
            auto fraction=[&](int v,int count) {
                int available=g.degree(v)-1;
                assert(count<=available);
                return available ? double(count)/available : 0.;
            };
            for (int l=1; l<=d; ++l) {
                auto &e=layers[l];
                if (e.edges!=1) continue;
                sum.S+=1.-.5*(fraction(e.left,layers[l-1].edges)
                              +fraction(e.right,layers[l+1].edges));
            }
        }
    }
    return sum;
}
}  // namespace universe
