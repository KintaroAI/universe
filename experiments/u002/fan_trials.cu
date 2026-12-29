// U-002a.12. Stop, peel, and branch at a chord on identical graphs.
#include "../u001/device_queue.cuh"
#include "../u005/return_length.hpp"
#include "perimeter_metric.cuh"
#include "fan.hpp"
#include <fstream>

namespace {
using namespace perimeter;

void parity(const Family &f,const Bit &sign) {
    if (!sign.live) return;
    bool p=false;
    for (const auto &t:f.members)
        for (int i=0;i<t.size();++i) p^=sign.sign(t.r[i],t.r[(i+1)%t.size()]);
    if (!p) throw std::runtime_error("odd sum missing");
}

void run(unsigned id,int power,const fs::path &path,Accelerator *gpu) {
    if (power>18) throw std::invalid_argument("maximum power 18");
    std::ofstream out(path/"fan.csv");
    out<<"id,age,n,steps,merges,redraws,sign,stop,loss_at,triangle,added,shorter,dropped,"
        "chords,branches,old,initial,pieces,total,longest,unique,new,zero,matches,all_long,rank,D,pairs\n";
    returns::World w(id);
    const auto &g=w.s.net;
    auto start=square(g,w.origin,id);
    assert(w.a.sign(w.origin,start.back()));
    Family f(g,start);
    Observer old(g);
    auto goal=response(old,start);
    assert(goal.any());
    int end=0;
    for (int a=1;a<=(1<<(power-6));a*=4) {
        int n=w.n*a;
        while (g.size()<n && w.s.attempts-w.placed<8*n) {
            int64_t before=f.excess,chords=f.chords;
            Event e=w.step();
            f.step(g,e,w.f.other,w.s.attempts);
            old.update(g,e,w.f.other);
            if (!e.split) assert(f.excess<=before);
            if (power==12 || f.chords>chords) {
                parity(f,w.a);
                Information info(g,f,old,goal);
                if (w.a.live) assert(info.initial);
            }
            if (!end && f.members.empty()) end=w.s.attempts;
            assert(!end || (f.members.empty() && !w.a.live));
        }
        if (g.size()!=n) throw std::runtime_error("missed fan crossing");
        w.s.check();
        parity(f,w.a);
        Information info(g,f,old,goal);
        assert(!w.a.live || info.initial);
        int k=int(info.sites.size()),fresh=0;
        Spread d;
        if (k) {
            for (int v:info.sites) fresh+=v>w.origin;
            auto compact=g.snapshot(k,info.sites);
            d.measure(compact,compact.markers,gpu);
        }
        out<<id<<','<<a<<','<<n<<','<<w.s.attempts<<','<<w.s.merges<<','<<w.s.redraws
           <<','<<w.a.live<<','<<f.first<<','<<f.failed<<','<<f.triangle<<','<<f.added
           <<','<<f.shorter<<','<<f.dropped<<','<<f.chords<<','<<f.branches<<','<<old.dimension()
           <<','<<info.initial<<','<<f.members.size()<<','<<info.perimeter<<','<<info.longest
           <<','<<k<<','<<fresh<<','<<info.zero<<','<<info.matches<<','<<info.all_long
           <<','<<info.rank<<','<<d.diameter<<','<<d.total<<'\n';
    }
    out.close();
    if (!out) throw std::runtime_error("write error");
}
} // namespace

int main(int argc,char **argv) {return run_queue(argc,argv,run);}
