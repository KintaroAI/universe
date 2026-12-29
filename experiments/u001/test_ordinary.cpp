// Check all split tickets and contractions against literal forward rebuilds.
#include "balanced.hpp"
#include <iostream>
#include <set>

using namespace universe;
using Edges=std::set<std::pair<int,int>>;

void connect(Edges &e, int a, int b) { if (a!=b) e.insert(std::minmax(a,b)); }

bool can_reverse(const Edges &edges, int v, int w) {
    Edges smaller;
    std::vector<int> row;
    for (auto [a,b] : edges) connect(smaller,a==w ? v : a,b==w ? v : b);
    for (auto [a,b] : smaller) {
        if (a==v) row.push_back(b);
        if (b==v) row.push_back(a);
    }
    for (int x : row) for (int y : row) {
        if (x==y) continue;
        Edges candidate=smaller;
        candidate.erase(std::minmax(v,x));
        connect(candidate,v,w);
        connect(candidate,w,x);
        connect(candidate,w,y);
        if (candidate==edges) return true;
    }
    return false;
}

int main() {
    for (int n : {1,2}) {
        UniformMoves s(0,Path,n,true);
        assert(!s.choices.total());
        bool failed=false;
        try { s.step(); } catch (const std::logic_error &) { failed=true; }
        assert(failed && !s.attempts);
    }
    int steps=0, directed=0, tickets=0;
    for (int id=3100;id<3132;++id) for (Shape shape : {Path,Cycle,Ring}) {
        UniformMoves s(id,shape,shape==Ring ? 5 : 3,true);
        auto &g=s.net;
        while (g.size()<16) {
            Edges links;
            int64_t mass=0;
            for (int v : g.live_ids()) g.visit_neighbors(v,[&](int x) {
                connect(links,v,x);
                g.visit_neighbors(v,[&](int y) {
                    if (x!=y) assert(s.choices.parent(mass++)==v);
                });
            });
            assert(mass==s.choices.total() && mass>0);
            int count=0;
            for (auto [a,b] : links) for (int v : {a,b}) {
                int x=v==a ? b : a;
                bool legal=can_reverse(links,v,x);
                assert((g.inverse_share(v,x)>=0)==legal);
                count+=legal;
                ++directed;
            }
            assert(3*count<=mass);
            tickets+=mass;
            ++steps;
            s.step();
            s.check();
        }
    }
    std::cout<<steps<<" states, "<<directed<<" directions, "<<tickets<<" split tickets\n";
}
