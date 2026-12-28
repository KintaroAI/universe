// Paired relay tests. Every target shares the history of one growing graph.
#include "relay.hpp"
#include <array>
#include <iostream>
#include <sstream>

using namespace universe;
constexpr int sender=7;
using Targets=std::array<int,3>;

Targets find_targets(Shape shape) {
    auto g=Network(shape,15).snapshot(15);
    Search bfs(15);
    bfs.run(g,sender);
    Targets sites;
    for (int j=0; j<3; ++j) {
        auto it=std::find(bfs.distance.begin(),bfs.distance.end(),2*j+2);
        assert(it!=bfs.distance.end());
        sites[j]=int(it-bfs.distance.begin());
    }
    return sites;
}

void run(std::ostream &out, Shape shape, Targets target, Rule rule, unsigned p, unsigned id) {
    Random events{55,unsigned(shape),p,id,0};
    Random sites{55,unsigned(shape),p,id,4};
    Network net(shape,15);
    Relay bit(net,sender);
    int steps=0;
    double h=0;
    Targets delivered{}, merger{};
    for (int reading=1; reading<=3; ++reading) {
        while (h<reading && steps<(1<<18)) {
            if (!net.edges()) {
                // All marks must have met, so every remaining outcome is known.
                for (int j=0; j<3; ++j) assert(delivered[j]);
                break;
            }
            h+=1./net.edges();
            auto e=net.update(rule,unsigned(events.draw(100))<p,sites);
            bit.observe(e);
            ++steps;
            for (int j=0; j<3; ++j) {
                int &v=target[j];
                if (!e.split && v==e.x) v=e.v;
                if (bit.has(v) && !delivered[j]) {
                    delivered[j]=reading;
                    merger[j]=!e.split;
                }
            }
        }
    }
    out<<id<<','<<int(shape)<<','<<p<<','<<(rule==Both)<<','<<steps<<','
       <<net.size()<<','<<net.edges()<<','<<(h<3);
    for (int j=0; j<3; ++j) out<<','<<delivered[j]<<','<<merger[j];
    out<<'\n';
}

int main(int argc, char **argv) {
    if (argc!=2) {
        std::cerr<<"usage: relay FIRST_ID\n";
        return 2;
    }
    int first=std::stoi(argv[1]);
    Targets targets[]={find_targets(Path),find_targets(Tree)};
    std::cout<<"id,shape,p,sharing,steps,sites,edges,incomplete,D2,M2,D4,M4,D6,M6\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int i=first; i<first+8192; ++i) {
        std::ostringstream rows;
        for (Shape shape : {Path,Tree})
            for (unsigned p : {80u,95u,100u})
                for (Rule rule : {Transfer,Both})
                    run(rows,shape,targets[shape],rule,p,i);
        #pragma omp ordered
        std::cout<<rows.str();
    }
    return !std::cout;
}
