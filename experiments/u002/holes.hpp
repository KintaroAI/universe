// U-002a.07. Passive binary sums on closed walks, with exact rank
// elimination. The graph does not read any label or equation.
#pragma once
#include "face.hpp"
#include <bitset>
#include <array>
#include <unordered_map>

namespace loops {
using namespace universe;

template<size_t W>
struct Basis {
    using Bits=std::bitset<W>;
    std::array<Bits,W> pivots{};
    int rank=0;

    void insert(Bits x) {
        for (size_t j=0;x.any();++j) if (x[j]) {
            if (pivots[j].none()) {
                pivots[j]=x;
                ++rank;
                return;
            }
            x^=pivots[j];
        }
    }
};

struct Visible {
    int all,short4,short8;
};

template<size_t W>
struct Observer {
    using Bits=std::bitset<W>;
    int start, free=0;
    Basis<W> equations;
    std::unordered_map<uint64_t,Bits> value;

    static uint64_t key(int u,int v) {
        return (uint64_t(std::min(u,v))<<32) | uint32_t(std::max(u,v));
    }
    Bits read(int u,int v) const {return value.at(key(u,v));}

    explicit Observer(const Network &g) : start(g.births()) {
        // Fix a spanning-tree gauge. Give one independent bit to
        // each remaining edge before imposing the triangle equations.
        std::vector<int> parent(start);
        std::iota(parent.begin(),parent.end(),0);
        auto root=[&](int v) {
            while (v!=parent[v]) v=parent[v];
            return v;
        };
        for (int i=0;i<g.edges();++i) {
            auto [a,b]=g.direction(i,false);
            auto &x=value[key(a,b)];
            int r=root(a),s=root(b);
            if (r!=s) parent[r]=s;
            else x.set(free++);
        }
        assert(free==g.edges()-g.size()+1);
        for (int i=0;i<g.edges();++i) {
            auto [a,b]=g.direction(i,false);
            constrain(g,a,b);
        }
    }

    int dimension() const {return free-equations.rank;}

    void constrain(const Network &g,int a,int b) {
        if (g.degree(a)>g.degree(b)) std::swap(a,b);
        Bits xy=read(a,b);
        g.visit_neighbors(a,[&](int c) {
            if (g.linked(b,c)) equations.insert(xy ^ read(a,c) ^ read(b,c));
        });
    }

    void update(const Network &g,Event e,int other) {
        auto [split,v,x,y]=e;
        if (split) {
            int w=g.births()-1;
            if (v<0) {
                value[key(w,g.neighbor(w,0))]=Bits();
            } else {
                Bits edge=read(v,x);
                value.erase(key(v,x));
                value[key(v,w)]=Bits();
                value[key(w,x)]=edge;
                if (y>=0) value[key(w,y)]=read(v,y);
            }
        } else {
            if (other>=0) {
                value[key(v,other)]=read(v,x)^read(x,other);
                constrain(g,v,other);
                value.erase(key(x,other));
            }
            value.erase(key(v,x));
            if (y>=0) value.erase(key(x,y));
        }
        assert(int(value.size())==g.edges());
    }

    // The short-walk rank uses all roots. One rooted spanning
    // forest suffices for loops of unrestricted length.
    Visible measure(const Network &g,const std::vector<char> &omit,bool short_test) const {
        struct Link {int v; Bits bits;};
        std::vector<std::vector<Link>> adj(g.births());
        for (int i=0;i<g.edges();++i) {
            auto [u,v]=g.direction(i,false);
            if (omit[u] || omit[v]) continue;
            auto b=read(u,v);
            adj[u].push_back({v,b});
            adj[v].push_back({u,b});
        }
        auto total=equations, four=equations, eight=equations;
        const int base=equations.rank;
        std::vector<Bits> path(g.births());
        std::vector<int> visit(g.births(),-1), depth(g.births()),q(g.size());
        auto bfs=[&](int root,int phase) {
            int head=0,end=1;
            q[0]=root;
            visit[root]=phase;
            path[root]=Bits();
            depth[root]=0;
            while (head<end) {
                int u=q[head++];
                if (phase>0 && depth[u]>=4) continue;
                for (const auto &e : adj[u]) {
                    int v=e.v;
                    if (visit[v]!=phase) {
                        path[v]=path[u]^e.bits;
                        visit[v]=phase;
                        depth[v]=depth[u]+1;
                        q[end++]=v;
                    } else {
                        Bits row=path[v]^path[u]^e.bits;
                        if (row.none()) continue;
                        if (phase==0) total.insert(row);
                        else {
                            int length=depth[v]+depth[u]+1;
                            if (length<=4) four.insert(row);
                            if (length<=8) eight.insert(row);
                        }
                    }
                }
            }
        };
        auto sites=g.live_ids();
        for (int v : sites) if (!omit[v] && visit[v]<0) bfs(v,0);
        if (short_test) for (int v : sites) if (!omit[v]) bfs(v,v+1);
        assert(four.rank<=eight.rank && eight.rank<=total.rank && total.rank<=free);
        return {total.rank-base,four.rank-base,eight.rank-base};
    }
};

template<size_t W>
std::array<int,8> scores(const Observer<W> &o,const Network &g,unsigned id,int age) {
    std::vector<char> subset(g.births());
    auto all=o.measure(g,subset,true);
    int old=0;
    auto sites=g.live_ids();
    for (int v : sites) if (v<o.start) {subset[v]=true;++old;}
    auto recent=o.measure(g,subset,true);
    Random rng{74,id,unsigned(age)};
    std::fill(subset.begin(),subset.end(),false);
    for (int j : rng.sample(g.size(),old)) subset[sites[j]]=true;
    auto random=o.measure(g,subset,false);
    assert(all.all==o.dimension() && recent.all<=all.all && random.all<=all.all);
    assert(recent.short4<=all.short4 && recent.short8<=all.short8);
    return {old,all.all,all.short4,all.short8,recent.all,recent.short4,recent.short8,random.all};
}
} // namespace loops
