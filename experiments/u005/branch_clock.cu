// U-005a.13. Graph-only forecasts with unfiltered and branch-specific watches.
#include "../u001/device_queue.cuh"
#include "../u001/balanced.hpp"
#include "probe.cuh"
#include "watches.cuh"
#include <fstream>
#include <iomanip>
#include <type_traits>

template<class State>
void run(State &s, const char *name, unsigned id, int power, const fs::path &out, Accelerator *gpu) {
    constexpr bool uniform=std::is_same_v<State,UniformMoves>;
    constexpr bool matched=std::is_same_v<State,Matched>;
    constexpr int start=16384;
    const int last=1<<power, cap=8*last;
    if (power<16) throw std::logic_error("need a full quadrupling");
    auto &g=s.net;
    std::ofstream meta(out/(std::string(name)+".csv"));
    std::ofstream clocks(out/(std::string(name)+"-clocks.csv"));
    std::ofstream stop(out/(std::string(name)+"-stop.txt"));
    meta << std::setprecision(17) << "n,t,accepted,m,D,B,C,G\n";
    clocks << std::setprecision(17) << "n,index,policy,K,X,W\n";
    std::vector<int> marks;
    while (g.size()<start && s.attempts<cap) {
        s.step();
        if (g.size()==markers && marks.empty()) marks=g.live_ids();
    }
    if (g.size()==start) {
        auto graph=g.snapshot(markers,marks);
        std::vector<int> labels;
        if (gpu) gpu->run(graph,graph.markers,&labels);
        else reference(graph,graph.markers,&labels);
        Rates r=coefficients(graph,labels);
        const auto &p=r.paths;
        int64_t B=uniform ? r.births : 2*g.edges();
        double C=matched ? r.matched : r.contractions;
        double inc=uniform ? p.complete_split : 2*p.S;
        double dec=matched ? p.matched_loss : p.twice_union;
        if (!p.D || B<=C) throw std::logic_error("invalid initial state");
        if (p.D!=measure(g,marks,gpu,false).D) throw std::logic_error("path sum");
        double G=(inc-dec)/(2*p.D);
        Watches watches(g,id,65,true,uniform);
        int placed=s.attempts;
        for (int target=start;target<=last;target*=4) {
            while (g.size()<target && g.edges() && s.attempts<cap) {
                Event e=s.step();
                watches.observe(g,e,!gpu && s.attempts-placed<=4096);
            }
            if (g.size()!=target) break;
            s.check();
            auto D=target==start ? p.D : measure(g,marks,gpu,false).D;
            meta << target << ',' << s.attempts << ',' << g.splits+s.merges << ','
                 << g.edges() << ',' << D << ',' << B << ',' << C << ',' << G << '\n';
            for (int j=0;j<int(watches.hands.size());++j) {
                const Watch &w=watches.hands[j];
                clocks << target << ',' << j/3 << ',' << w.policy << ',' << w.K
                       << ',' << w.X << ',' << w.W << '\n';
            }
        }
    }
    stop << g.size() << ' ' << s.attempts << ' ' << g.splits << ' ' << s.merges;
    if constexpr (uniform) stop << ' ' << s.redraws;
    else stop << " 0";
    stop << '\n';
    clocks.close();
    meta.close();
    stop.close();
    if (!meta || !clocks || !stop) throw std::runtime_error("record failure");
}

void trial(unsigned id, int power, const fs::path &dir, Accelerator *gpu) {
    { Process s(Arm::Inverse,id); run(s,"inverse",id,power,dir,gpu); }
    { Matched s(id); run(s,"matched",id,power,dir,gpu); }
    { UniformMoves s(id); run(s,"uniform",id,power,dir,gpu); }
}

int main(int argc, char **argv) { return run_queue(argc,argv,trial); }
