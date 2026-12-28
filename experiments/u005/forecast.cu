// U-005a.03–04. Two stopping rules on the very same graph history.
#include "../u001/measure.cuh"
#include "contacts.cuh"
#include "rate.hpp"
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>

using namespace universe;
namespace fs = std::filesystem;
constexpr int start=4096, peers=64, limit=1<<24;

Totals measure(const Network &net, const std::vector<int> &probes,
               Accelerator *gpu, bool rates) {
    auto g=net.snapshot(markers,probes);
    std::vector<int> labels;
    auto ptr=rates ? &labels : nullptr;
    auto rows=gpu ? gpu->run(g,g.markers,ptr) : reference(g,g.markers,ptr);
    int64_t sum=0;
    for (int i=0; i<markers; ++i) {
        auto row=rows.data()+i*width(markers);
        if (row[markers]<0 || row[i]!=0) throw std::logic_error("invalid root");
        for (int j=i+1; j<markers; ++j) {
            if (row[j]<0 || row[j]!=rows[j*width(markers)+i])
                throw std::logic_error("asymmetric distance");
            sum+=row[j];
        }
    }
    if (!rates) return {sum,0,0};
    Totals result=rate_totals(g,labels);
    if (result.D!=sum) throw std::logic_error("distance sum mismatch");
    return result;
}

void trial(unsigned p, unsigned id, const fs::path &out, Accelerator *gpu, int horizon) {
    Network net(Path,1);
    Random events{52,p,id,0}, sites{52,p,id,4};
    int steps=0;
    std::vector<int> probes;
    while (net.size()<start && steps<limit) {
        bool split=unsigned(events.draw(100))<p;
        if (net.edges()) net.update(Both,split,sites);
        else if (split) net.split_singleton();
        if (net.size()==markers && probes.empty()) probes=net.live_ids();
        ++steps;
    }
    if (net.size()!=start) throw std::runtime_error("clock start not reached");
    std::ostringstream epochs,hits;
    epochs<<"reading,ticks,attempts,sites,edges,D,M,S,exposure\n"<<std::setprecision(17);
    hits<<"peer,ticks,attempts,sites,D,exposure\n"<<std::setprecision(17);
    Bank bank(net,p,id,52,peers);
    bool heard[peers]={};
    int first=steps;
    double exposure=0;
    for (int reading=0; reading<=horizon; ++reading) {
        while (bank.ticks<reading*timekeepers && net.size()<(1<<22) && steps<limit) {
            if (!net.edges()) throw std::runtime_error("unavailable clock contact");
            exposure+=1./net.edges();  // Diagnostic only. Does not set either stop.
            Event e=net.update(Both,unsigned(events.draw(100))<p,sites);
            bank.observe(net,e,p,!gpu && steps-first<4096);
            ++steps;
            if (p!=95 || !bank.hit_any) continue;
            int64_t distance=-1;
            for (int i=0; i<peers; ++i) {
                if (heard[i] || !bank.clocks[timekeepers+i].contacts) continue;
                if (bank.clocks[timekeepers+i].contacts!=1)
                    throw std::logic_error("missed an observer");
                heard[i]=true;
                if (distance<0) distance=measure(net,probes,gpu,false).D;
                hits<<i<<','<<bank.ticks<<','<<steps<<','<<net.size()<<','
                    <<distance<<','<<exposure<<'\n';
            }
        }
        if (bank.ticks<reading*timekeepers) {
            std::cerr<<"Capped p="<<p<<" id="<<id<<" sites="<<net.size()<<'\n';
            break;
        }
        Totals t=measure(net,probes,gpu,true);
        epochs<<reading<<','<<bank.ticks<<','<<steps<<','<<net.size()<<','
              <<net.edges()<<','<<t.D<<','<<t.M<<','<<t.S<<','<<exposure<<'\n';
    }
    auto dir=out/(std::to_string(p)+"-"+std::to_string(id));
    if (!fs::create_directory(dir)) throw std::runtime_error("output exists");
    auto write=[&](const char *name,const std::ostringstream &content) {
        std::ofstream file(dir/name);
        file<<content.str();
        file.close();
        if (!file) throw std::runtime_error("write failed");
    };
    write("epochs.csv",epochs);
    write("hits.csv",hits);
}

int main(int argc, char **argv) {
    if (argc!=7) {
        std::cerr<<"usage: forecast FIRST END_EXCLUSIVE STRIDE OUT cpu|gpu TICKS\n";
        return 2;
    }
    unsigned first=std::stoul(argv[1]), last=std::stoul(argv[2]), stride=std::stoul(argv[3]);
    bool cpu=std::string(argv[5])=="cpu";
    int horizon=std::stoi(argv[6]);
    if (first>=last || !stride || !fs::is_directory(argv[4])
        || (!cpu && std::string(argv[5])!="gpu") || horizon<1 || horizon>3) return 2;
    Accelerator device;
    std::vector<std::pair<unsigned,unsigned>> jobs;
    for (unsigned id=first; id<last; id+=stride)
        for (unsigned p : {80u,95u}) jobs.emplace_back(p,id);
    #pragma omp parallel for schedule(dynamic)
    for (int i=0; i<int(jobs.size()); ++i) {
        auto [p,id]=jobs[i];
        trial(p,id,argv[4],cpu ? nullptr : &device,horizon);
        #pragma omp critical
        std::cout<<p<<" "<<id<<std::endl;
    }
}
