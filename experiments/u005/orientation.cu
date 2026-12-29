// U-005b.03. Exactly two outgoing links per live site in the new arm.
#include "orientation.hpp"
#include "../u001/device_queue.cuh"
#include "../u001/scale_log.cuh"
#include <array>

// Direction checks are shared with the static reachability experiment.

void run(unsigned id, int last, const fs::path &dir, Accelerator *gpu, bool directed) {
    Oriented history(id);
    auto &s=history.s;
    auto &g=s.net;
    Log log;
    std::vector<int> marks;
    std::ostringstream rows;
    rows<<"n,m,attempts,splits,merges,fallback,redraws,B,C,active,leaves\n";
    for (int n=initial;n<=last;n=n==initial ? 4096 : n*4) {
        while (g.size()<n && s.attempts<8*last) {
            if (directed) history.step();
            else s.step();
        }
        if (g.size()!=n) throw std::logic_error("arrival cap");
        s.check();
        if (n==initial) marks=g.live_ids();
        int64_t C=0, active=0, leaves=0;
        for (int v : g.live_ids()) {
            leaves+=g.degree(v)==1;
            if (directed) history.check(v);
            g.visit_neighbors(v,[&](int w) {
                if (directed) assert(history.points(v,w)!=history.points(w,v));
                int y=g.inverse_share(v,w);
                if (y>=0) {
                    ++C;
                    active+=!directed || history.points(w,y);
                }
            });
        }
        assert(!directed || !leaves);
        rows<<n<<','<<g.edges()<<','<<s.attempts<<','<<g.splits<<','<<s.merges<<','
            <<g.fallback<<','<<s.redraws<<','<<s.choices.total()<<','<<C<<','<<active
            <<','<<leaves<<'\n';
        observe(log,g,s.attempts,60,0,id,gpu,marks);
    }
    log.save(dir);
    std::ofstream file(dir/"counts.csv");
    file<<rows.str();
    file.close();
    if (!file) throw std::logic_error("cannot save arrow ledger");
}

void trial(unsigned id,int power,const fs::path &path,Accelerator *gpu) {
    run(id,1<<power,path/"plain",gpu,false);
    run(id,1<<power,path/"directed",gpu,true);
}

int main(int argc,char **argv) { return run_queue(argc,argv,trial); }
