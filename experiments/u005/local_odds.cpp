// U-005a.18. Compare an induced neighborhood before and after one edit.
#include "../u001/distinct.hpp"
#include <array>
#include <iostream>
#include <sstream>

using namespace universe;

struct View {
    int x=-1,y=-1,z=-1;
    int dx=0,dy=0;
    View(const Network &g,int center) {
        if (center<0 || g.degree(center)!=3) return;
        int edges=0;
        for (int j=0;j<3;++j) {
            int a=g.neighbor(center,j), b=g.neighbor(center,(j+1)%3);
            if (!g.linked(a,b)) continue;
            ++edges;
            x=a; y=b; z=g.neighbor(center,(j+2)%3);
        }
        if (edges!=1) { x=-1; return; }
        dx=g.degree(x); dy=g.degree(y);
    }

    // The local test uses only which old neighbors remain and which
    // of them link to the new neighbor. Newness here is local.
    int read(const Network &g,int v,bool high) const {
        if (x<0 || g.degree(v)!=3 || !g.linked(v,z)) return -1;
        bool kept_x=g.linked(v,x), kept_y=g.linked(v,y);
        if (kept_x==kept_y || (high && (kept_x ? dy : dx)<4)) return -1;
        int other=kept_x ? x : y;
        int w=-1;
        g.visit_neighbors(v,[&](int u){if (u!=z && u!=other) w=u;});
        assert(w>=0 && w!=x && w!=y);
        bool shared=g.linked(w,other), exclusive=g.linked(w,z);
        return shared==exclusive ? -1 : int(shared);
    }

    // Check with the hidden event. A role is tested only on its transfer.
    int direct(Event e,int v,bool high) const {
        if (x<0 || !e.split || (e.v!=v && e.x!=v)) return -1;
        int lost=e.v==v ? e.x : e.v;
        if (lost!=x && lost!=y) return -1;
        if (high && (lost==x ? dx : dy)<4) return -1;
        if (e.y==z) return 0;
        return e.y==(lost==x ? y : x) ? 1 : -1;
    }
};

struct Reading {
    int bit=-1, t=-1;
    bool merger=false;
    void record(int x,int step,bool death) {
        if (bit>=0 || x<0) return;
        bit=x; t=step; merger=death;
    }
};

std::string simulate(int id) {
    std::ostringstream out;
    for (int unique : {0,1}) {
        UniformMoves s(id);
        DistinctFilter thin(id);
        auto &g=s.net;
        auto step=[&]() { return unique ? thin.step(s) : s.step(); };
        const int n=16384;
        while (g.size()<127 && s.attempts<8*n) step();
        std::vector<int> options;
        for (int v : g.live_ids()) if (View(g,v).x>=0) options.push_back(v);
        int v=options.empty() ? -1 : options[Random{68,unsigned(id),0}.draw(options.size())];
        int start=s.attempts, erased=-1;
        std::array<Reading,3> reading;
        while (g.size()<n && s.attempts<8*n) {
            if (erased>=0 || v<0) { step(); continue; }
            View old(g,v);
            Event e=step();
            if (!e.split && e.x==v) {erased=s.attempts; continue;}
            int blind=old.read(g,v,false);
            int recognized=e.split ? blind : -1;
            int degree=old.read(g,v,true);
            assert(recognized==old.direct(e,v,false));
            assert(degree==old.direct(e,v,true));
            reading[0].record(recognized,s.attempts,!e.split);
            reading[1].record(degree,s.attempts,!e.split);
            reading[2].record(blind,s.attempts,!e.split);
        }
        s.check();
        out<<id<<','<<unique<<','<<g.size()<<','<<s.attempts<<','<<s.merges<<','<<s.redraws
           <<','<<options.size()<<','<<start<<','<<erased;
        for (auto r : reading) out<<','<<r.bit<<','<<r.t<<','<<r.merger;
        out<<'\n';
    }
    return out.str();
}

int main(int argc,char **argv) {
    if (argc!=3) return 2;
    int first=std::stoi(argv[1]), end=std::stoi(argv[2]);
    if (first<0 || end<=first) return 2;
    std::cout<<"id,arm,n,t,merges,redraws,options,start,erased"
             <<",birth,birth_t,birth_false,degree,degree_t,degree_false,blind,blind_t,blind_false\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int i=first;i<end;++i) {
        auto record=simulate(i);
        #pragma omp ordered
        std::cout<<record;
    }
}
