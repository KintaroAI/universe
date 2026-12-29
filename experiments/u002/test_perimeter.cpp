#include "perimeter.hpp"
#include <iostream>

using namespace perimeter;

static void erase(Network &g,Track &t,int v,int x,Random &rng) {
    int y=g.inverse_share(v,x),other=-1;
    assert(y>=0);
    g.visit_neighbors(x,[&](int u){if (u!=v && u!=y) other=u;});
    for (int i=0;i<g.edges();++i) for (bool flip:{false,true}) {
        if (g.direction(i,flip)!=std::make_pair(v,x)) continue;
        Event e=g.propose(false,true,i,flip,rng);
        e.y=y;
        auto prev=t.r;
        t.step(g,e,other);
        compare(prev,g,e,other,t);
        return;
    }
    throw std::logic_error("test missed edge");
}

int main() {
    Random rng{83,0};
    int cases=0;
    for (int k:{4,5,6,7,14}) {
        Network g(Cycle,k);
        Circuit r(k);
        std::iota(r.begin(),r.end(),0);
        Track t(g,r);
        auto first=g.split_chosen(0,1,k-1,rng);
        t.step(g,first,-1);
        compare(r,g,first,-1,t);
        assert(!t.lost && t.slide==1 && t.size()==k && !t.has(0));
        {
            auto copy=g;
            auto s=t;
            erase(copy,s,0,k,rng);
            assert(!s.lost && s.sub==1 && s.r==r);
        }
        {
            auto copy=g;
            auto s=t;
            erase(copy,s,k-1,k,rng);
            assert(s.contract==1 && s.size()==k-1 && s.lost==(k==4?Triangle:Live));
        }
        auto next=g.split_chosen(k,1,0,rng);
        r=t.r;
        t.step(g,next,-1);
        compare(r,g,next,-1,t);
        assert(t.insert==1 && !t.lost && t.size()==k+1);
        erase(g,t,k,k+1,rng);
        assert(!t.lost && t.r==r);
        cases+=5;
    }
    std::cout<<"perimeter changes "<<cases<<"\n";
}
