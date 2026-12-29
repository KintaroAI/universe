// U-001g.15. Keep separate records of marks with uninterrupted identity.
#include "growth.cuh"
#include "distinct.hpp"

void trial(unsigned id, int power, const fs::path &path, Accelerator *gpu) {
    int last=1<<power;
    for (bool unique : {false,true}) {
        UniformMoves s(id);
        DistinctFilter filter(id);
        Log log;
        std::ostringstream counts, extra, alive;
        counts<<"hit,n,m,attempts,splits,merges,rejected,empty,mismatch,redraws,fallback,B,C,a,cv\n"
              <<std::setprecision(17);
        extra<<"n,B,C,T,P,b,c,rejected_b,rejected_c,accepted_b,accepted_c\n";
        std::vector<int> marks;
        for (int n=initial;n<=last;n=n==initial ? 4096 : 4*n) {
            while (s.net.size()<n && s.attempts<8*last) {
                if (unique) filter.step(s);
                else s.step();
            }
            if (s.net.size()!=n) break;
            if (n==initial) marks=s.net.live_ids();
            record(counts,s,true);
            DistinctCensus r(s.net);
            extra<<n<<','<<r.B<<','<<r.C<<','<<r.triangles<<','<<r.paths<<','
                 <<r.b<<','<<r.c<<','<<filter.rejected_births<<','<<filter.rejected_deaths<<','
                 <<filter.doubled_births<<','<<filter.doubled_deaths<<'\n';
            alive<<n;
            // Every live vertex has positive degree at these crossings.
            for (int v : marks) alive<<','<<(s.net.degree(v)>0);
            alive<<'\n';
            observe(log,s.net,s.attempts,60,0,id,gpu,marks);
        }
        record(counts,s,false);
        auto target=path/(unique ? "distinct" : "complete");
        log.save(target);
        auto write=[&](const std::string &name,const std::ostringstream &data) {
            std::ofstream file(target/name);
            file<<data.str();
            file.close();
            if (!file) throw std::runtime_error("failed writing "+name);
        };
        write("counts.csv",counts);
        write("census.csv",extra);
        write("alive.csv",alive);
    }
}

int main(int argc,char **argv) { return run_queue(argc,argv,trial); }
