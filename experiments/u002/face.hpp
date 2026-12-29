// U-002b.02. One distinct adjacency vote if the split keeps every
// shared neighbor as the third site. Test on the smaller graph both ways.
#pragma once
#include "../u001/distinct.hpp"

namespace universe {
inline bool allowed_face(const Network &g, int v, int x, int y, int removed=-1) {
    if (g.degree(v)>g.degree(x)) std::swap(v,x);
    for (int i=0;i<g.degree(v);++i) {
        int u=g.neighbor(v,i);
        if (u!=removed && u!=y && g.linked(x,u)) return false;
    }
    return true;
}

struct FaceFilter : DistinctFilter {
    int64_t forbidden_births=0, forbidden_deaths=0;
    int other=-1, erased_share=-1;
    bool doubled=false;
    explicit FaceFilter(unsigned id): DistinctFilter(id) {}

    Event step(UniformMoves &s, bool restrict_faces) {
        other=erased_share=-1;
        doubled=false;
        return s.step_when(
            [&](int v,int x,int y) {
                if (restrict_faces && !allowed_face(s.net,v,x,y)) {
                    ++forbidden_births;
                    return false;
                }
                doubled=double_birth(s.net,v,x,y);
                return keep(doubled,rejected_births,doubled_births);
            },
            [&](int v,int w,int y) {
                erased_share=y;
                other=restored_end(s.net,v,w,y);
                if (restrict_faces && other>=0 && !allowed_face(s.net,v,other,y,w)) {
                    ++forbidden_deaths;
                    return false;
                }
                doubled=double_death(s.net,v,w,y);
                return keep(doubled,rejected_deaths,doubled_deaths);
            });
    }
};
} // namespace universe
