// U-005a.21. Use the full graph, sharing every event between instruments.
#include "../u002/fast_face.hpp"
#include "relay.hpp"
#include <iostream>
#include <sstream>

using namespace universe;

// Two permanent ears, then alternating choices at the right ear.
static std::pair<int,int> prepare(FastFace &s,int depth) {
    Network &g=s.net;
    g.split_chosen(0,2,1,s.share);
    int front[2]={1,3};
    int source=-1,target=-1;
    for (int i=0;i<=2*depth;++i) {
        const int change=i%2;
        int &x=front[change],y=front[1-change];
        if (i==depth) source=y;
        if (i==depth+1) target=y;
        g.split_chosen(2,x,y,s.share);
        x=g.births()-1;
    }
    assert(g.degree(0)==2 && g.degree(2)==2 && g.size()==2*depth+5);
    assert(g.linked(source,target) && g.degree(source)==4 && g.degree(target)==4);
    s.start=g.size();
    s.check();
    return {source,target};
}

static std::string run(unsigned id,int depth) {
    std::ostringstream out;
    FastFace s(id,Cycle,3);
    FaceFilter f(id);
    auto [source,target]=prepare(s,depth);
    const Network &g=s.net;
    Relay selected(g,source);
    std::vector<unsigned char> all(g.births(),0);
    all[source]=1;
    int ticks=0,ear=0,edge=0,broad=0;
    bool exposed=false;
    for (int j : {1,2,4,8,16}) {
        while (!exposed && ticks<j && s.attempts<4000000) {
            const int watch=std::min(g.neighbor(0,0),g.neighbor(0,1));
            auto e=s.step(f,true);
            assert(f.doubled);
            if (e.split && std::min(e.v,e.x)==0 && std::max(e.v,e.x)==watch) ++ticks;
            int y=e.split?e.y:f.erased_share;
            assert(y>=0 && (e.split || f.other>=0));
            const bool bit=all[e.v] || all[e.x] || all[y] || (!e.split && all[f.other]);
            all[e.v]=all[y]=bit;
            if (e.split) {
                all[e.x]=bit;
                all.push_back(bit);
                assert(g.linked(g.births()-1,y));
            } else {
                all[e.x]=0;
                all[f.other]=bit;
                assert(g.linked(e.v,y) && g.linked(f.other,y));
            }
            selected.observe(e);
            assert(g.degree(0)==2 && g.degree(2)==2);
            assert(g.linked(source,target) && g.degree(source)>=4 && g.degree(target)>=4);
            exposed=g.linked(0,source) || g.linked(2,source) ||
                    g.linked(0,target) || g.linked(2,target);
            if (!exposed) {
                if (!broad && all[target]) broad=s.attempts;
                if (!ear && (selected.has(0) || selected.has(2))) ear=s.attempts;
                if (!edge && selected.has(target)) edge=s.attempts;
                assert(!edge || (ear && ear<edge && broad && broad<=edge));
                assert(!selected.has(y) || all[y]);
            }
        }
        if (ticks<j && !exposed) throw std::logic_error("step cap");
        out<<id<<','<<depth<<','<<j<<','<<ticks<<','<<int(exposed)<<','<<g.size()<<','
           <<s.attempts<<','<<s.merges<<','<<s.redraws<<','<<ear<<','<<edge<<','<<broad<<'\n';
    }
    s.check();
    return out.str();
}

int main(int argc,char **argv) {
    if (argc!=3) return 2;
    int begin=std::stoi(argv[1]),end=std::stoi(argv[2]);
    std::vector<std::string> output(end-begin);
    #pragma omp parallel for schedule(dynamic)
    for (int id=begin;id<end;++id) {
        for (int depth : {2,16,240}) output[id-begin]+=run(id,depth);
    }
    std::cout<<"id,depth,deadline,ticks,exposed,n,steps,merges,redraws,ear,edge,broad\n";
    for (const auto &x:output) std::cout<<x;
}
