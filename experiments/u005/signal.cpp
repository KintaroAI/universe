// Full graph trials, with no use of the one-dimensional reduction.
#include "relay.hpp"
#include <iostream>
#include <sstream>

using namespace universe;
constexpr int sender=7;

void run(std::ostream &out, Shape shape, unsigned d, int target, unsigned p, unsigned id) {
    Random sites{54,unsigned(shape),d,p,id,4};
    Network net(shape,15);
    Relay bit(net,sender);
    int time=0, dist=int(d);
    bool via_merge=false;
    if (p==0) {
        // Frozen fixture. Each edge is specified by its non-root site.
        bool marked[15]={};
        marked[sender]=true;
        while (time<64 && !marked[target]) {
            int a=1+sites.draw(14), b=shape==Path ? a-1 : (a-1)/2;
            marked[a]=marked[b]=marked[a] || marked[b];
            ++time;
        }
        dist=marked[target] ? 0 : -1;
    } else {
        Random events{54,unsigned(shape),d,p,id,0};
        while (time<1024 && dist>0 && dist<12) {
            auto e=net.update(Transfer,unsigned(events.draw(100))<p,sites);
            bit.observe(e);
            if (!e.split && target==e.x) target=e.v;
            dist=bit.distance(net,target);
            via_merge=!dist && !e.split;
            ++time;
        }
    }
    out<<id<<','<<int(shape)<<','<<p<<','<<d<<','<<time<<','<<dist<<','<<via_merge<<'\n';
}

int main(int argc, char **argv) {
    if (argc!=2) {
        std::cerr<<"usage: signal FIRST_ID\n";
        return 2;
    }
    int first=std::stoi(argv[1]);
    int targets[2][7]={};
    for (Shape shape : {Path,Tree}) {
        auto g=Network(shape,15).snapshot(15);
        Search bfs(15);
        bfs.run(g,sender);
        for (int d : {1,2,3,4,6}) {
            auto it=std::find(bfs.distance.begin(),bfs.distance.end(),d);
            assert(it!=bfs.distance.end());
            targets[shape][d]=int(it-bfs.distance.begin());
        }
    }
    std::cout<<"id,shape,p,d,time,final,via_merge\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int i=first; i<first+16384; ++i) {
        std::ostringstream rows;
        for (Shape shape : {Path,Tree})
            for (unsigned d : {1u,2u,3u,4u,6u})
                for (unsigned p : {0u,50u,80u,95u,100u})
                    run(rows,shape,d,targets[shape][d],p,i);
        #pragma omp ordered
        std::cout<<rows.str();
    }
    return !std::cout;
}
