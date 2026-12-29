// Common records and crossing schedule for U-001g.09 and .11.
#pragma once
#include "balanced.hpp"
#include "device_queue.cuh"
#include "scale_log.cuh"
#include <cmath>
#include <iomanip>
#include <type_traits>

template<class State>
void record(std::ostringstream &out, const State &s, bool hit, std::ostream *extra=nullptr) {
    s.check();
    auto &g=s.net;
    int idle=0, empty=0, miss=0, redraw=0;
    bool ordinary=false;
    if constexpr (std::is_same_v<State,UniformMoves>) {
        redraw=s.redraws;
        ordinary=s.ordinary;
    }
    else {
        idle=s.rejected;
        miss=s.mismatches;
        empty=s.empty;
    }
    out << hit << ',' << g.size() << ',' << g.edges() << ',' << s.attempts << ','
        << g.splits << ',' << s.merges << ',' << idle << ',' << empty << ','
        << miss << ',' << redraw << ',' << g.fallback;
    if (!hit) { out << ",,,,\n"; return; }

    int64_t B=0, C=0, total=0;
    int leaves=0;
    auto branches=[&](int k){return std::max(ordinary ? 0 : 1,k-1);};
    double squared=0, reverse=0;
    for (int v : g.live_ids()) {
        int k=g.degree(v), c=branches(k);
        B+=int64_t(k)*c;
        leaves+=k==1;
        g.visit_neighbors(v,[&](int x) {
            if (g.inverse_share(v,x)>=(ordinary ? 0 : -1)) {
                assert(c>0);
                ++C;
                reverse+=1./c;
            }
            if (v<x) {
                int sum=c+branches(g.degree(x));
                total+=sum;
                squared+=double(sum)*sum;
            }
        });
    }
    if (extra) *extra << g.size() << ',' << leaves << '\n';
    if (B!=total || (ordinary ? 3 : 2)*C>B || reverse>g.edges()+1e-7)
        throw std::runtime_error("channel count");
    double cv=0;
    if constexpr (std::is_same_v<State,UniformMoves>) {
        if (B!=s.choices.total()) throw std::logic_error("stale sampler");
        cv=std::sqrt(std::max(0.,squared*g.edges()/(double(B)*B)-1));
    }
    out << ',' << B << ',' << C << ',' << reverse << ',' << cv << '\n';
}

template<class State>
void run(State &s, const char *arm, unsigned id, int last, const fs::path &path,
         Accelerator *gpu, std::ostream *extra=nullptr) {
    Log log;
    std::ostringstream counts;
    counts << "hit,n,m,attempts,splits,merges,rejected,empty,mismatch,redraws,fallback,B,C,a,cv\n"
           << std::setprecision(17);
    std::vector<int> marks;
    for (int n=initial;n<=last;n=n==initial ? 4096 : 4*n) {
        while (s.net.size()<n && s.attempts<8*last) s.step();
        if (s.net.size()!=n) break;
        if (n==initial) marks=s.net.live_ids();
        record(counts,s,true,extra);
        observe(log,s.net,s.attempts,60,0,id,gpu,marks);
    }
    record(counts,s,false);
    log.save(path/arm);
    std::ofstream file(path/arm/"counts.csv");
    file << counts.str();
    file.close();
    if (!file) throw std::runtime_error("cannot write ledger");
}
