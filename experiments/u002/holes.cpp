#include "holes.hpp"
#include <iostream>
#include <sstream>
using namespace loops;

static void dump(int id,int t, const Network &g,const Observer<64> &o) {
    std::cout<<id<<' '<<t<<' '<<o.start;
    for (int k : scores(o,g,id,t+1)) std::cout<<' '<<k;
    std::cout<<" :";
    for (int x : g.live_ids()) std::cout<<' '<<x;
    std::cout<<" :";
    for (int j=0;j<g.edges();++j) {
        auto [u,v]=g.direction(j,false);
        std::cout<<' '<<u<<','<<v;
    }
    std::cout<<'\n';
}

static void traces(unsigned first,unsigned end) {
    Network g(Cycle,4);
    Observer<64> label(g);
    dump(0,0,g,label);
    Random random{74,0};
    auto split=g.split_chosen(1,0,2,random);
    label.update(g,split,-1);
    dump(0,1,g,label);
    bool done=false;
    for (int i=0;i<g.edges() && !done;++i) for (bool flip : {false,true}) {
        auto [a,b]=g.direction(i,flip);
        if (a==2 && b==4) {
            assert(g.inverse_share(a,b)==1);
            auto death=g.propose(false,true,i,flip,random);
            death.y=1;
            label.update(g,death,0);
            done=true;
            break;
        }
    }
    assert(done && label.dimension()==0);
    dump(0,2,g,label);
    // Every original site can leave the four-cycle while the
    // same binary property remains visible on a new square.
    Network ring(Cycle,4);
    Observer<64> r(ring);
    dump(1,0,ring,r);
    for (int i=0;i<4;++i) {
        auto e=ring.split_chosen(i,i==0 ? 3 : i+3,i==3 ? 4 : i+1,random);
        r.update(ring,e,-1);
        dump(1,i+1,ring,r);
    }
    assert(scores(r,ring,1,5)[5]==1);
    for (unsigned id=first;id<end;++id) {
        UniformMoves s(id);
        FaceFilter f(id);
        while (s.net.size()<7) f.step(s,false);
        Observer<64> o(s.net);
        dump(id,0,s.net,o);
        for (int t=1;s.net.size()<10 && t<32;++t) {
            auto e=f.step(s,false);
            if (!e.split) e.y=f.erased_share;
            o.update(s.net,e,f.other);
            dump(id,t,s.net,o);
        }
    }
}

template<size_t W>
static std::string track(unsigned id,int max,UniformMoves &s,FaceFilter &f) {
    Observer<W> o(s.net);
    int original=o.dimension();
    std::ostringstream out;
    for (int age=1;age<=max;age*=4) {
        while (s.net.size()<age*63 && s.attempts<8*max*63) {
            auto e=f.step(s,false);
            if (!e.split) e.y=f.erased_share;
            o.update(s.net,e,f.other);
        }
        s.check();
        out<<id<<','<<age<<','<<s.net.size()<<','<<s.attempts<<','<<s.merges<<','<<s.redraws
           <<','<<o.free<<','<<original;
        for (int k : scores(o,s.net,id,age)) out<<','<<k;
        out<<'\n';
        if (s.net.size()<age*63) break;
    }
    return out.str();
}

static std::string run(unsigned id,int max) {
    UniformMoves s(id);
    FaceFilter f(id);
    while (s.net.size()<63 && s.attempts<8*max*63) f.step(s,false);
    if (s.net.size()<63) throw std::runtime_error("missed placement");
    int bits=s.net.edges()-62;
    return bits<=64 ? track<64>(id,max,s,f) : track<1953>(id,max,s,f);
}

int main(int argc,char **argv) {
    if (argc!=4) return 1;
    int start=std::stoi(argv[1]),end=std::stoi(argv[2]),max=std::stoi(argv[3]);
    if (max==0) {traces(start,end);return 0;}
    std::cout<<"id,age,n,steps,merges,redraws,chords,initial,old,D,all4,all8,new,new4,new8,random\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int i=start;i<end;++i) {
        auto output=run(i,max);
        #pragma omp ordered
        std::cout<<output<<std::flush;
    }
}
