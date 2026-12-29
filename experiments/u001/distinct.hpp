#pragma once
#include "balanced.hpp"

namespace universe {
// Does the instruction at the other end give the identical change?
inline bool double_birth(const Network &g,int v,int x,int y) {
    assert(g.linked(v,x));
    if (y<0) return g.size()==2;
    return g.linked(x,y);
}

// The removed child has neighbors v, y (if present) and the other
// endpoint x of the restored link. At the pair, no link is restored.
inline int restored_end(const Network &g,int v,int child,int y) {
    int other=-1;
    g.visit_neighbors(child,[&](int u) {
        if (u!=v && u!=y) {
            assert(other<0);
            other=u;
        }
    });
    assert((other<0)==(g.size()==2));
    return other;
}

inline bool double_death(const Network &g,int v,int child,int y) {
    if (y<0) return g.size()==3;
    return g.linked(restored_end(g,v,child,y),y);
}

// Keep a fair half of the instructions with a second representation.
// Sampling labels for optional observer transport remains symmetric.
struct DistinctFilter {
    Random thin;
    int rejected_births=0, rejected_deaths=0;
    int doubled_births=0, doubled_deaths=0;

    explicit DistinctFilter(unsigned id) : thin{60,id,16} {}

    bool keep(bool doubled, int &rejected,int &accepted) {
        if (!doubled) return true;
        if (thin.draw(2)) { ++rejected; return false; }
        ++accepted;
        return true;
    }

    Event step(UniformMoves &s) {
        return s.step_when(
            [&](int v,int x,int y) {
                return keep(double_birth(s.net,v,x,y),rejected_births,doubled_births);
            },
            [&](int v,int w,int y) {
                return keep(double_death(s.net,v,w,y),rejected_deaths,doubled_deaths);
            });
    }
};

// Count choices a second way from degrees and triangles.
struct DistinctCensus {
    int64_t B=0, C=0, triangles=0, paths=0, b=0, c=0;

    explicit DistinctCensus(const Network &g) {
        const int n=g.size();
        if (n==1) { B=b=1; return; }
        int64_t incidences=0;
        for (int v : g.live_ids()) {
            int k=g.degree(v), links=0;
            B+=Choices::weight(k);
            for (int i=0;i<k;++i) {
                int x=g.neighbor(v,i);
                for (int j=0;j<i;++j) links+=g.linked(x,g.neighbor(v,j));
                if (k<=3) C+=g.inverse_eligible(x,v);
            }
            incidences+=links;
            paths+=(k==3 && links==2);
        }
        assert(incidences%3==0);
        triangles=incidences/3;
        b=B-incidences-(n==2);
        c=C-paths-(n==3 && g.edges()==2);
        if (n>=3) {
            assert(2*b>=5*c);
            assert(b+14*(2LL*n-g.edges())>=6*c);
        } else assert(b==1 && c==2);
    }
};
} // namespace universe
