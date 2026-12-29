#pragma once
// U-005a.25. Snapshot measurements for a detector on the distinct-move graph.
#include "loop_bit.hpp"
#include <limits>
#include <iostream>
#include <sstream>

namespace returns {
using Count=uint64_t;
inline void add(Count &x,Count more) {
    if (more>std::numeric_limits<Count>::max()-x)
        throw std::overflow_error("route count");
    x+=more;
}

struct Length {
    int l=-1;
    Count paths=0;
    bool same(const Length &x) const {return x.l==l && x.paths==paths;}
};

struct Candidate {
    int x;
    Length fresh;
    int difference; // -2 for no old sign, -1 for gauge-equivalent
};

struct Search {
    std::vector<int> distance,queue;
    std::vector<Count> count;
    explicit Search(const Network &g) :
        distance(2*g.births()),queue(2*g.births()),count(2*g.births()) {}

    template<class Sign>
    Length lifted(const Network &g,int h,Sign sign) {
        std::fill(distance.begin(),distance.end(),-1);
        int head=0,tail=1;
        queue[0]=2*h;
        count[2*h]=1;
        distance[2*h]=0;
        while (head<tail) {
            int w=queue[head++],u=w/2;
            if (w==2*h+1) return {distance[w],count[w]};
            g.visit_neighbors(u,[&](int v) {
                int x=2*v+((w&1)^sign(u,v));
                if (distance[x]<0) {
                    distance[x]=distance[w]+1;
                    queue[tail++]=x;
                    count[x]=0;
                }
                if (distance[x]==distance[w]+1) add(count[x],count[w]);
            });
        }
        return {};
    }

    // One tree in the base graph. Zero residual on every non-tree
    // edge gives an explicit vertex flip explaining the difference.
    template<class Sign>
    int certificate(const Network &g,int h,Sign sign) {
        std::fill(distance.begin(),distance.end(),-1);
        int head=0,tail=1,best=2*g.size();
        queue[0]=h;
        count[h]=0;
        distance[h]=0;
        while (head<tail) {
            int u=queue[head++];
            g.visit_neighbors(u,[&](int v) {
                Count q=count[u]^sign(u,v);
                if (distance[v]<0) {
                    distance[v]=distance[u]+1;
                    count[v]=q;
                    queue[tail++]=v;
                } else if (count[v]!=q)
                    best=std::min(best,distance[v]+1+distance[u]);
            });
        }
        assert(tail==g.size());
        return best==2*g.size()?-1:best;
    }

    Length incident(const Network &g,int h,int x) {
        std::fill(distance.begin(),distance.end(),-1);
        int head=0,tail=1;
        queue[0]=h;
        count[h]=1;
        distance[h]=0;
        while (head<tail) {
            int u=queue[head++];
            if (u==x) {
                Count ways=count[x];
                add(ways,count[x]);
                return {distance[x]+1,ways};
            }
            g.visit_neighbors(u,[&](int v) {
                if (v==x && u==h) return;
                if (distance[v]<0) {
                    distance[v]=distance[u]+1;
                    count[v]=0;
                    queue[tail++]=v;
                }
                if (distance[v]==distance[u]+1) add(count[v],count[u]);
            });
        }
        return {};
    }
};

struct Census {
    Length old;
    std::vector<Candidate> choices;
    Census(const Network &g,const Bit &a,bool validate=false,unsigned id=0) {
        const int h=a.home;
        Search s(g);
        std::vector<int> flip;
        if (validate) {
            Random rng{79,id,unsigned(g.size())};
            flip.resize(g.births());
            for (int &f:flip) f=rng.draw(2);
        }
        auto measure=[&](auto sign) {
            auto m=s.lifted(g,h,sign);
            if (validate) {
                assert(m.l==s.certificate(g,h,sign));
                assert(m.same(s.lifted(g,h,[&](int u,int v){return sign(u,v)^flip[u]^flip[v];})));
            }
            assert(m.l<0 || (m.l>=4 && m.paths>0 && !(m.paths&1)));
            return m;
        };
        if (a.live) {
            old=measure([&](int u,int v){return a.sign(u,v);});
            assert(old.l>0);
        }
        g.visit_neighbors(h,[&](int x) {
            bool covered=false;
            g.visit_neighbors(x,[&](int z){covered|=g.linked(z,h);});
            if (covered) return;
            const auto target=Bit::key(h,x);
            auto fresh=[&](int u,int v){return Bit::key(u,v)==target;};
            Length m=s.incident(g,h,x);
            if (validate) assert(m.same(measure(fresh)));
            int delta=-2;
            if (a.live && m.l==old.l) {
                delta=measure([&](int u,int v){return fresh(u,v)^a.sign(u,v);}).l;
                assert(delta<0 || delta>=old.l);
            } else if (a.live) {
                delta=m.l<0?old.l:std::min(m.l,old.l);
                if (validate)
                    assert(delta==measure([&](int u,int v){return fresh(u,v)^a.sign(u,v);}).l);
            }
            choices.push_back({x,m,delta});
        });
        std::sort(choices.begin(),choices.end(),[](auto x,auto y){return x.x<y.x;});
    }
};

struct World {
    UniformMoves s;
    FaceFilter f;
    int n=0,placed=0,origin=0;
    Bit a;
    explicit World(unsigned id) : s(id), f(id), a(detect()) {}
    Bit detect() {
        Network &g=s.net;
        while (g.size()<63 && s.attempts<512) f.step(s,false);
        while (s.attempts<512) {
            Event e=f.step(s,false);
            if (!e.split || e.y<0 || g.linked(e.x,e.y)) continue;
            bool hit=false;
            g.visit_neighbors(e.v,[&](int u) {hit|=u!=g.births()-1 && g.linked(u,e.x);});
            if (!hit) continue;
            n=g.size();placed=s.attempts;origin=g.births()-1;
            return Bit(g,origin,e.x,true);
        }
        throw std::runtime_error("missed placement");
    }
    Event step() {
        Event e=f.step(s,false);
        if (!e.split) e.y=f.erased_share;
        a.step(s.net,e,f.other);
        return e;
    }
    void grow(int multiple) {
        while (s.net.size()<multiple*n && s.attempts-placed<8*multiple*n) step();
        if (s.net.size()!=multiple*n) throw std::runtime_error("missed crossing");
        s.check();
    }
};
} // namespace returns
