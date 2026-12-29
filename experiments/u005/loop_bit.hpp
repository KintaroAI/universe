// U-005a.23. One link sign, two arrival flags per probe at each vertex.
#pragma once
#include "../u002/face.hpp"
#include <unordered_set>

using namespace universe;

struct Probe {
    std::vector<unsigned char> edge,broad;
    void reset(int n,int source) {
        edge.assign(n,0);
        edge[source]=1;
        broad=edge;
    }
};

// Flipping a parity interchanges the two singleton sets.
static int shift(int flags,bool bit) {
    return bit?((flags&1)*2+(flags>>1)):flags;
}

struct Bit {
    std::unordered_set<uint64_t> ones;
    int home;
    Probe early,late;
    bool live=true;
    static uint64_t key(int v,int x) {
        return (uint64_t(std::min(v,x))<<32)|unsigned(std::max(v,x));
    }
    bool sign(int v,int x) const {return ones.count(key(v,x));}
    void put(int v,int x,bool bit) {
        if (bit) ones.insert(key(v,x)); else ones.erase(key(v,x));
    }
    Bit(const Network &g,int w,int x,bool positive,Random *rng=nullptr):home(w) {
        early.reset(g.births(),home);
        std::vector<int> flip(g.births());
        if (rng) for (int &a : flip) a=rng->draw(2);
        for (int i=0;i<g.edges();++i) {
            auto [v,u]=g.direction(i,false);
            put(v,u,flip[v]^flip[u]^(positive && key(v,u)==key(w,x)));
        }
    }
    void receive(Probe &p,Event e,int other) const {
        if (p.edge.empty()) return;
        auto [split,v,x,y]=e;
        bool cost=sign(v,x);
        for (bool all : {false,true}) {
            auto &a=all?p.broad:p.edge;
            int mix=a[v]|shift(a[x],cost);
            if (all && y>=0) mix|=shift(a[y],sign(v,y));
            if (all && !split && other>=0) mix|=shift(a[other],cost^sign(x,other));
            a[v]=mix;
            if (split) {a[x]=shift(mix,cost);a.push_back(mix);}
            else a[x]=0;
            if (all && y>=0) a[y]=shift(mix,sign(v,y));
            if (all && !split && other>=0) a[other]=shift(mix,cost^sign(x,other));
        }
    }
    void step(const Network &g,Event e,int other) {
        const bool split=e.split;
        const int v=e.v,x=e.x,y=e.y;
        if (!split && home==x) home=v;
        if (!live) return;
        // A consistent positive class cannot reach a singleton.
        if (v<0) {
            for (Probe *p : {&early,&late}) if (!p->edge.empty()) {
                int u=g.neighbor(g.births()-1,0);
                p->edge.push_back(p->edge[u]);p->broad.push_back(p->broad[u]);
            }
            return;
        }
        receive(early,e,other);
        receive(late,e,other);
        bool vx=sign(v,x);
        put(v,x,false);
        if (split) {
            int w=g.births()-1;
            put(w,x,vx);
            if (y>=0) put(w,y,sign(v,y));
        } else {
            if (other>=0) {
                put(v,other,vx^sign(x,other));
                put(x,other,false);
                g.visit_neighbors(v,[&](int u) {
                    if (g.linked(other,u) && (sign(u,v)^sign(u,other)^sign(v,other))) live=false;
                });
            }
            if (y>=0) put(x,y,false);
        }
    }
    int read(const Probe &p) const {
        if (!live || p.edge.empty()) return 0;
        assert(p.edge.at(home) && (p.edge[home]&p.broad[home])==p.edge[home]);
        return (p.edge[home]==3)+2*(p.broad[home]==3);
    }
    void same(const Bit &flipped,const Bit &zero) const {
        assert(live==flipped.live && zero.live && home==flipped.home && home==zero.home);
        assert(!zero.read(zero.early) && !zero.read(zero.late));
        assert(read(early)==flipped.read(flipped.early) && read(late)==flipped.read(flipped.late));
    }
};
