// Compare all proposal multiplicities in the optimized face sampler
// to the original choice counts on both closed-class preparations.
#include "fast_face.hpp"
#include <cassert>
#include <iostream>
using namespace universe;

static void census(FastFace &s,int64_t &births,int64_t &deaths,int64_t &bare) {
    s.check();
    Network &g=s.net;
    int64_t complete2=0, count=0, death2=0;
    if (g.size()<2) return;
    for (int i=0;i<g.edges();++i) {
        auto ends=g.direction(i,false);
        int picked=s.third(ends.first,ends.second);
        count+=picked>=0;
        for (bool flip : {false,true}) {
            auto [v,x]=g.direction(i,flip);
            if (g.degree(v)==1) {
                assert(picked==-1);
                complete2+=g.size()==2 ? 1 : 2;
            } else g.visit_neighbors(v,[&](int y) {
                if (x==y || !allowed_face(g,v,x,y)) return;
                bool doubled=double_birth(g,v,x,y);
                assert(doubled ? picked==y : picked==-1);
                complete2+=doubled?1:2;
            });
            int y=g.inverse_share(v,x);
            if (y!=-2) {
                int u=restored_end(g,v,x,y);
                assert(u<0 || allowed_face(g,v,u,y,x));
                death2+=double_death(g,v,x,y)?1:2;
            }
        }
    }
    assert(complete2==2*count+(g.size()==2 ? 1 : 2)*s.mass);
    assert(death2%2==0);
    int64_t expected=0;
    for (int w : g.live_ids()) {
        int k=g.degree(w);
        if (k==1 && g.size()==2) ++expected;
        if (k==2 && (g.degree(g.neighbor(w,0))==1 || g.degree(g.neighbor(w,1))==1)) ++expected;
        if (k==3) {
            int pairs=0;
            for (int i=0;i<3;++i) pairs+=g.linked(g.neighbor(w,i),g.neighbor(w,(i+1)%3));
            expected+=pairs==1?2:pairs==2;
        }
    }
    assert(expected==death2/2);
    assert(DistinctCensus(g).triangles==g.edges()-g.size()+1);
    births+=complete2/2;
    deaths+=expected;
    bare+=s.mass;
}

int main() {
    int64_t births=0,deaths=0,bare=0;
    for (unsigned id=3086;id<3090;++id) for (int n : {1,3,41}) {
        FastFace s(id,n==1?Path:n==3?Cycle:Star,n);
        FastFilter f(id);
        for (int t=0;t<2048;++t) {
            if (t<64 || t%16==0) census(s,births,deaths,bare);
            auto e=s.step(f,true);
            if (e.split && e.y>=0) assert(s.net.linked(s.net.births()-1,e.y));
            s.check();
        }
        assert(f.forbidden_deaths==0);
    }
    std::cout<<"births deaths uncovered mass "<<births<<" "<<deaths<<" "<<bare<<"\n";
    assert(births>deaths && deaths>0 && bare>0);
}
