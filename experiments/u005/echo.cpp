// A request and up to four replies. Each uses a different bit in one byte.
#include "relay.hpp"
#include <array>
#include <iostream>
#include <optional>
#include <sstream>

using namespace universe;
constexpr int radii[]={1,2,4,6};

struct Target {
    int vertex=-1, receipt=0, end=0, ticks=-1;
    bool coalesced=false, via_merge=false;
};

void emit(std::ostream &out, unsigned id, unsigned p, int steps, int cap,
          const std::array<Target,4> &targets) {
    for (int j=0; j<4; ++j) {
        const auto &t=targets[j];
        out<<id<<','<<p<<','<<radii[j]<<','<<(t.vertex>=0)<<','<<steps<<','<<cap<<','
           <<t.receipt<<','<<t.end<<','<<t.ticks<<','<<t.coalesced<<','<<t.via_merge<<'\n';
    }
}

void frozen(std::ostream &out, unsigned id) {
    Random sites{56,0,id,4};
    std::array<Target,4> targets;
    unsigned char bits[15]={1};
    for (int j=0; j<4; ++j) targets[j].vertex=radii[j];
    int open=4, steps=0, ticks=0;
    while (open && steps<4096) {
        int a=sites.draw(14);
        ++steps;
        ticks+=a==0;
        bits[a]=bits[a+1]=bits[a] | bits[a+1];
        for (int j=0; j<4; ++j) {
            auto &t=targets[j];
            int reply=2<<j;
            if (t.end) continue;
            if (!t.receipt && (bits[t.vertex]&1)) {
                t.receipt=steps;
                bits[t.vertex]|=reply;
            } else if (bits[0]&reply) {
                t.end=steps;
                t.ticks=ticks;
                --open;
            }
        }
    }
    emit(out,id,0,steps,open>0,targets);
}

void evolving(std::ostream &out, unsigned p, unsigned id, bool audit, int horizon) {
    Random events{56,p,id,0}, sites{56,p,id,4}, place{56,p,id,8}, clock{56,p,id,9};
    Network net(Path,1);
    while (net.size()<127) {
        bool split=unsigned(events.draw(100))<p;
        if (net.edges()) net.update(Both,split,sites);
        else if (split) net.split_singleton();
    }
    auto live=net.live_ids();
    int root=place.draw(127), sender=live[root];
    auto graph=net.snapshot(127,live);
    Search bfs(127);
    bfs.run(graph,root);
    std::array<Target,4> targets;
    int open=0;
    for (int j=0; j<4; ++j) {
        std::vector<int> choices;
        for (int k=0; k<127; ++k)
            if (bfs.distance[k]==radii[j]) choices.push_back(live[k]);
        if (!choices.empty()) {
            targets[j].vertex=choices[place.draw(int(choices.size()))];
            ++open;
        }
    }
    std::vector<unsigned char> bits(net.births(),0);
    bits[sender]=1;
    std::optional<Relay> check[5];
    if (audit) check[0].emplace(net,sender);
    int contact=net.neighbor(sender,clock.draw(net.degree(sender)));
    int ticks=0, steps=0;
    double h=0;
    int limit=horizon==3 ? 1<<19 : 1<<23;
    while (open && h<horizon && steps<limit) {
        if (!net.edges()) throw std::logic_error("missing contact");
        h+=1./net.edges();
        Event e=net.update(Both,unsigned(events.draw(100))<p,sites);
        ++steps;
        auto follow=[&](int &v) {
            if (!e.split && v==e.x) v=e.v;
        };
        bool hit=(sender==e.v && contact==e.x) || (sender==e.x && contact==e.v);
        follow(sender);
        follow(contact);
        if (audit) assert(hit==!net.linked(sender,contact));
        if (hit) {
            ++ticks;
            if (net.degree(sender)) contact=net.neighbor(sender,clock.draw(net.degree(sender)));
        }
        unsigned char message=bits[e.v] | bits[e.x];
        bits[e.v]=message;
        if (e.split) {
            bits[e.x]=message;
            bits.push_back(message);
        } else bits[e.x]=0;
        if (audit)
            for (auto &r : check) if (r) r->observe(e);
        for (int j=0; j<4; ++j) {
            auto &t=targets[j];
            if (t.vertex<0 || t.end) continue;
            follow(t.vertex);
            int reply=2<<j;
            if (audit) {
                assert(bool(bits[t.vertex]&1)==check[0]->has(t.vertex));
                assert(bool(bits[sender]&reply)==(check[j+1] && check[j+1]->has(sender)));
            }
            if (!t.receipt && (bits[t.vertex]&1)) {
                t.receipt=steps;
                bits[t.vertex]|=reply;
                if (audit) check[j+1].emplace(net,t.vertex);
            }
            if (t.vertex==sender || (bits[sender]&reply)) {
                t.end=steps;
                t.ticks=ticks;
                t.coalesced=t.vertex==sender;
                t.via_merge=!e.split;
                assert(t.receipt && (t.coalesced || t.end>t.receipt));
                --open;
            }
        }
    }
    emit(out,id,p,steps,open && h<horizon,targets);
}

int main(int argc, char **argv) {
    if (argc!=2 && argc!=4) {
        std::cerr<<"usage: echo_test FIRST_ID [COUNT HORIZON]\n";
        return 2;
    }
    int first=std::stoi(argv[1]);
    int count=argc==2 ? 8192 : std::stoi(argv[2]);
    int horizon=argc==2 ? 3 : std::stoi(argv[3]);
    if (count<=0 || (horizon!=3 && horizon!=5)) return 2;
    std::cout<<"id,p,d,eligible,steps,cap,receipt,end,ticks,coalesced,via_merge\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int i=first; i<first+count; ++i) {
        std::ostringstream rows;
        frozen(rows,i);
        for (unsigned p : {80u,95u}) evolving(rows,p,i,i<first+32,horizon);
        #pragma omp ordered
        std::cout<<rows.str();
    }
    return !std::cout;
}
