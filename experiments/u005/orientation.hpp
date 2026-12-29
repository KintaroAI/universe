#pragma once
#include "pure.hpp"
#include <array>

namespace universe {
struct Oriented {
    UniformMoves s;
    std::vector<std::array<int,2>> arrows;
    explicit Oriented(unsigned id) : s(id,Ring,5,true) {
        for (int i=0;i<5;++i) arrows.push_back({(i+1)%5,(i+2)%5});
    }
    bool points(int from,int to) const {
        return arrows[from][0]==to || arrows[from][1]==to;
    }
    void check(int v) const {
        auto row=arrows.at(v);
        assert(row[0]!=row[1]);
        for (int x : row) assert(s.net.linked(v,x) && !points(x,v));
    }
    void replace(int v,int old,int fresh) {
        assert(points(v,old) && !points(v,fresh));
        arrows[v][arrows[v][0]!=old]=fresh;
    }
    Event step(bool pure=false) {
        int x=-1, y=-1;
        auto e=pure ? grow_only(s) : s.step_if([&](int v, int w, int shared) {
            assert(shared>=0);
            if (!points(w,shared)) return false;
            y=shared;
            s.net.visit_neighbors(w,[&](int u){ if (u!=v && u!=shared) x=u; });
            assert(x>=0 && (points(v,w)!=points(x,w)));
            return true;
        });
        int v=e.v;
        if (e.split) {
            int w=s.net.births()-1;
            assert(w==int(arrows.size()));
            x=e.x;
            y=e.y;
            assert(points(v,x)!=points(x,v));
            int from=points(v,x) ? v : x, to=from==v ? x : v;
            replace(from,to,w);
            arrows.push_back({to,y});
            check(w);
        } else {
            int w=e.x;
            if (points(v,w)) replace(v,w,x);
            else replace(x,w,v);
            arrows[w]={-1,-1};
        }
        check(v); check(x); check(y);
        return e;
    }
};
}  // namespace universe
