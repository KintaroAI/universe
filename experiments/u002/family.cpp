// U-002a.06. Existential family detector. No choices of the detector
// affect the graph. A second implementation inspects actual outputs.
#include "face.hpp"
#ifdef FAST_FACE
#include "fast_face.hpp"
#endif
#ifdef CHECK_FAMILY
#define CHECK_TRACKS
#endif
#include "tracks.hpp"
#include <iostream>
#include <set>
#include <sstream>

using namespace patterns;

struct Key {
    Triple v;
    int root, mask;
    bool operator<(const Key &b) const {
        return std::tie(v,root,mask)<std::tie(b.v,b.root,b.mask);
    }
    bool operator==(const Key &b) const { return v==b.v && root==b.root && mask==b.mask; }
    int role(int site) const { return int(std::find(v.begin(),v.end(),site)-v.begin()); }
    Key replace(int i,int site,bool birth) const {
        Key r=*this;
        r.v[i]=site;
        if (birth) r.mask|=1<<i;
        return r;
    }
};
struct History {
    Track one;
    int count=0;
    bool weak=false, full=false;
    explicit History(Triple t) : one(t) {}
};

static std::vector<Triple> select(const Network &g, unsigned id) {
    std::vector<Triple> all;
    for (int u : g.live_ids()) g.visit_neighbors(u,[&](int v) {
        if (u<v) g.visit_neighbors(v,[&](int x) {
            if (v<x && g.linked(u,x)) all.push_back({u,v,x});
        });
    });
    std::sort(all.begin(),all.end());
    Random rng{69,id,0};
    std::vector<Triple> pick;
    for (int i : rng.sample(int(all.size()),32)) pick.push_back(all[i]);
    return pick;
}

struct Families {
    std::set<Key> alive;
    // Append-only. An entry must still be in alive when it is used.
    std::vector<std::vector<Key>> index;
    std::vector<History> stats;
    int64_t branches=0, rescues=0, deaths=0, joins=0;
#ifdef CHECK_FAMILY
    std::set<Key> brute;
    std::vector<Track> single;
#endif

    void add(Key k) {
        if (!alive.insert(k).second) {
            ++joins;
            return;
        }
        auto &h=stats[k.root];
        ++h.count;
        for (int x : k.v) index[x].push_back(k);
        for (int x : h.one.initial) if (k.role(x)<3) return;
        h.weak=true;
        if (k.mask==7) h.full=true;
    }

    Families(const Network &g,unsigned id) : index(g.births()) {
        for (Triple t : select(g,id)) {
            int root=int(stats.size());
            stats.emplace_back(t);
            add({t,root,0});
#ifdef CHECK_FAMILY
            single.emplace_back(t);
#endif
        }
#ifdef CHECK_FAMILY
        brute=alive;
#endif
    }

#ifdef CHECK_FAMILY
    void inspect(const Network &g, Event e, const FaceFilter &f) {
        std::set<Key> out;
        for (const Key &k : brute) {
            if (triangle(g,k.v)) {
                out.insert(k);
            } else if (e.split) {
                // Any substitution for one corner by the new site.
                for (int i=0;i<3;++i) {
                    auto r=k.replace(i,g.births()-1,true);
                    if (triangle(g,r.v)) out.insert(r);
                }
            } else {
                for (int x : {e.v,f.other}) if (x>=0) {
                    auto r=k.replace(k.role(e.x),x,false);
                    if (triangle(g,r.v)) out.insert(r);
                }
            }
        }
        brute=std::move(out);
        assert(brute==alive);
        for (size_t i=0;i<stats.size();++i) {
            auto &a=single[i], &b=stats[i].one;
            a.inspect(g,e,false);
            assert(a.live==b.live && a.turnover==b.turnover);
            if (a.live) assert(a.v==b.v && a.changed==b.changed);
        }
    }
#endif

    void step(const Network &g, Event e, const FaceFilter &f) {
        if (e.split) index.emplace_back();
        if (e.v<0) { assert(alive.empty()); return; }
        int site=e.x;
        if (e.split && index[e.v].size()<index[e.x].size()) site=e.v;
        size_t count=index[site].size();
        if (count) {
            for (size_t i=0;i<count;++i) {
                Key k=index[site][i];
                int a=k.role(e.v), b=k.role(e.x);
                if (e.split && (a==3 || b==3)) continue;
                if (!alive.erase(k)) continue;
                --stats[k.root].count;
                if (e.split) {
                    if (k.v[3-a-b]!=e.y) { ++deaths; continue; }
                    assert(f.doubled);
                    ++branches;
                    add(k.replace(a,g.births()-1,true));
                    add(k.replace(b,g.births()-1,true));
                } else if (a==3) {
                    add(k.replace(b,e.v,false));
                } else if (f.doubled && f.other>=0 && k.role(f.other)==3) {
                    add(k.replace(b,f.other,false));
                    ++rescues;
                } else ++deaths;
            }
            for (int i=0;i<int(stats.size());++i) {
                auto &h=stats[i];
                auto &t=h.one;
                t.step(g,e,false);
                if (t.live) assert(alive.count({t.v,i,t.changed}));
                assert(h.count>=0 && (!t.turnover || h.full));
            }
        }
#ifdef CHECK_FAMILY
        inspect(g,e,f);
#endif
    }
};

#ifdef FAST_FACE
using Model = FastFace;
static Event advance(Model &s,FaceFilter &f,bool feedback) { return s.step(f,feedback); }
static int cap(int target,int start) { return (start==3 ? 1024 : 256)*target; }
#else
using Model = UniformMoves;
static Event advance(Model &s,FaceFilter &f,bool feedback) { return f.step(s,feedback); }
static int cap(int target,int) { return 8*target; }
#endif

static void observe(std::ostringstream &out,unsigned id,int target,const char *arm,
                    Model s,FaceFilter f,bool feedback) {
    Families family(s.net,id);
    int n0=s.net.size(), limit=cap(target,s.start);
    for (int n=4*n0;n<=target;n*=4) {
        while (s.net.size()<n && s.attempts<limit) {
            auto e=advance(s,f,feedback);
            family.step(s.net,e,f);
        }
        s.check();
        int one=0, full=0, live=0, ever=0, weak=0, present=0;
        for (const auto &h : family.stats) {
            one+=h.one.live;
            full+=h.one.turnover;
            live+=h.count>0;
            ever+=h.full;
            weak+=h.weak;
        }
        std::vector<bool> roots(family.stats.size());
        for (const auto &k : family.alive) {
            assert(triangle(s.net,k.v));
            if (k.mask!=7) continue;
            bool gone=true;
            for (int x : family.stats[k.root].one.initial) gone&=k.role(x)==3;
            if (gone) roots[k.root]=true;
        }
        present=std::count(roots.begin(),roots.end(),true);
        auto &g=s.net;
        DistinctCensus c(g);
        out<<id<<','<<arm<<','<<n<<','<<g.size()<<','<<s.attempts<<','<<s.merges<<','
           <<s.redraws<<','<<f.forbidden_births<<','<<f.forbidden_deaths<<','
           <<g.edges()<<','<<c.triangles<<','<<family.stats.size()<<','<<one<<','<<full<<','
           <<live<<','<<ever<<','<<weak<<','<<present<<','<<family.alive.size()<<','
           <<family.branches<<','<<family.rescues<<','<<family.deaths<<','<<family.joins<<'\n';
        if (s.net.size()<n) return;
    }
}

static std::string run(unsigned id,int target,int mode) {
    Model s(id,mode==2 ? Cycle : Path,mode==2 ? 3 : 1);
    FaceFilter f(id);
    while (s.net.size()<1024 && s.attempts<cap(target,s.start)) advance(s,f,mode!=0);
    if (s.net.size()<1024) throw std::runtime_error("detection cap");
    std::ostringstream out;
    if (!mode) {
        observe(out,id,target,"distinct",s,f,false);
        observe(out,id,target,"switch",std::move(s),std::move(f),true);
    } else observe(out,id,target,mode==2 ? "polygon" : "face",std::move(s),std::move(f),true);
    return out.str();
}

int main(int argc,char **argv) {
    if (argc!=5) return 1;
    int start=std::stoi(argv[1]), end=std::stoi(argv[2]);
    int power=std::stoi(argv[3]), mode=std::stoi(argv[4]);
    assert(0<start && end>start && power>=12 && power<=24 && power%2==0 && mode>=0 && mode<=2);
#ifdef FAST_FACE
    if (!mode || power>20) return 1;
#endif
    std::cout<<"id,arm,target,n,steps,merges,redraws,rejectB,rejectC,m,T,selected,one,"
             <<"one_full,live,ever,weak,present,keys,branches,rescues,deaths,joins\n";
    #pragma omp parallel for schedule(dynamic) ordered
    for (int i=start;i<end;++i) {
        std::string output=run(i,1<<power,mode);
        #pragma omp ordered
        std::cout<<output<<std::flush;
    }
}
