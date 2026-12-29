// U-005a.16. First inbound link. Each original identity leaves the sample once.
#include "orientation.hpp"
#include <iomanip>
#include <iostream>
#include <sstream>
#include <memory>
#include <tuple>

using namespace universe;

std::string simulate(int id, int end, bool validate) {
    std::ostringstream out;
    out<<std::setprecision(17);
    Oriented a(id);
    auto &s=a.s;
    auto &g=s.net;
    while (g.size()<16384 && s.attempts<8*end) a.step();
    if (g.size()!=16384) throw std::logic_error("arrival cap");
    std::vector<int> targets;
    std::vector<char> active(g.births(),0);
    std::vector<double> clock(g.births(),0);
    for (int x : g.live_ids()) {
        a.check(x);
        if (g.degree(x)==2) {
            targets.push_back(x);
            active[x]=1;
        }
    }
    // Slow reference observes the original neighbors before replaying each event.
    std::unique_ptr<Oriented> before;
    if (validate) before=std::make_unique<Oriented>(a);
    auto ref_clock=clock;
    auto alive=active;
    auto waiting=[&](int x){return x<int(active.size()) && active[x];};
    for (int n=65536;n<=end;n*=4) {
        while (g.size()<n && s.attempts<8*end) {
            auto e=a.step();
            if (e.split) {
                // Original neighbors are current neighbors except the newborn,
                // plus the transferred endpoint. The parent's degree is unchanged.
                auto add=[&](int x){if (waiting(x)) clock[x]+=1./g.degree(e.v);};
                g.visit_neighbors(e.v,add);
                add(e.x);
                if (waiting(e.y)) {
                    assert(g.degree(e.y)==3 && a.points(g.births()-1,e.y));
                    active[e.y]=0;
                }
            } else {
                assert(!waiting(e.x)); // removed
            }
            if (validate) {
                auto &old=before->s.net;
                for (int x : targets) if (alive[x]) {
                    assert(old.degree(x)==2);
                    if (e.split && old.linked(x,e.v)) ref_clock[x]+=1./old.degree(e.v);
                    assert(ref_clock[x]==clock[x] && g.degree(x)>=2);
                    alive[x]=g.degree(x)==2;
                    assert(alive[x]==active[x]);
                }
                auto r=before->step();
                assert(std::tie(r.v,r.x,r.y,r.split)==std::tie(e.v,e.x,e.y,e.split));
            }
        }
        if (g.size()!=n) throw std::logic_error("arrival cap");
        s.check();
        int waiting_count=0;
        double sum=0;
        for (int x : targets) {
            if (active[x]) {
                ++waiting_count;
                assert(g.degree(x)==2);
                a.check(x);
            } else assert(clock[x]>0);
            sum+=clock[x];
        }
        out<<id<<','<<n<<','<<s.attempts<<','<<s.merges<<','<<s.redraws
           <<','<<targets.size()<<','<<waiting_count<<','<<sum<<'\n';
    }
    return out.str();
}

int main(int argc,char **argv) {
    if (argc!=4) return 2;
    int first=std::stoi(argv[1]), end=std::stoi(argv[2]), power=std::stoi(argv[3]);
    if (first<0 || end<=first || (power!=16 && power!=20)) return 2;
    std::cout<<"id,n,t,merges,redraws,targets,waiting,clock\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int i=first;i<end;++i) {
        auto record=simulate(i,1<<power,power==16);
        #pragma omp ordered
        std::cout<<record<<std::flush;
    }
}
