// Simultaneous watches at the same centers, shared by U-005a.11 and .13.
#pragma once
#include "contacts.cuh"
#include <limits>

namespace universe {
struct Watch {
    int center, other=-1, initial_degree, K=0, M=0;
    int X=0;
    double W=0;
    unsigned policy;
    bool degree_choice;
    Random rng;
    Watch(const Network &g, int v, unsigned id, unsigned i, unsigned which, unsigned code, bool use_degree)
        : center(v), initial_degree(g.degree(v)), policy(which), degree_choice(use_degree),
          rng{code,id,9,i,which} {
        renew(g);
    }
    void renew(const Network &g) {
        if (policy==0) {
            other=g.neighbor(center,rng.draw(g.degree(center)));
            return;
        }
        int best=std::numeric_limits<int>::min();
        std::vector<int> candidates;
        g.visit_neighbors(center, [&](int x) {
            int w=degree_choice ? g.degree(x)
                : g.inverse_eligible(center,x)+g.inverse_eligible(x,center);
            int score=policy==1 ? -w : w;
            if (score>best) {
                best=score;
                candidates.clear();
            }
            if (score==best) candidates.push_back(x);
        });
        other=candidates[rng.draw(int(candidates.size()))];
    }
};

struct Watches {
    std::vector<Watch> hands;
    std::vector<int> occupancy;
    std::vector<Random> branch;
    int ticks=0;

    Watches(const Network &g, unsigned id, unsigned code=63, bool use_degree=false, bool uniform=false)
        : occupancy(g.births()) {
        const auto sites=g.live_ids();
        Random draw{code,id,8};
        if (uniform) branch.reserve(3*timekeepers);
        auto sample=draw.sample(g.size(),timekeepers);
        hands.reserve(3*timekeepers);
        for (unsigned i=0;i<timekeepers;++i) {
            for (unsigned p=0;p<3;++p) {
                hands.emplace_back(g, sites[sample[i]],id,i,p,code,use_degree);
                if (uniform) branch.emplace_back(Random{code,id,10,i,p});
                ++occupancy[hands.back().center];
                ++occupancy[hands.back().other];
            }
        }
    }

    void observe(const Network &g, Event e, bool audit) {
        if (e.split) occupancy.push_back(0);
        // A transfer changes just one old contact. Only marks at the
        // absorbed endpoint can move on an accepted contraction.
        if (!audit && (e.v<0 || !occupancy[e.split ? e.v : e.x])) return;
        int total=0;
        for (size_t index=0;index<hands.size();++index) {
            Watch &w=hands[index];
            int a=w.center, b=w.other;
            bool hit=(a==e.v && b==e.x) || (a==e.x && b==e.v);
            if (!e.split && e.v>=0) {
                if (a==e.x) w.center=e.v;
                if (b==e.x) w.other=e.v;
            }
            if (audit) {
                bool merged=w.center==w.other;
                bool transferred=!merged && !g.linked(w.center,w.other);
                if (merged!=(hit && !e.split) || transferred!=(hit && e.split))
                    throw std::logic_error("loss detector");
            }
            if (hit) {
                if (e.split) {
                    ++w.K;
                    // Transfer leaves the old parent's degree unchanged.
                    int choices=branch.empty() ? 1 : std::max(1,g.degree(e.v)-1);
                    w.W+=1./choices;
                    if (branch.empty() || branch[index].draw(choices)==0) ++w.X;
                    ticks+=w.policy==0;
                } else ++w.M;
                if (g.edges()) w.renew(g);
            }
            if (a!=w.center) { --occupancy[a]; ++occupancy[w.center]; }
            if (b!=w.other) { --occupancy[b]; ++occupancy[w.other]; }
            if (!w.policy) total+=w.K;
        }
        if (total!=ticks) throw std::logic_error("watch total");
    }
};
}  // namespace universe
