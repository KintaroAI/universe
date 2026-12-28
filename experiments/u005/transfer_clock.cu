// U-005a.11. Three simultaneous passive watches per site on the same history.
#include "../u001/device_queue.cuh"
#include "../u001/fair.hpp"
#include "probe.cuh"
#include <iomanip>
#include <fstream>

#include "watches.cuh"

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
