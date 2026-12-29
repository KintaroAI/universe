// U-005a.23. One link sign, two arrival flags per probe at each vertex.
#include <map>
#include "../u002/face.hpp"
#include <iostream>
#include <sstream>
#include <unordered_set>

using namespace universe;

struct Probe {
    std::vector<unsigned char> edge,broad;
    void reset(int n,int source) {
        edge.assign(n,0);
        edge[source]=1;
        broad=edge;
    }
};

// Flipping a parity interchanges the two singleton sets.
static int shift(int flags,bool bit) {
    return bit?((flags&1)*2+(flags>>1)):flags;
}

struct Bit {
    std::unordered_set<uint64_t> ones;
    int home;
    Probe early,late;
    bool live=true;
    static uint64_t key(int v,int x) {
        return (uint64_t(std::min(v,x))<<32)|unsigned(std::max(v,x));
    }
    bool sign(int v,int x) const {return ones.count(key(v,x));}
    void put(int v,int x,bool bit) {
        if (bit) ones.insert(key(v,x)); else ones.erase(key(v,x));
    }
    Bit(const Network &g,int w,int x,bool positive,Random *rng=nullptr):home(w) {
        early.reset(g.births(),home);
        std::vector<int> flip(g.births());
        if (rng) for (int &a : flip) a=rng->draw(2);
        for (int i=0;i<g.edges();++i) {
            auto [v,u]=g.direction(i,false);
            put(v,u,flip[v]^flip[u]^(positive && key(v,u)==key(w,x)));
        }
    }
    void receive(Probe &p,Event e,int other) {
        if (p.edge.empty()) return;
        auto [split,v,x,y]=e;
        bool cost=sign(v,x);
        for (bool all : {false,true}) {
            auto &a=all?p.broad:p.edge;
            int mix=a[v]|shift(a[x],cost);
            if (all && y>=0) mix|=shift(a[y],sign(v,y));
            if (all && !split && other>=0) mix|=shift(a[other],cost^sign(x,other));
            a[v]=mix;
            if (split) {a[x]=shift(mix,cost);a.push_back(mix);}
            else a[x]=0;
            if (all && y>=0) a[y]=shift(mix,sign(v,y));
            if (all && !split && other>=0) a[other]=shift(mix,cost^sign(x,other));
        }
    }
    void step(const Network &g,Event e,int other) {
        auto [split,v,x,y]=e;
        if (!split && home==x) home=v;
        if (!live) return;
        // A consistent positive class cannot reach a singleton.
        if (v<0) {
            for (Probe *p : {&early,&late}) if (!p->edge.empty()) {
                int u=g.neighbor(g.births()-1,0);
                p->edge.push_back(p->edge[u]);p->broad.push_back(p->broad[u]);
            }
            return;
        }
        receive(early,e,other);
        receive(late,e,other);
        bool vx=sign(v,x);
        put(v,x,false);
        if (split) {
            int w=g.births()-1;
            put(w,x,vx);
            if (y>=0) put(w,y,sign(v,y));
        } else {
            if (other>=0) {
                put(v,other,vx^sign(x,other));
                put(x,other,false);
                g.visit_neighbors(v,[&](int u) {
                    if (g.linked(other,u) && (sign(u,v)^sign(u,other)^sign(v,other))) live=false;
                });
            }
            if (y>=0) put(x,y,false);
        }
    }
    int read(const Probe &p) const {
        if (!live || p.edge.empty()) return 0;
        assert(p.edge.at(home) && (p.edge[home]&p.broad[home])==p.edge[home]);
        return (p.edge[home]==3)+2*(p.broad[home]==3);
    }
    void same(const Bit &flipped,const Bit &zero) const {
        assert(live==flipped.live && zero.live && home==flipped.home && home==zero.home);
        assert(!zero.read(zero.early) && !zero.read(zero.late));
        assert(read(early)==flipped.read(flipped.early) && read(late)==flipped.read(flipped.late));
    }
};

static void controls() {
    Random rng{77,0};
    Network g(Cycle,4);
    Bit a(g,0,1,true),z(g,0,1,false),f(g,0,1,true,&rng);
    for (int i=0;i<4;++i) {
        auto e=g.split_chosen(i,(i+1)%4,i?i+3:3,rng);
        for (Bit *b : {&a,&z,&f}) b->step(g,e,-1);
        a.same(f,z);
    }
    assert(a.read(a.early)==3);
    Network h(Cycle,4);
    Bit b(h,0,1,true);
    b.step(h,h.split_chosen(1,0,2,rng),-1);
    for (int i=0;i<h.edges() && h.size()>4;++i) for (bool flip : {true,false}) {
        if (h.direction(i,flip)!=std::make_pair(2,4)) continue;
        auto e=h.propose(false,true,i,flip,rng);
        e.y=1;
        b.step(h,e,0);
        break;
    }
    assert(!b.live);
}

// U-005a.24. Candidate links and their distinct four-link witnesses.
// A map entry records whether any such square has odd old sum.
static std::map<int,bool> local(const Network &g,const Bit &a,bool test) {
    int h=a.home;
    std::map<int,bool> found;
    g.visit_neighbors(h,[&](int x) {
        bool covered=false;
        g.visit_neighbors(x,[&](int z){if (g.linked(h,z)) covered=true;});
        if (covered) return;
        g.visit_neighbors(x,[&](int z) {
            if (z==h) return;
            g.visit_neighbors(z,[&](int y) {
                if (y!=x && g.linked(y,h))
                    found[x]|=a.sign(h,x)^a.sign(x,z)^a.sign(z,y)^a.sign(y,h);
            });
        });
    });
    if (test) {
        std::map<int,bool> direct;
        const auto sites=g.live_ids();
        for (int x : sites) if (g.linked(x,h)) {
            bool triangle=false;
            for (int y : sites) if (g.linked(y,h) && g.linked(y,x)) triangle=true;
            if (triangle) continue;
            for (int y : sites) if (y!=x && g.linked(y,h))
                for (int z : sites) if (z!=h && g.linked(x,z) && g.linked(y,z))
                    direct[x]|=a.sign(h,y)^a.sign(y,z)^a.sign(z,x)^a.sign(x,h);
        }
        assert(direct==found);
    }
    return found;
}

static std::string simulate(unsigned id,bool test,bool pair) {
    UniformMoves s(id);
    FaceFilter f(id);
    Random rng{77,id};
    auto &g=s.net;
    std::ostringstream out;
    while (g.size()<63 && s.attempts<512) f.step(s,false);
    int x=-1;
    while (s.attempts<512 && x<0) {
        auto e=f.step(s,false);
        if (!e.split || e.y<0 || g.linked(e.x,e.y)) continue;
        g.visit_neighbors(e.v,[&](int u) {
            if (u!=g.births()-1 && g.linked(u,e.x)) x=e.x;
        });
    }
    if (x<0) throw std::runtime_error("detection failed");
    int birth=g.births()-1,n=g.size(),t=s.attempts;
    Bit a(g,birth,x,true);
    std::vector<Bit> ref;
    if (test) {
        ref.emplace_back(g,birth,x,true,&rng);
        ref.emplace_back(g,birth,x,false);
    }
    std::vector<Bit> fresh;
    int degree=0,options=0,any=-1,match=-1;
    for (int age : {4,16,64,256}) {
        while (g.size()<age*n && s.attempts-t<8*256*n) {
            Event e=f.step(s,false);
            if (!e.split) e.y=f.erased_share;
            a.step(g,e,f.other);
            for (auto &b : fresh) {
                b.step(g,e,f.other);
                assert(a.home==b.home);
            }
            if (test) {
                for (auto &b : ref) b.step(g,e,f.other);
                a.same(ref[0],ref[1]);
            }
        }
        if (g.size()!=age*n) throw std::runtime_error("crossing failed");
        s.check();
        if (age==64) {
            if (pair) {
                auto links=local(g,a,test);
                degree=g.degree(a.home);
                options=int(links.size());
                if (options) {
                    Random draw{78,id};
                    auto it=std::next(links.begin(),draw.draw(options));
                    fresh.emplace_back(g,a.home,it->first,true);
                    if (a.live) {
                        any=std::any_of(links.begin(),links.end(),[](auto p){return p.second;});
                        match=it->second;
                    }
                }
            }
            a.late.reset(g.births(),a.home);
            for (auto &b : ref) b.late.reset(g.births(),b.home);
        }
        out<<id<<','<<age<<','<<n<<','<<t<<','<<s.attempts<<','<<s.merges<<','<<s.redraws
           <<','<<int(a.home==birth)<<','<<int(a.live)<<','<<a.read(a.early)<<','<<a.read(a.late);
        if (pair) {
            bool kept=options && fresh[0].live;
            out<<','<<degree<<','<<options<<','<<any<<','<<match<<','<<int(kept)<<','
               <<(kept?fresh[0].read(fresh[0].early):0);
        }
        out<<'\n';
    }
    return out.str();
}

int main(int argc,char **argv) {
    if (argc!=3 && argc!=4) return 2;
    controls();
    int begin=std::stoi(argv[1]),end=std::stoi(argv[2]);
    std::vector<std::string> lines(end-begin);
    std::string mode=argc==4?argv[3]:"";
    bool pair=mode=="pair" || mode=="validate",test=mode=="test" || mode=="validate";
    #pragma omp parallel for schedule(dynamic)
    for (int id=begin;id<end;++id) lines[id-begin]=simulate(id,test,pair);
    std::cout<<"id,age,size,start,steps,merges,redraws,same,kept,early,late";
    if (pair) std::cout<<",degree,options,any,match,fresh,new";
    std::cout<<'\n';
    for (auto &row : lines) std::cout<<row;
}
