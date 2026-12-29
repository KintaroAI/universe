// U-005a.22. Local route comparisons on the distinct graph history.
#include "../u002/holes.hpp"
#include <iostream>
#include <set>
#include <sstream>

using namespace loops;
using Word=uint64_t;
using Labels=Observer<64>;
using Equations=Basis<64>;

// Store a basis of nonzero differences with distinct leading positions.
struct Rows {
    std::vector<Word> a;
    void add(Word x) {
        if (!x) return;
        for (Word b : a) if (x & (b & -b)) x^=b;
        if (x) a.push_back(x);
    }
    void include(const Rows &r) {
        for (Word x : r.a) add(x);
    }
    int extra(Equations e) const {
        int before=e.rank;
        for (Word x : a) e.insert(x);
        return e.rank-before;
    }
    bool contains(const Rows &r) const {
        auto tmp=*this;
        tmp.include(r);
        return tmp.a.size()==a.size();
    }
};

struct Paths {
    bool mark=false;
    Word first=0;
    Rows differences;
    void feed(const Paths &p,Word offset) {
        if (!p.mark) return;
        if (mark) differences.add(first^p.first^offset);
        else {mark=true;first=p.first^offset;}
        differences.include(p.differences);
    }
};

struct Reading {
    std::vector<Paths> at;
    Rows archive;
    const bool all;
    explicit Reading(int n,int origin,bool broadcast) : at(n),all(broadcast) {at[origin].mark=true;}

    void step(const Labels &o,Event e,int other) {
        const auto [split,v,x,y]=e;
        auto link=[&](int a,int b){return o.read(a,b).to_ullong();};
        if (v<0) { // singleton sends over its newly created link
            assert(split);
            at.push_back(at[x]);
            return;
        }
        Word vx=link(v,x);
        Paths mix=at[v];
        mix.feed(at[x],vx);
        if (all && y>=0) mix.feed(at[y],link(v,y));
        if (all && !split && other>=0) mix.feed(at[other],vx^link(x,other));
        archive.include(mix.differences);
        auto place=[&](int u,Word offset) {
            at[u]=mix;
            at[u].first^=offset;
        };
        place(v,0);
        if (split) {place(x,vx);at.push_back(mix);}
        else at[x]={};
        if (all && y>=0) place(y,link(v,y));
        if (all && !split && other>=0) place(other,vx^link(x,other));
    }
};

// Excluded checks only. Expand every actual path value, including
// redundant routes. Use the erased site as the center on a death.
struct Explicit {
    std::vector<std::set<Word>> at;
    std::set<Word> seen;
    explicit Explicit(int n,int origin) : at(n) {at[origin].insert(0);}
    int check(const Reading &r,const Labels &o) const {
        int hits=0;
        assert(at.size()==r.at.size());
        for (size_t i=0;i<at.size();++i) {
            const auto &p=r.at[i];
            assert(p.mark==!at[i].empty());
            if (!p.mark) continue;
            // The two star centers differ on triangle rows. Compare
            // actual routes modulo the equations, including the offset.
            Equations direct=o.equations;
            bool found=false;
            for (Word x : at[i]) {
                Equations test=o.equations;
                test.insert(x^p.first);
                if (test.rank==o.equations.rank) found=true;
                direct.insert(x^p.first);
            }
            assert(found);
            int rank=p.differences.extra(o.equations);
            assert(direct.rank==o.equations.rank+rank);
            assert(!p.differences.extra(direct));
            hits+=rank>0;
        }
        Equations actual=o.equations;
        for (auto x : seen) actual.insert(x);
        assert(!r.archive.extra(actual));
        assert(actual.rank==o.equations.rank+r.archive.extra(o.equations));
        return hits;
    }
    void step(const Labels &o,Event e,int other,bool all) {
        const auto [split,v,x,y]=e;
        if (v<0) {at.push_back(at[x]);return;}
        int center=split?v:x;
        std::vector<int> inputs={v,x};
        if (all && y>=0) inputs.push_back(y);
        if (all && !split && other>=0) inputs.push_back(other);
        auto cost=[&](int a){return a==center?Word(0):Word(o.read(center,a).to_ullong());};
        std::set<Word> values;
        for (int a : inputs) for (Word z : at[a]) values.insert(z^cost(a));
        for (Word a : values) for (Word b : values) seen.insert(a^b);
        for (int a : inputs) {
            at[a].clear();
            if (split || a!=x) for (Word z : values) at[a].insert(z^cost(a));
        }
        if (split) at.push_back(values);
    }
};

struct Study {
    Labels o;
    int home;
    Reading sel,broad;
    int positive=0,losses=0,checks=0;
    Explicit s,b;
    Study(const Network &g,int origin,bool test) :
        o(g),home(origin),sel(g.births(),origin,false),broad(g.births(),origin,true),
        s(test?g.births():1,test?origin:0),b(test?g.births():1,test?origin:0) {}

    void change(const Network &g,Event e,int other,bool test) {
        // For the singleton the events omit the parent. The previous
        // site is the only neighbor of the child.
        if (e.v<0) e.x=g.neighbor(g.births()-1,0);
        if (test) {
            s.step(o,e,other,false);
            b.step(o,e,other,true);
        }
        sel.step(o,e,other);
        broad.step(o,e,other);
        if (!e.split && home==e.x) home=e.v;
        int d=o.dimension();
        o.update(g,e,other);
        assert(sel.at.at(home).mark && broad.at.at(home).mark);
        assert(o.dimension()<=d);
        if (test) {
            positive+=s.check(sel,o)+b.check(broad,o);
            losses+=o.dimension()<d;
            ++checks;
        }
    }

    std::array<int,4> scores() const {
        const Rows &a=sel.at[home].differences,&b=broad.at[home].differences;
        assert(sel.archive.contains(a) && broad.archive.contains(b));
        // Broadcast and selected messages use the same pre-change
        // segments via the surviving parent in the fast implementation.
        assert(b.contains(a) && broad.archive.contains(sel.archive));
        return {a.extra(o.equations),b.extra(o.equations),
                sel.archive.extra(o.equations),broad.archive.extra(o.equations)};
    }
};

static void controls(int begin,int end) {
    int changes=0,hits=0,losses=0;
    auto add=[&](const Study &a) {changes+=a.checks;hits+=a.positive;losses+=a.losses;};
    Random rng{76,0};
    Network g(Cycle,4);
    Study a(g,0,true);
    for (int i=0;i<4;++i) {
        auto e=g.split_chosen(i,(i+1)%4,i?i+3:3,rng);
        a.change(g,e,-1,true);
    }
    assert((a.scores()==std::array<int,4>{1,1,1,1}));
    add(a);
    Network h(Cycle,4);
    Study d(h,0,true);
    d.change(h,h.split_chosen(1,0,2,rng),-1,true);
    for (int i=0;i<h.edges() && h.size()>4;++i) for (bool flip : {false,true}) {
        if (h.direction(i,flip)!=std::make_pair(2,4)) continue;
        Event e=h.propose(false,true,i,flip,rng);
        e.y=1;
        d.change(h,e,0,true);
        break;
    }
    assert(d.o.dimension()==0 && d.losses==1);
    add(d);
    for (int id=begin;id<end;++id) {
        UniformMoves u(id);
        FaceFilter f(id);
        while (u.net.size()<8) f.step(u,false);
        Study z(u.net,u.net.live_ids().front(),true);
        for (int i=0;i<64;++i) {
            Event e=f.step(u,false);
            if (!e.split) e.y=f.erased_share;
            z.change(u.net,e,f.other,true);
            z.scores();
        }
        add(z);
    }
    std::cout<<"changes positive losses "<<changes<<' '<<hits<<' '<<losses<<"\n";
}

static std::string run(unsigned id) {
    UniformMoves u(id);
    FaceFilter f(id);
    Random start{76,id};
    std::ostringstream out;
    const int cap=8*16128;
    while (u.net.size()<63 && u.attempts<cap) f.step(u,false);
    if (u.net.size()!=63) throw std::runtime_error("missed placement");
    int origin=u.net.live_ids()[start.draw(63)];
    Study a(u.net,origin,false);
    int initial=a.o.dimension();
    for (int age=1;age<=256;age*=4) {
        while (u.net.size()<63*age && u.attempts<cap) {
            Event e=f.step(u,false);
            if (!e.split) e.y=f.erased_share;
            a.change(u.net,e,f.other,false);
        }
        u.check();
        if (u.net.size()!=63*age) throw std::runtime_error("missed crossing");
        out<<id<<','<<age<<','<<u.net.size()<<','<<u.attempts<<','<<u.merges<<','<<u.redraws
           <<','<<initial<<','<<a.o.dimension()<<','<<int(origin==a.home);
        for (auto n : a.scores()) out<<','<<n;
        out<<'\n';
    }
    return out.str();
}

int main(int argc,char **argv) {
    if (argc<3 || argc>4) return 2;
    int begin=std::stoi(argv[1]),end=std::stoi(argv[2]);
    if (argc==4) {controls(begin,end);return 0;}
    std::vector<std::string> output(end-begin);
    #pragma omp parallel for schedule(dynamic)
    for (int id=begin;id<end;++id) output[id-begin]=run(id);
    std::cout<<"id,age,n,steps,merges,redraws,initial,rank,original,edge,broad,anyedge,anybroad\n";
    for (const auto &row:output) std::cout<<row;
}
