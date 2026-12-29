// U-002b.06. One preselected link, matched copies, complete record of
// erasures of the three roles up to each specified deadline.
#include "face.hpp"
#include "tracks.hpp"
#include <set>
#include <sstream>
#include <iostream>

using namespace patterns;

struct Contact {
    int v,x=-1,y=-1;

    void choose(const Network &g) {
        x=y=-1;
        if (g.size()==1) return;
        for (int i=0;i<g.degree(v);++i) {
            int u=g.neighbor(v,i), common=0, third=-1;
            g.visit_neighbors(u,[&](int t) {
                if (g.linked(v,t)) {++common;third=t;}
            });
            if (common>1) continue;
            x=u;
            if (common) y=third;
            else if (g.degree(v)>1) y=g.neighbor(v,i==0?1:0);
            assert(allowed_face(g,v,x,y));
            return;
        }
        throw std::logic_error("no eligible contact");
    }

    bool update(Event e) {
        if (!e.split && e.x==v) v=e.v;
        return e.split && x>=0 && e.y==y &&
            ((e.v==v && e.x==x) || (e.v==x && e.x==v));
    }
};

struct Recovery {
    Track one;
    std::set<Triple> carriers;
    bool possible=false, original=false, restored=false;
    explicit Recovery(Triple t): one(t),carriers{t} {}

    void step(const Network &g, Event e, const FaceFilter &f) {
        if (e.split) return; // Cannot join two old sites.
        bool was=one.healed;
        one.step(g,e,true);
        if (!was && one.healed) original=one.v==one.initial;
        restored|=triangle(g,one.initial);
        if (possible) return;
        std::set<Triple> next;
        for (auto t : carriers) {
            auto where=std::find(t.begin(),t.end(),e.x);
            if (where==t.end()) {
                if (triangle(g,t)) possible=true;
                next.insert(t);
                continue;
            }
            for (int v : {e.v, f.doubled ? f.other : -1}) {
                if (v<0 || std::find(t.begin(),t.end(),v)!=t.end()) continue;
                Triple replacement=t;
                replacement[where-t.begin()]=v;
                if (triangle(g,replacement)) possible=true;
                next.insert(replacement);
            }
        }
        carriers.swap(next);
        assert(!one.healed || possible);
        if (one.live && !possible) assert(carriers.count(one.v));
    }
};

static int64_t charge(const Network &g) {
    return DistinctCensus(g).triangles-g.edges()+g.size()-1;
}

static void trial(std::ostringstream &out,int id,UniformMoves s,FaceFilter f,
                  Triple mark,int center,bool damage,bool protect) {
    auto &g=s.net;
    auto [v,y,x]=mark;
    int first=s.attempts, w=g.births();
    if (damage) g.subdivide(v,x);
    else {
        g.split_chosen(v,x,y,s.share);
        s.index(y);
    }
    ++s.attempts; // Keep the simulator ledger including the intervention.
    s.index(w);
    assert(g.size()==128 && !triangle(g,mark) && charge(g)==-int(damage));
    s.check();
    Recovery r(mark);
    Contact clock{center};
#ifdef CHECK_TRACKS
    Track other(mark);
#endif
    int ticks=0, steps=0, undo=0;
    bool crossed=false;
    auto write=[&](const char *point) {
        s.check();
        auto j=charge(g);
        assert(!protect || j==-int(damage));
        out<<id<<','<<protect<<','<<damage<<','<<point<<','<<g.size()<<','<<ticks
           <<','<<first<<','<<steps<<','<<s.merges<<','<<s.redraws<<','<<j
           <<','<<r.one.healed<<','<<!r.one.live<<','<<r.possible<<','<<r.original
           <<','<<r.restored<<','<<undo<<'\n';
    };
    while (!crossed || (protect && ticks<4)) {
        if (first+steps>=131072) {write("cap");return;}
        if (protect) clock.choose(g);
        auto e=f.step(s,protect);
        r.step(g,e,f);
        ++steps;
        if (steps==1 && !e.split && e.x==w && g.linked(v,x)) undo=1;
#ifdef CHECK_TRACKS
        other.inspect(g,e,true);
        assert(other.healed==r.one.healed && other.live==r.one.live);
        if (other.live) assert(other.v==r.one.v);
        if (protect) {
            assert(charge(g)==-int(damage));
            bool observed=clock.x>=0 && !g.linked(clock.v,clock.x) && g.degree(clock.v)
                         && g.degree(clock.x) && (clock.y<0 ? g.degree(g.births()-1)==2 :
                                                g.linked(g.births()-1,clock.y));
            bool event=e.split && clock.x>=0 && clock.y==e.y &&
                       ((e.v==clock.v && e.x==clock.x) || (e.v==clock.x && e.x==clock.v));
            assert(observed==event);
        }
#endif
        if (protect && clock.update(e)) {
            ++ticks;
            if (ticks==1) write("first");
            if (ticks==4) write("fourth");
        }
        if (!crossed && g.size()==512) {
            write("size");crossed=true;
        }
    }
}

static std::string run(unsigned id) {
    UniformMoves s(id);
    FaceFilter f(id);
    while (s.net.size()<127 && s.attempts<131072) f.step(s,true);
    if (s.net.size()!=127) throw std::logic_error("initial cap");
    auto &g=s.net;
    assert(charge(g)==0);
    std::vector<Triple> options;
    for (int i=0;i<g.edges();++i) {
        auto [v,x]=g.direction(i,false);
        int common=0,y=-1;
        g.visit_neighbors(v,[&](int u) {
            if (g.linked(u,x)) {y=u;++common;}
        });
        if (common==1) options.push_back({std::min(v,x),y,std::max(v,x)});
    }
    std::ostringstream out;
    if (options.empty()) {
        out<<id<<",0,0,none,127,0,"<<s.attempts<<",0,"<<s.merges<<','<<s.redraws
           <<",0,0,0,0,0,0,0\n";
        return out.str();
    }
    std::sort(options.begin(),options.end());
    Random rng{73,id,0};
    Triple mark=options[rng.draw(int(options.size()))];
    auto live=g.live_ids();
    int center;
    do {center=live[rng.draw(int(live.size()))];}
    while (std::find(mark.begin(),mark.end(),center)!=mark.end());
    for (bool protect : {true,false}) for (bool damage : {false,true})
        trial(out,id,s,f,mark,center,damage,protect);
    return out.str();
}

int main(int argc,char **argv) {
    if (argc!=3) return 1;
    int start=std::stoi(argv[1]),end=std::stoi(argv[2]);
    std::cout<<"id,protect,damage,deadline,n,ticks,pre,steps,merges,redraws,J,"
             <<"healed,coalesced,possible,original,restored,undo\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int i=start;i<end;++i) {
        auto rows=run(i);
        #pragma omp ordered
        std::cout<<rows<<std::flush;
    }
}
