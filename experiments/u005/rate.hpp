// Calculate the L-006 coefficients for every pair using source distances.
#pragma once
#include "../u001/bfs.hpp"
#include <cmath>

namespace universe {
struct Totals {
    int64_t D=0, M=0;
    double S=0;
    int64_t twice_union=0, twice_common=0;
    int negative=0, coincident=0;
    int64_t complete_split=0;
    double matched_loss=0;
};

// L-021. Store the number of eligible directions of each undirected link
// on *both* occurrences in the compact adjacency for constant-time lookup.
inline std::vector<uint8_t> direction_weights(const Snapshot &g,
                                               std::vector<double> *matched=nullptr) {
    auto adjacent=[&](int u, int v) {
        if (g.degree(u)>g.degree(v)) std::swap(u,v);
        auto end=g.neighbors.begin()+g.offsets[u+1];
        return std::find(g.neighbors.begin()+g.offsets[u],end,v)!=end;
    };
    auto legal=[&](int v, int w) {
        if (g.size()==2) return true;
        if (g.degree(w)==2) return g.degree(v)==1;
        if (g.degree(w)!=3) return false;
        int common=0;
        for (int i=g.offsets[w];i<g.offsets[w+1];++i) {
            int x=g.neighbors[i];
            if (x!=v && adjacent(v,x)) ++common;
        }
        return common==1;
    };
    std::vector<uint8_t> weights(g.neighbors.size());
    if (matched) matched->resize(weights.size());
    for (int x=0;x<g.size();++x)
        for (int i=g.offsets[x];i<g.offsets[x+1];++i) {
            int y=g.neighbors[i];
            bool xy=legal(x,y), yx=legal(y,x);
            weights[i]=xy+yx;
            if (matched)
                (*matched)[i]=double(xy)/std::max(1,g.degree(x)-1)
                             +double(yx)/std::max(1,g.degree(y)-1);
        }
    return weights;
}

inline Totals rate_totals(const Snapshot &g, const std::vector<int> &labels,
                          const std::vector<uint8_t> *weights=nullptr,
                          const std::vector<double> *matched=nullptr) {
    int n=g.size(), k=int(g.markers.size());
    assert(labels.size()==size_t(k)*n);
    if (weights) assert(weights->size()==g.neighbors.size());
    if (matched) assert(matched->size()==g.neighbors.size());
    struct Layer { int edges=0, left=-1, right=-1, weight=0; };
    std::vector<Layer> layers;
    std::vector<int> seen(n,-1), front, next;
    Totals sum;
    for (int i=0; i<k; ++i) {
        const int *dist=labels.data()+size_t(i)*n;
        for (int j=i+1; j<k; ++j) {
            int b=g.markers[j], d=dist[b];
            if (!d) { ++sum.coincident; continue; }
            int du=0, dc=0;
            double split=0;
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
                        if (weights) layer.weight+=(*weights)[u];
                        if (matched) sum.matched_loss+=(*matched)[u];
                        layer.left=y;
                        layer.right=x;
                        if (seen[y]!=stamp) {
                            seen[y]=stamp;
                            next.push_back(y);
                        }
                    }
                if (!layer.edges) throw std::logic_error("missing shortest path");
                sum.M+=layer.edges;
                du+=layer.weight;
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
                dc+=e.weight;
                double value=1.-.5*(fraction(e.left,layers[l-1].edges)
                                   +fraction(e.right,layers[l+1].edges));
                // In the uniform legal rule, count the actual choices of
                // second neighbor that fail to preserve the route.
                sum.complete_split+=std::max(1,g.degree(e.left)-1)-layers[l-1].edges;
                sum.complete_split+=std::max(1,g.degree(e.right)-1)-layers[l+1].edges;
                sum.S+=value;
                split+=value;
            }
            if (weights) {
                sum.twice_union+=du;
                sum.twice_common+=dc;
                double eps=1e-10*std::max(1,d);
                if (split+eps<dc*.5) throw std::logic_error("negative mandatory part");
                sum.negative+=split+eps<du*.5;
            }
        }
    }
    return sum;
}

struct Rates {
    Totals paths;
    int64_t births, contractions;
    double matched;
};

inline Rates coefficients(const Snapshot &g, const std::vector<int> &labels) {
    std::vector<double> adjusted;
    auto weights=direction_weights(g,&adjusted);
    int64_t births=0;
    for (int v=0; v<g.size(); ++v)
        births+=int64_t(g.degree(v))*std::max(1,g.degree(v)-1);
    return {rate_totals(g,labels,&weights,&adjusted), births,
            std::accumulate(weights.begin(),weights.end(),int64_t(0))/2,
            .5*std::accumulate(adjusted.begin(),adjusted.end(),0.)};
}
}  // namespace universe
