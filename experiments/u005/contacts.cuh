// Contact observation only. Clock choices never affect a graph update.
#pragma once
#include "../u001/network.hpp"

namespace universe {
constexpr int markers=127, timekeepers=256;

struct Clock {
    int center, other, initial_degree, contacts=0, splits=0;
    double weighted=0;
};

struct Bank {
    std::vector<Clock> clocks;
    std::vector<Random> draws;
    std::vector<int> occupancy;
    int ticks=0;
    bool hit_any=false;

    Bank(const Network &g, unsigned p, unsigned id, unsigned prefix=50, int uniform_peers=0)
        : occupancy(g.births(), 0) {
        int hands=uniform_peers ? timekeepers+uniform_peers : 512;
        assert(g.size()>=hands);
        Random seed{prefix, p, id, 8};
        auto live = g.live_ids();
        auto order = seed.sample(g.size(),g.size());
        if (!uniform_peers) std::stable_sort(order.begin()+timekeepers, order.end(), [&](int a,int b) {
            return g.degree(live[a]) < g.degree(live[b]);
        });
        draws.reserve(hands);
        for (unsigned i=0; i<unsigned(hands); ++i) {
            int index = uniform_peers || i<384 ? i : g.size()-(hands-i);
            int v=live[order[index]];
            draws.push_back(Random{prefix,p,id,9,i});
            int other=g.neighbor(v, draws.back().draw(g.degree(v)));
            clocks.push_back({v,other,g.degree(v)});
            ++occupancy[v];
            ++occupancy[other];
        }
    }

    void observe(const Network &g, Event e, unsigned p, bool audit) {
        hit_any=false;
        int hands=int(clocks.size());
        if (e.split) occupancy.push_back(0);
        // On a split the only clocks that could change have an endpoint at
        // v. On a contraction only marks at the absorbed ID x can move.
        if (!audit && !occupancy[e.split ? e.v : e.x]) return;
        int total=0;
        for (int i=0; i<hands; ++i) {
            Clock &c=clocks[i];
            int a=c.center, b=c.other;
            bool hit=(a==e.v && b==e.x) || (a==e.x && b==e.v);
            if (e.split && a==e.v) {
                ++c.splits;
                // With transfer and sharing the parent's degree is unchanged.
                c.weighted += 200./(p*g.degree(a));
            }
            if (!e.split) {
                if (a==e.x) c.center=e.v;
                if (b==e.x) c.other=e.v;
            }
            if (audit) assert(hit == !g.linked(c.center,c.other));
            if (hit) {
                hit_any=true;
                ++c.contacts;
                ticks += i<timekeepers;
                c.other=g.neighbor(c.center,draws[i].draw(g.degree(c.center)));
            }
            if (a!=c.center) { --occupancy[a]; ++occupancy[c.center]; }
            if (b!=c.other) { --occupancy[b]; ++occupancy[c.other]; }
            if (audit) {
                assert(g.linked(c.center,c.other));
                if (i<timekeepers) total += c.contacts;
            }
        }
        if (audit) {
            assert(total==ticks);
            assert(std::accumulate(occupancy.begin(),occupancy.end(),0)==2*hands);
        }
    }
};
}  // namespace universe
