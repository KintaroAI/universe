// Direct graph control for U-005a.02. Do not simulate from the reduced law.
#include "../u001/bfs.hpp"
#include <array>
#include <iostream>
#include <sstream>

using namespace universe;

void run(std::ostream &out, Shape shape, unsigned p, unsigned k, unsigned id) {
    Random events{unsigned(51),unsigned(shape),p,k,id,0};
    Random sites{unsigned(51),unsigned(shape),p,k,id,4};
    Network net(shape,15);
    std::array<std::pair<int,int>,4> watched{};
    for (unsigned j=0; j<k; ++j) {
        int v=9+int(j);
        watched[j]={v,shape==Path ? v-1 : (v-1)/2};
    }
    int time=0;
    bool hit=false;
    while (!hit && time<256) {
        Event e=net.update(Transfer,unsigned(events.draw(100))<p,sites);
        ++time;
        int vanished=0;
        for (unsigned j=0; j<k; ++j) {
            auto &[a,b]=watched[j];
            if (!e.split) {
                if (a==e.x) a=e.v;
                if (b==e.x) b=e.v;
            }
            vanished += !net.linked(a,b);
        }
        if (vanished>1) throw std::runtime_error("multiple contact loss");
        hit=vanished==1;
    }
    Snapshot g=net.snapshot(15);
    Search bfs(g.size());
    bfs.run(g, g.markers[shape==Path ? 0 : 3]);
    int distance=bfs.distance[g.markers[shape==Path ? 4 : 5]];
    out << id << ',' << int(shape) << ',' << p << ',' << k << ',' << hit << ','
        << time << ',' << distance << '\n';
}

int main(int argc, char **argv) {
    if (argc!=2) {
        std::cerr << "usage: first_tick FIRST_ID\n";
        return 2;
    }
    int first=std::stoi(argv[1]);
    std::cout << "id,shape,p,k,hit,time,distance\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int i=first; i<first+16384; ++i) {
        std::ostringstream rows;
        for (Shape shape : {Path,Tree})
            for (unsigned p : {60u,80u,95u,100u})
                for (unsigned k : {1u,4u}) run(rows,shape,p,k,i);
        #pragma omp ordered
        std::cout << rows.str();
    }
    return !std::cout;
}
