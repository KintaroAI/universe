// U-005b.02. Exact minimax flux with a flow and cut certificate.
#pragma once
#include "../u001/network.hpp"
#include <limits>
#include <queue>

namespace flux {
using namespace universe;
using Int = int64_t;

class Residual {
    struct Arc { int vertex, next; Int capacity; };
    std::vector<Arc> arcs;
    std::vector<int> head, level, cursor, order;
    const int source, sink;

    bool layers() {
        std::fill(level.begin(),level.end(),-1);
        order.clear();
        order.push_back(source);
        level[source]=0;
        for (size_t i=0;i<order.size();++i) {
            int v=order[i];
            for (int a=head[v];a>=0;a=arcs[a].next) {
                int u=arcs[a].vertex;
                if (arcs[a].capacity>0 && level[u]<0) {
                    level[u]=level[v]+1;
                    order.push_back(u);
                }
            }
        }
        return level[sink]>=0;
    }

    Int send(int v, Int limit) {
        if (v==sink) return limit;
        Int total=0;
        for (int &a=cursor[v];a>=0;a=arcs[a].next) {
            int u=arcs[a].vertex;
            if (!arcs[a].capacity || level[u]!=level[v]+1) continue;
            Int part=send(u,std::min(limit-total,arcs[a].capacity));
            arcs[a].capacity-=part;
            arcs[a^1].capacity+=part;
            total+=part;
            if (total==limit) break;
        }
        return total;
    }

public:
    explicit Residual(int n) : head(n+2,-1),level(n+2),source(n),sink(n+1) {
        arcs.reserve(size_t(6)*n);
        order.reserve(n+2);
    }

    void add(int u, int v, Int uv, Int vu) {
        arcs.push_back({v,head[u],uv});
        head[u]=int(arcs.size())-1;
        arcs.push_back({u,head[v],vu});
        head[v]=int(arcs.size())-1;
    }
    Int run() {
        Int result=0;
        while (layers()) {
            cursor=head;
            Int gain=send(source,std::numeric_limits<Int>::max());
            assert(gain>0);
            result+=gain;
        }
        return result;
    }
    bool seen(int v) const { return level[v]>=0; }
    Int capacity(size_t a) const { return arcs.at(a).capacity; }
};

using Link = std::pair<int,int>;
struct Witness {
    Int p=0, q=1;
    int cut_size=0, boundary=0, iterations=0;
};

inline Witness solve(const Snapshot &g) {
    const int n=g.size();
    std::vector<Link> links;
    std::vector<int> charge(n);
    Int supply=0;
    assert(n>=5);
    for (int u=0;u<n;++u) {
        charge[u]=4-g.degree(u);
        supply+=std::max(charge[u],0);
        for (int j=g.offsets[u];j<g.offsets[u+1];++j) {
            int v=g.neighbors[j];
            if (u<v) links.emplace_back(u,v);
        }
    }
    assert(Int(links.size())==2LL*n && std::accumulate(charge.begin(),charge.end(),Int(0))==0);
    Witness best;
    std::vector<char> cut(n);
    // Start at zero. Each failed feasibility test returns a strictly
    // larger ratio obtained by an actual cut. There are finitely many.
    for (;;) {
        ++best.iterations;
        Residual network(n);
        for (auto [u,v] : links) network.add(u,v,best.p,best.p);
        for (int v=0;v<n;++v) {
            if (charge[v]>0) network.add(n,v,best.q*charge[v],0);
            if (charge[v]<0) network.add(v,n+1,-best.q*charge[v],0);
        }
        Int delivered=network.run();
        assert(delivered<=best.q*supply);
        if (delivered==best.q*supply) {
            // Audit net divergence and capacities from the original
            // links. For nonzero supply, also recount the previous cut.
            std::vector<Int> divergence(n);
            Int boundary=0, sum=0;
            for (size_t i=0;i<links.size();++i) {
                auto [u,v]=links[i];
                Int f=best.p-network.capacity(2*i);
                assert(f>=-best.p && f<=best.p);
                assert(network.capacity(2*i+1)==best.p+f);
                divergence[u]+=f;
                divergence[v]-=f;
                boundary+=cut[u]!=cut[v];
            }
            for (int v=0;v<n;++v) {
                assert(divergence[v]==best.q*charge[v]);
                if (cut[v]) sum+=charge[v];
            }
            assert(!supply || (boundary>0 && boundary==best.boundary &&
                   best.q*sum==best.p*boundary));
            return best;
        }
        int count=0, boundary=0;
        Int sum=0;
        for (int v=0;v<n;++v) {
            cut[v]=network.seen(v);
            if (cut[v]) { sum+=charge[v]; ++count; }
        }
        for (auto [u,v] : links) boundary+=cut[u]!=cut[v];
        assert(boundary>0 && best.q*sum>best.p*boundary);
        assert(best.q*sum-best.p*boundary==best.q*supply-delivered);
        Int divisor=std::gcd(sum,Int(boundary));
        best.p=sum/divisor;
        best.q=boundary/divisor;
        best.cut_size=count;
        best.boundary=boundary;
    }
}
}  // namespace flux
