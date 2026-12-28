// U-005a.01. Stop on recorded contact changes, never on a fitted rate.
#include "../u001/measure.cuh"
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>

using namespace universe;
namespace fs = std::filesystem;
constexpr int markers=127, start=16384, hands=512, timekeepers=256;

struct Clock {
    int center, other, initial_degree, contacts=0, splits=0;
    double weighted=0;
};

struct Bank {
    std::vector<Clock> clocks;
    std::vector<Random> draws;
    std::vector<int> occupancy;
    int ticks=0;

    Bank(const Network &g, unsigned p, unsigned id) : occupancy(g.births(), 0) {
        Random seed{50, p, id, 8};
        auto live = g.live_ids();
        auto order = seed.sample(g.size(),g.size());
        std::stable_sort(order.begin()+timekeepers, order.end(), [&](int a,int b) {
            return g.degree(live[a]) < g.degree(live[b]);
        });
        draws.reserve(hands);
        for (unsigned i=0; i<hands; ++i) {
            int index = i<384 ? i : g.size()-(hands-i);
            int v=live[order[index]];
            draws.push_back(Random{50,p,id,9,i});
            int other=g.neighbor(v, draws.back().draw(g.degree(v)));
            clocks.push_back({v,other,g.degree(v)});
            ++occupancy[v];
            ++occupancy[other];
        }
    }

    void observe(const Network &g, Event e, unsigned p, bool audit) {
        if (e.split) occupancy.push_back(0);
        // On a split the only clocks that could change have an endpoint at
        // v. On a contraction only marks at the absorbed ID x can move.
        if (!audit && !occupancy[e.split ? e.v : e.x]) return;
        int total=0;
        for (int i=0; i<hands; ++i) {
            Clock &c=clocks[i];
            int a=c.center, b=c.other;
            bool hit=(a==e.v && b==e.x) || (a==e.x && b==e.v);
            if (e.split && a==e.v) {
                ++c.splits;
                // With transfer and sharing the parent's degree is unchanged.
                c.weighted += 200./(p*g.degree(a));
            }
            if (!e.split) {
                if (a==e.x) c.center=e.v;
                if (b==e.x) c.other=e.v;
            }
            if (audit) assert(hit == !g.linked(c.center,c.other));
            if (hit) {
                ++c.contacts;
                ticks += i<timekeepers;
                c.other=g.neighbor(c.center,draws[i].draw(g.degree(c.center)));
            }
            if (a!=c.center) { --occupancy[a]; ++occupancy[c.center]; }
            if (b!=c.other) { --occupancy[b]; ++occupancy[c.other]; }
            if (audit) {
                assert(g.linked(c.center,c.other));
                if (i<timekeepers) total += c.contacts;
            }
        }
        if (audit) {
            assert(total==ticks);
            assert(std::accumulate(occupancy.begin(),occupancy.end(),0)==2*hands);
        }
    }
};

struct Record {
    std::ostringstream clock, distances, checkpoints;
    Record() {
        clock << "reading,index,initial_degree,degree,A,B,W\n" << std::setprecision(17);
        checkpoints << "reading,ticks,attempts,sites,edges\n";
    }

    void measure(int reading, const Network &g, int attempts, const Bank &bank,
                 const std::vector<int> &probes, Accelerator *gpu) {
        checkpoints << reading << ',' << bank.ticks << ',' << attempts << ','
                    << g.size() << ',' << g.edges() << '\n';
        for (int i=0; i<hands; ++i) {
            const Clock &c = bank.clocks[i];
            clock << reading << ',' << i << ',' << c.initial_degree << ',' << g.degree(c.center)
                  << ',' << c.contacts << ',' << c.splits << ',' << c.weighted << '\n';
        }
        auto snap=g.snapshot(markers, probes);
        auto rows=gpu ? gpu->run(snap, snap.markers) : reference(snap, snap.markers);
        for (int i=0; i<markers; ++i) {
            auto row=rows.data()+i*width(markers);
            if (row[markers]<0 || row[i]!=0) throw std::runtime_error("invalid distances");
            for (int j=0; j<markers; ++j) {
                if (row[j]<0 || row[j]!=rows[j*width(markers)+i])
                    throw std::runtime_error("asymmetric distance");
                distances << row[j] << (j+1==markers ? '\n' : ',');
            }
        }
    }

    void save(const fs::path &dir) {
        if (!fs::create_directory(dir)) throw std::runtime_error("output exists");
        auto write = [&](const char *name, const std::ostringstream &content) {
            std::ofstream out(dir/name);
            out << content.str();
            out.close();
            if (!out) throw std::runtime_error("write failed");
        };
        write("clock.csv", clock);
        write("distances.csv", distances);
        write("checkpoints.csv", checkpoints);
    }
};

void trial(unsigned p, unsigned id, const fs::path &out, Accelerator *gpu, bool verify) {
    Network net(Path,1);
    Random events{50,p,id,0}, sites{50,p,id,4};
    int steps=0;
    std::vector<int> probes;
    while (net.size()<start && steps<(1<<23)) {
        bool split=unsigned(events.draw(100))<p;
        if (net.edges()) net.update(Both,split,sites);
        else if (split) net.split_singleton();
        if (net.size()==markers && probes.empty()) probes=net.live_ids();
        ++steps;
    }
    if (net.size()!=start) throw std::runtime_error("clock start not reached");
    Record output;
    Bank bank(net,p,id);
    int first=steps;
    for (int reading=0; reading<=4; ++reading) {
        while (bank.ticks<reading*timekeepers/2 && net.size()<(1<<21) && steps<(1<<23)) {
            if (!net.edges()) throw std::runtime_error("unavailable clock contact");
            Event e=net.update(Both,unsigned(events.draw(100))<p,sites);
            bool audit=verify && steps-first<4096;
            bank.observe(net,e,p,audit);
            ++steps;
        }
        if (bank.ticks<reading*timekeepers/2) {
            std::cerr << "Capped p=" << p << " id=" << id << " sites=" << net.size() << '\n';
            break;
        }
        output.measure(reading,net,steps,bank,probes,gpu);
    }
    output.save(out/(std::to_string(p)+"-"+std::to_string(id)));
}

int main(int argc, char **argv) {
    if (argc<5 || argc>6 || (argc==6 && std::string(argv[5])!="cpu")) {
        std::cerr << "usage: contact FIRST END_EXCLUSIVE STRIDE OUT [cpu]\n";
        return 2;
    }
    unsigned first=std::stoul(argv[1]), last=std::stoul(argv[2]), stride=std::stoul(argv[3]);
    if (first>=last || !stride || !fs::is_directory(argv[4])) return 2;
    bool check=argc==6;
    Accelerator device;
    std::vector<std::pair<unsigned,unsigned>> jobs;
    for (unsigned id=first; id<last; id+=stride)
        for (unsigned p : {80u,95u}) jobs.emplace_back(p,id);
    #pragma omp parallel for schedule(dynamic)
    for (int i=0; i<int(jobs.size()); ++i) {
        auto [p,id]=jobs[i];
        trial(p,id,argv[4],check ? nullptr : &device,check);
        #pragma omp critical
        std::cout << p << " " << id << std::endl;
    }
}
