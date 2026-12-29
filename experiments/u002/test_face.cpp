// Compare the local filter to changes in the global integer J, and
// check that a disabled restriction leaves the distinct streams intact.
#include "face.hpp"
#include <iostream>
using namespace universe;

static int64_t cost(const Network &g) {
    DistinctCensus c(g);
    return c.triangles-g.edges()+g.size()-1;
}

static int64_t born=0, died=0, blockB=0, blockC=0;
static void check(const Network &g) {
    int64_t j=cost(g);
    for (int i=0;i<g.edges();++i) for (bool flip : {false,true}) {
        auto [v,x]=g.direction(i,flip);
        int y=g.inverse_share(v,x);
        if (y!=-2) {
            int u=restored_end(g,v,x,y);
            bool ok=u<0 || allowed_face(g,v,u,y,x);
            Network h=g;
            Random rng{70,1};
            Event e=h.propose(false,true,i,flip,rng);
            assert(e.x==x && (j==cost(h))==ok);
            ++died;
            blockC+=!ok;
        }
        int slot=0;
        while (g.neighbor(v,slot)!=x) ++slot;
        // One actual sharing draw per direction, including blanks.
        Network h=g;
        Random rng{70,unsigned(i),unsigned(flip),unsigned(born)};
        Event e=h.split_at(v,slot,rng);
        bool ok=allowed_face(g,v,x,e.y);
        assert(e.x==x && (j==cost(h))==ok);
        ++born;
        blockB+=!ok;
    }
}

int main() {
    for (int id=3070;id<3078;++id) {
        UniformMoves s(id), ref(id);
        FaceFilter f(id);
        DistinctFilter d(id);
        for (int step=0;step<48;++step) {
            if (step%4==0) check(s.net);
            auto e=f.step(s,false), a=d.step(ref);
            assert(e.v==a.v && e.x==a.x && e.y==a.y && e.split==a.split);
        }
        int64_t j=cost(s.net);
        for (int step=0;step<48;++step) {
            if (step%12==0) check(s.net);
            f.step(s,true);
            assert(cost(s.net)==j);
        }
    }
    std::cout<<"directions, rejected births, deaths, rejected deaths "
             <<born<<" "<<blockB<<" "<<died<<" "<<blockC<<"\n";
    assert(blockB && blockC && blockB<born && blockC<died);
}
