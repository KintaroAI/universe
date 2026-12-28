// U-005a.11. Three simultaneous passive watches per site on the same history.
#include "../u001/device_queue.cuh"
#include "../u001/fair.hpp"
#include "probe.cuh"
#include <iomanip>
#include <fstream>

struct Watch {
    int center, other=-1, initial_degree, K=0, M=0;
    unsigned policy;
    Random rng;
    Watch(const Network &g, int v, unsigned id, unsigned i, unsigned which)
        : center(v), initial_degree(g.degree(v)), policy(which), rng{63,id,9,i,which} {
        renew(g);
    }
    void renew(const Network &g) {
        if (policy==0) {
            other=g.neighbor(center,rng.draw(g.degree(center)));
            return;
        }
        int best=-3;
        std::vector<int> candidates;
        g.visit_neighbors(center, [&](int x) {
            int w=g.inverse_eligible(center,x)+g.inverse_eligible(x,center);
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
    int ticks=0;

    Watches(const Network &g, unsigned id) : occupancy(g.births()) {
        const auto sites=g.live_ids();
        Random draw{63,id,8};
        auto sample=draw.sample(g.size(),timekeepers);
        hands.reserve(3*timekeepers);
        for (unsigned i=0;i<timekeepers;++i) {
            for (unsigned p=0;p<3;++p) {
                hands.emplace_back(g, sites[sample[i]],id,i,p);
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
        for (Watch &w : hands) {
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

void trial(unsigned id, int power, const fs::path &path, Accelerator *gpu) {
    Process s(Arm::Inverse,id);
    Network &g=s.net;
    const int cap=1<<23, start=1<<power;
    std::vector<int> locations;
    while (g.size()<start && s.attempts<cap) {
        s.step();
        if (g.size()==markers && locations.empty()) locations=g.live_ids();
    }
    std::ofstream epoch(path/"epochs.csv"), clock(path/"clock.csv"), stop(path/"stop.txt");
    epoch << std::setprecision(17)
          << "index,ticks,t,s,c,j,e,n,m,D,exposure,initial_rate\n";
    clock << "index,center,policy,degree,K,M\n";
    int reading=0;
    if (g.size()==start) {
        Watches watches(g,id);
        int first=s.attempts;
        double exposure=0, rate=0;
        for (;reading<=4;++reading) {
            int target=reading*timekeepers/2;
            while (watches.ticks<target && g.size()>1 && g.size()<(1<<21) && s.attempts<cap) {
                exposure+=.5/g.edges();
                Event action=s.step();
                watches.observe(g,action,!gpu && s.attempts-first<=4096);
            }
            if (watches.ticks<target) break;
            s.check();
            int64_t distance=0;
            if (!reading) {
                auto graph=g.snapshot(markers,locations);
                auto weights=direction_weights(graph);
                std::vector<int> labels;
                if (gpu) gpu->run(graph,graph.markers,&labels);
                else reference(graph,graph.markers,&labels);
                auto t=rate_totals(graph,labels,&weights);
                if (!t.D) throw std::logic_error("zero initial sum");
                distance=t.D;
                rate=(t.S-.5*t.twice_union)/t.D;
            } else distance=measure(g,locations,gpu,false).D;
            epoch << reading << ',' << watches.ticks << ',' << s.attempts << ',' << g.splits
                  << ',' << s.merges << ',' << s.rejected << ',' << s.empty << ',' << g.size()
                  << ',' << g.edges() << ',' << distance << ',' << exposure << ',' << rate << '\n';
            for (int j=0;j<int(watches.hands.size());++j) {
                auto &w=watches.hands[j];
                clock << reading << ',' << j/3 << ',' << w.policy << ',' << w.initial_degree
                      << ',' << w.K << ',' << w.M << '\n';
            }
        }
    }
    s.check();
    stop << reading << ' ' << g.size() << ' ' << s.attempts << ' ' << g.splits << ' '
         << s.merges << ' ' << s.rejected << ' ' << s.empty << '\n';
    epoch.close();
    clock.close();
    stop.close();
    if (!epoch || !clock || !stop) throw std::runtime_error("write failed");
}

int main(int argc, char **argv) {
    return run_queue(argc,argv,trial);
}
