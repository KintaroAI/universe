#include "fan.hpp"
#include <iostream>
using namespace perimeter;

struct Fixture {
    Network g;
    Random rng{87,0};
    Circuit r;
    Family f;
    Observer old;
    Bits goal;
    static Circuit ring(int n) {
        Circuit a(n);
        std::iota(a.begin(),a.end(),0);
        return a;
    }
    explicit Fixture(int n):g(Cycle,n),r(ring(n)),f(g,r),old(g),goal(response(old,r)) {}
    void move(Event e,int other=-1) {
        old.update(g,e,other);
        f.step(g,e,other,g.splits+1);
        Information info(g,f,old,goal);
        assert(info.initial);
    }
    int add(int v,int x,int y) {
        move(g.split_chosen(v,x,y,rng));
        return g.births()-1;
    }
    void erase(int v,int x,int other) {
        int y=g.inverse_share(v,x);
        assert(y>=0 && g.linked(x,other));
        for (int i=0;i<g.edges();++i) for (bool flip:{false,true}) {
            if (g.direction(i,flip)!=std::make_pair(v,x)) continue;
            Event e=g.propose(false,true,i,flip,rng);
            e.y=y;
            move(e,other);
            return;
        }
        throw std::logic_error("missing edge");
    }
};

int main() {
    for (int n:{4,5,8,17}) {
        Fixture a(n);
        int w=a.add(1,2,0),y=a.add(w,2,0);
        int b=a.add(0,y,1);
        a.add(0,b,1);
        // Assign every possible pre-erasure response separately.
        Observer fresh(a.g);
        Bits joint=response(fresh,a.f.members.front().r);
        int share=a.g.inverse_share(0,w);
        a.erase(0,w,y);
        fresh.update(a.g,{false,0,w,share},y);
        Information info(a.g,a.f,a.old,a.goal);
        assert(a.f.first==Chord && !a.f.triangle && a.f.members.size()==2);
        assert(a.f.branches==1 && info.longest==n && info.perimeter==n+4);
        assert(info.matches==1 && info.zero==1 && info.rank==1);
        assert(info.all_long==(n>4));
        // If instead observed right before the erasure, the new
        // part can carry an independent distinction of that snapshot.
        Information both(a.g,a.f,fresh,joint);
        assert(both.rank==2 && !both.matches && !both.zero);
    }
    std::cout<<"four splits, all old signals on one piece, rank two when remeasured\n";
}
