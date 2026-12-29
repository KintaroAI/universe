// U-002a.16. Paired perturbations, first exact return to four, later retention.
#include "../u005/return_length.hpp"
#include <array>
#include <set>

namespace {
using Triple=std::array<int,3>;

bool closes(const Network &g,const Bit &s,int u,int v,int omit=-1) {
    if (u<=omit || v<=omit) return false;
    for (int i=0;i<g.degree(u);++i) {
        int a=g.neighbor(u,i);
        if (a<=omit || a==v) continue;
        for (int j=0;j<g.degree(v);++j) {
            int b=g.neighbor(v,j);
            if (b<=omit || b==u || !g.linked(a,b)) continue;
            if (s.sign(u,a)^s.sign(a,b)^s.sign(b,v)^s.sign(u,v)) return true;
        }
    }
    return false;
}

int read(const Network &g,const Bit &s,int omit=-1) {
    if (s.live) for (uint64_t e:s.ones)
        if (closes(g,s,int(e>>32),int(uint32_t(e)),omit)) return 1;
    return 0;
}

int cost(const Network &g,const Bit &s) {
    assert(s.live && s.ones.size());
    returns::Search bfs(g);
    int best=2*g.size();
    for (uint64_t e:s.ones)
        best=std::min(best,bfs.certificate(g,int(e>>32),[&](int x,int y){return s.sign(x,y);}));
    return best;
}

// Independent unrestricted walk enumeration on an induced subgraph.
bool direct(const Network &g,const Bit &s,int omit) {
    if (!s.live) return false;
    for (int v:g.live_ids()) if (v>omit) {
        for (int i=0;i<g.degree(v);++i) {
            int x=g.neighbor(v,i);
            if (x<=omit || x<=v) continue;
            for (int j=0;j<g.degree(x);++j) {
                int y=g.neighbor(x,j);
                if (y<=v) continue;
                for (int k=0;k<g.degree(y);++k) {
                    int z=g.neighbor(y,k);
                    if (z<=x || !g.linked(z,v)) continue;
                    if (s.sign(v,x)^s.sign(x,y)^s.sign(y,z)^s.sign(z,v)) return true;
                }
            }
        }
    }
    return false;
}

Triple key(int dead,int u,int v) {return {dead,std::min(u,v),std::max(u,v)};}

std::set<Triple> initial(const Network &g,int w,int v) {
    // Each shortest cycle has the marked edge wv followed by
    // a three-link path from a neighbor of v back to w.
    std::set<Triple> entries;
    g.visit_neighbors(v,[&](int a){
        if (a==w) return;
        g.visit_neighbors(a,[&](int b){
            if (b==v || b==w) return;
            g.visit_neighbors(w,[&](int c){
                if (c==v || a==c || !g.linked(b,c)) return;
                std::array<int,5> r{w,v,a,b,c};
                for (int i=0;i<5;++i) {
                    int x=r[i],p=r[(i+4)%5],q=r[(i+1)%5];
                    if (g.degree(x)!=3) continue;
                    g.visit_neighbors(x,[&](int z){
                        if (z!=p && z!=q && (g.linked(z,p) || g.linked(z,q)))
                            entries.insert(key(x,p,q));
                    });
                }
            });
        });
    });
    return entries;
}

void compare(const Network &g,const Bit &sign,const std::set<Triple> &pred,int64_t h) {
    std::set<Triple> got,all;
    Random aux{91,0};
    for (int i=0;i<g.edges();++i) for (bool flip:{false,true}) {
        auto [v,x]=g.direction(i,flip);
        int y=g.inverse_share(v,x);
        if (y==-2) continue;
        int other=restored_end(g,v,x,y);
        assert(other>=0);
        Network next=g;
        Bit s=sign;
        Event e=next.propose(false,true,i,flip,aux);
        e.y=y;
        s.step(next,e,other);
        assert(s.live);
        Triple t=key(x,v,other);
        all.insert(t);
        if (direct(next,s,-1)) got.insert(t);
    }
    assert(got==pred && int64_t(all.size())==h);
}

std::vector<Triple> options(const returns::World &w) {
    const Network &g=w.s.net;
    assert(w.a.ones.size()==1);
    uint64_t e=*w.a.ones.begin();
    int low=int(e>>32),high=int(uint32_t(e));
    std::vector<Triple> out;
    for (int u:{low,high}) {
        int v=u==low?high:low;
        g.visit_neighbors(u,[&](int y){
            if (y==v) return;
            assert(!g.linked(v,y));
            bool in=false;
            g.visit_neighbors(v,[&](int z){in|=z!=u && g.linked(z,y);});
            if (!in) out.push_back({u,v,y});
        });
    }
    std::sort(out.begin(),out.end());
    return out;
}

struct Arm {
    int64_t H,Z;
    std::set<Triple> outcomes;
    int repaired=0,cause=0,loss=0;
    std::array<int,4> recovered{},present{},fresh{},live{};
    int attempts,merges,redraws;

    Arm(returns::World w,Triple choice,bool share,bool check) {
        auto [u,v,y]=choice;
        Network &g=w.s.net;
        const int born=g.births(),base=g.size()+1;
        if (share) {
            Random aux{91,1};
            g.split_chosen(u,v,y,aux);
            w.s.index(y);
        } else g.subdivide(u,v);
        w.s.index(born);
        ++w.s.attempts; // UniformMoves counts every change, including this one.
        w.a.step(g,{true,u,v,share?y:-1},-1);
        w.s.check();
        assert(w.a.ones.size()==1 && w.a.sign(born,v) && cost(g,w.a)==5);
        outcomes=initial(g,born,v);
        DistinctCensus votes(g);
        Z=votes.b+votes.c;
        H=outcomes.size();
        if (check) compare(g,w.a,outcomes,votes.c);
        int first=w.s.attempts,m0=w.s.merges,r0=w.s.redraws;
        int j=0;
        for (int age:{2,4,16,64}) {
            while (g.size()<base*age && w.s.attempts-first<8*base*age) {
                Event e=w.step();
                int elapsed=w.s.attempts-first;
                if (!repaired) {
                    if (!w.a.live) throw std::logic_error("loss before repair");
                    bool hit=!e.split && closes(g,w.a,e.v,w.f.other);
                    if (check && age<=4) assert(hit==(cost(g,w.a)==4));
                    if (hit) {
                        repaired=elapsed;
                        cause=e.x!=born?3:key(e.x,e.v,w.f.other)==key(born,u,v)?1:2;
                    }
                }
                if (!w.a.live && !loss) loss=elapsed;
            }
            if (g.size()!=base*age) throw std::runtime_error("missed stretch crossing");
            w.s.check();
            recovered[j]=repaired!=0;
            present[j]=read(g,w.a);
            fresh[j]=read(g,w.a,born);
            live[j]=w.a.live;
            assert(fresh[j]<=present[j] && present[j]<=recovered[j]);
            if (check) {
                assert(present[j]==direct(g,w.a,-1));
                assert(fresh[j]==direct(g,w.a,born));
            }
            ++j;
        }
        attempts=w.s.attempts-first;merges=w.s.merges-m0;redraws=w.s.redraws-r0;
        assert(attempts-2*merges==63*base);
    }

    void report(std::ostream &out) const {
        out<<','<<H<<','<<Z<<','<<repaired<<','<<cause<<','<<loss;
        for (int j=0;j<4;++j)
            out<<','<<recovered[j]<<','<<present[j]<<','<<fresh[j]<<','<<live[j];
        out<<','<<attempts<<','<<merges<<','<<redraws;
    }
};

std::string run(unsigned id,bool check) {
    returns::World w(id);
    assert(cost(w.s.net,w.a)==4);
    auto choices=options(w);
    std::ostringstream out;
    out<<id<<','<<w.n<<','<<w.s.attempts<<','<<w.s.merges<<','<<w.s.redraws<<','<<choices.size();
    if (choices.empty()) {
        for (int i=0;i<49;++i) out<<",0";
    } else {
        Random pick{89,id},sham{90,id};
        auto t=choices.at(pick.draw(int(choices.size())));
        Arm a(w,t,false,check),b(w,t,true,check);
        assert(!a.outcomes.count(key(w.s.net.births(),t[0],t[1])));
        assert(b.H>a.H && b.outcomes.count(key(w.s.net.births(),t[0],t[1])));
        for (auto e:a.outcomes) assert(b.outcomes.count(e));
        out<<','<<2*sham.draw(2)-1;
        a.report(out);
        b.report(out);
    }
    return out.str();
}
} // namespace

int main(int argc,char **argv) {
    if (argc!=4) return 2;
    int first=std::stoi(argv[1]),end=std::stoi(argv[2]);
    bool check=std::string(argv[3])=="validate";
    if (first>=end || (!check && std::string(argv[3])!="run")) return 2;
    std::cout<<"id,n,steps,merges,redraws,options,sham";
    for (std::string arm:{"e","s"}) {
        for (std::string k:{"H","Z","repair","cause","loss"}) std::cout<<','<<arm<<k;
        for (int j:{2,4,16,64})
            for (std::string k:{"ever","now","new","live"}) std::cout<<','<<arm<<k<<j;
        for (std::string k:{"steps","merges","redraws"}) std::cout<<','<<arm<<k;
    }
    std::cout<<'\n';
    #pragma omp parallel for ordered schedule(dynamic)
    for (int id=first;id<end;++id) {
        auto row=run(id,check);
        #pragma omp ordered
        std::cout<<row<<'\n';
    }
}
