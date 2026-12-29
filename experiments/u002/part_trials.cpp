#include "parts.hpp"
#include "holes.hpp"
#include "../u005/return_length.hpp"
using namespace parts;

static void validate(const Network &g,SnapshotParts &p,const std::vector<std::pair<int,int>> &lengths) {
    loops::Observer<512> old(g);
    assert(old.dimension()==p.b);
    returns::Search bfs(g);
    loops::Basis<512> all,only;
    for (int i=0;i<g.edges();++i) {
        auto [u,v]=g.direction(i,false);
        std::bitset<512> row;
        if (p.open(u,v)) row.set(i);
        only.insert(row);
    }
    for (int h:g.live_ids()) {
        std::bitset<512> cut;
        std::unordered_map<int,std::bitset<512>> signs;
        g.visit_neighbors(h,[&](int x) {
            int i=p.id(h,x)/2;
            signs[p.group(h,x)].set(i);
            cut.set(i);
        });
        only.insert(cut);
        int l=-1,o=-1;
        bool direct=false,direct_open=false;
        for (auto &[j,mask]:signs) {
            all.insert(mask);
            auto s=[&](int u,int v) {return mask.test(p.id(u,v)/2);};
            int k=bfs.lifted(g,h,s).l;
            if (k>=0 && k<=8) {
                l=l<0?k:std::min(l,k);
                if (mask.count()==1) o=o<0?k:std::min(o,k);
            }
            assert(mask.any() && j>=0);
        }
        g.visit_neighbors(h,[&](int x){
            g.visit_neighbors(x,[&](int y){
                if (y!=h) g.visit_neighbors(y,[&](int z){
                    if (z!=x && g.linked(z,h) && p.group(h,x)!=p.group(h,z)) {
                        direct=true;
                        direct_open|=p.open(h,x)||p.open(h,z);
                    }
                });
            });
        });
        auto [u,v]=lengths[h];
        assert(std::max(l,0)==std::max(u,0) && std::max(o,0)==std::max(v,0));
        assert((u==4)==direct && (v==4)==direct_open);
    }
    assert(all.rank-g.size()+1==p.visible && only.rank-g.size()+1==p.bare);
}

static std::string run(unsigned id,bool check) {
    UniformMoves s(id);
    DistinctFilter f(id);
    const auto &g=s.net;
    std::ostringstream out;
    for (int n=256;n<=16384;n*=4) {
        while (g.size()<n && s.attempts<8*16384) f.step(s);
        if (g.size()!=n) throw std::runtime_error("missed crossing");
        s.check();
        SnapshotParts p(g);
        Waves bfs(g);
        int multiple=0,square=0,short8=0,four=0,eight=0;
        std::vector<std::pair<int,int>> lengths(g.births());
        for (int h:g.live_ids()) {
            int a=bfs.shortest(g,p,h,false),b=bfs.shortest(g,p,h,true);
            assert(b<=0 || (a>0 && a<=b));
            multiple+=a>=0;
            square+=a==4;short8+=a>0;
            four+=b==4;eight+=b>0;
            lengths[h]={a,b};
        }
        if (check && n==256) validate(g,p,lengths);
        out<<id<<','<<n<<','<<s.attempts<<','<<s.merges<<','<<s.redraws<<','
           <<g.edges()<<','<<p.triangles<<','<<p.b<<','<<p.visible<<','<<p.bare<<','
           <<multiple<<','<<square<<','<<short8<<','<<four<<','<<eight<<'\n';
    }
    return out.str();
}

int main(int argc,char **argv) {
    if (argc!=3 && argc!=4) return 2;
    for (int n:{5,6,7,8,12}) {
        Network g(Ring,n);
        SnapshotParts p(g);
        assert(!p.visible && !p.bare && p.b==int(n>=7));
        validate(g,p,std::vector<std::pair<int,int>>(n));
    }
    int first=std::stoi(argv[1]),end=std::stoi(argv[2]);
    std::vector<std::string> rows(end-first);
    #pragma omp parallel for schedule(dynamic)
    for (int i=first;i<end;++i) rows[i-first]=run(i,argc==4);
    std::cout<<"id,n,steps,merges,redraws,m,T,b,visible,bare,multiple,square,short8,four,eight\n";
    for (auto &row:rows) std::cout<<row;
}
