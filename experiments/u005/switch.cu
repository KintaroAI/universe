// U-005a.05. Intervene only on the future probability at clock start.
#include "probe.cuh"
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>

using namespace universe;
namespace fs = std::filesystem;
constexpr int start=4096, limit=1<<24;

void trial(unsigned prep, unsigned id, const fs::path &out, Accelerator *gpu) {
    Network initial(Path,1);
    Random event_state{53,prep,id,0}, site_state{53,prep,id,4};
    int first=0;
    std::vector<int> probes;
    while (initial.size()<start && first<limit) {
        bool split=unsigned(event_state.draw(100))<prep;
        if (initial.edges()) initial.update(Both,split,site_state);
        else if (split) initial.split_singleton();
        if (initial.size()==markers && probes.empty()) probes=initial.live_ids();
        ++first;
    }
    if (initial.size()!=start) throw std::runtime_error("clock start not reached");
    Bank hands(initial,prep,id,53,64);
    auto t0=measure(initial,probes,gpu,true);
    std::ostringstream rows;
    rows<<"future,target,ticks,attempts,sites,edges,D,M,S\n"<<std::setprecision(17);
    for (unsigned future : {80u,85u,90u,95u}) {
        Network net=initial;
        Random events=event_state,sites=site_state;
        Bank bank=hands;
        int steps=first;
        for (int target : {0,64,256,512}) {
            while (bank.ticks<target && net.size()<(1<<22) && steps<limit) {
                if (!net.edges()) throw std::runtime_error("unavailable clock contact");
                Event e=net.update(Both,unsigned(events.draw(100))<future,sites);
                bank.observe(net,e,future,!gpu && steps-first<4096);
                ++steps;
            }
            if (bank.ticks<target) {
                std::cerr<<"Capped "<<prep<<" "<<id<<" "<<future<<'\n';
                break;
            }
            Totals t=target ? measure(net,probes,gpu,true) : t0;
            rows<<future<<','<<target<<','<<bank.ticks<<','<<steps<<','<<net.size()<<','
                <<net.edges()<<','<<t.D<<','<<t.M<<','<<t.S<<'\n';
        }
    }
    auto path=out/(std::to_string(prep)+"-"+std::to_string(id)+".csv");
    if (fs::exists(path)) throw std::runtime_error("output exists");
    std::ofstream file(path);
    file<<rows.str();
    file.close();
    if (!file) throw std::runtime_error("write failed");
}

int main(int argc, char **argv) {
    if (argc!=6) {
        std::cerr<<"usage: change FIRST END_EXCLUSIVE STRIDE OUT cpu|gpu\n";
        return 2;
    }
    unsigned first=std::stoul(argv[1]), last=std::stoul(argv[2]), stride=std::stoul(argv[3]);
    bool cpu=std::string(argv[5])=="cpu";
    if (first>=last || !stride || !fs::is_directory(argv[4])
        || (!cpu && std::string(argv[5])!="gpu")) return 2;
    Accelerator device;
    std::vector<std::pair<unsigned,unsigned>> jobs;
    for (unsigned id=first; id<last; id+=stride)
        for (unsigned prep : {80u,95u}) jobs.emplace_back(prep,id);
    #pragma omp parallel for schedule(dynamic)
    for (int i=0; i<int(jobs.size()); ++i) {
        auto [prep,id]=jobs[i];
        trial(prep,id,argv[4],cpu ? nullptr : &device);
        #pragma omp critical
        std::cout<<prep<<" "<<id<<std::endl;
    }
}
