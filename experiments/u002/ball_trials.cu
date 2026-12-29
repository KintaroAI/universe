// U-002a.15. Access on a ball, a family, all-new sites and matched exclusions.
#include "../u001/device_queue.cuh"
#include "../u005/return_length.hpp"
#include "perimeter_metric.cuh"
#include "fan.hpp"
#include <fstream>

namespace {
using namespace perimeter;
using Mask=std::vector<unsigned char>;

struct Cover {
    Circuit ids,index;
    Snapshot g;
    std::vector<std::pair<int,int>> marked;
    int n;

    Cover(const Network &net,const Bit &bit):ids(net.live_ids()),index(net.births(),-1),n(net.size()) {
        for (int i=0;i<n;++i) index[ids[i]]=i;
        g.neighbors.reserve(4*net.edges());
        for (int i=0;i<n;++i) {
            int v=ids[i];
            int b=int(g.neighbors.size());
            g.offsets.push_back(b);
            net.visit_neighbors(v,[&](int u){
                int j=index[u];
                assert(j>=0);
                bool sign=bit.sign(v,u);
                g.neighbors.push_back(2*j+int(sign));
                if (sign && i<j) marked.emplace_back(i,j);
            });
            int end=int(g.neighbors.size());
            g.offsets.push_back(end);
            for (int k=b;k<end;++k) g.neighbors.push_back(g.neighbors[k]^1);
        }
        g.offsets.push_back(int(g.neighbors.size()));
        assert(!marked.empty() && marked.size()==bit.ones.size());
    }

    Circuit lengths(Accelerator *gpu) const {
        // Only need one BFS per distinct endpoint within each batch.
        Circuit answer(n,2*n+1);
        int batch=std::max(1,std::min(64,16000000/n));
        for (int first=0;first<int(marked.size());first+=batch) {
            int end=std::min(first+batch,int(marked.size()));
            Circuit roots;
            for (int i=first;i<end;++i) {
                roots.push_back(2*marked[i].first);
                roots.push_back(2*marked[i].second);
            }
            std::sort(roots.begin(),roots.end());
            roots.erase(std::unique(roots.begin(),roots.end()),roots.end());
            Circuit labels;
            auto rows=gpu?gpu->run(g,roots,&labels):reference(g,roots,&labels);
            auto row=[&](int u){
                auto i=std::lower_bound(roots.begin(),roots.end(),2*u)-roots.begin();
                assert(rows[i*width(roots.size())+roots.size()]>0);
                return labels.data()+i*(2*n);
            };
            for (int i=first;i<end;++i) {
                auto a=row(marked[i].first),b=row(marked[i].second);
                for (int h=0;h<n;++h)
                    answer[h]=std::min(answer[h],a[2*h]+1+b[2*h]);
            }
        }
        return answer;
    }

    // The induced cover may be disconnected. Missing paths cost infinity.
    int distance(int from,int to,const Mask &hide,Circuit &d,Circuit &q,int bound) const {
        if (hide[from/2] || hide[to/2]) return bound;
        std::fill(d.begin(),d.end(),-1);
        int first=0,end=1;
        q[0]=from;d[from]=0;
        while (first<end) {
            int u=q[first++];
            if (d[u]+1>=bound) break;
            for (int i=g.offsets[u];i<g.offsets[u+1];++i) {
                int v=g.neighbors[i];
                if (d[v]!=-1 || hide[v/2]) continue;
                if (v==to) return d[u]+1;
                d[v]=d[u]+1;
                q[end++]=v;
            }
        }
        return bound;
    }

    int minimum(const Mask &hide,bool validate) const {
        int best=2*n+1;
        Circuit d(2*n),q(2*n);
        for (auto [v,u]:marked) {
            best=1+distance(2*v,2*u,hide,d,q,best-1);
            if (best==4) break;
        }
        if (validate) {
            int direct=2*n+1;
            for (int v=0;v<n;++v)
                direct=distance(2*v,2*v+1,hide,d,q,direct);
            assert(direct==best);
        }
        return best>2*n?0:best;
    }
};

struct Stat {
    int old=0,D=0,unique=0,all=0,g=0,best=0,h=0,r=0,home=0,at=0,more=0,
        four=0,eight=0,fresh=0,random=0,marks=0;
    void measure(const Network &net,const Family &f,const Bit &bit,Accelerator *gpu,
                 int origin,unsigned id,int age) {
        Circuit sites;
        bool odd=false;
        for (const auto &m:f.members) {
            sites.insert(sites.end(),m.r.begin(),m.r.end());
            for (int i=0;i<m.size();++i)
                odd^=bit.sign(m.r[i],m.r[(i+1)%m.size()]);
        }
        assert(odd);
        std::sort(sites.begin(),sites.end());
        sites.erase(std::unique(sites.begin(),sites.end()),sites.end());
        unique=int(sites.size());
        all=sites.front()>origin;
        auto snap=net.snapshot(unique,sites);
        Spread d;
        d.measure(snap,snap.markers,gpu);
        D=d.diameter;
        Cover cover(net,bit);
        int n=net.size();
        marks=int(cover.marked.size());
        auto cost=cover.lengths(gpu);
        g=*std::min_element(cost.begin(),cost.end());
        r=g/2;
        home=cost[cover.index.at(bit.home)]/2;
        Mask remove(n),control(n);
        for (int i=0;i<n;++i) {
            int length=cost[i];
            assert(length>=4 && length<=2*n-1);
            best+=length==g;
            h+=length<=g+1;
            at+=length/2==r;
            more+=length/2<=r+1;
            four+=length/2<=4;
            eight+=length/2<=8;
            if (cover.ids[i]<=origin) {remove[i]=1; ++old;}
        }
        assert(g<=best && best<=at && at<=h && h<=more && D>=r && home>=r);
        Random rng{88,id,unsigned(age)};
        for (int i:rng.sample(n,old)) control[i]=1;
        fresh=cover.minimum(remove,n<=300);
        random=cover.minimum(control,n<=300);
        assert((!fresh || fresh>=g) && (!random || random>=g));
        if (all) assert(fresh);
        returns::Search bfs(net);
        for (int i=0;i<n;++i) if (n<=300 || cover.ids[i]==bit.home) {
            int v=cover.ids[i];
            auto sign=[&](int a,int b){return bit.sign(a,b);};
            assert(bfs.certificate(net,v,sign)==cost[i]);
        }
    }
};

void run(unsigned id,int power,const fs::path &path,Accelerator *gpu) {
    if (power>18) throw std::invalid_argument("population range");
    std::ofstream out(path/"ball.csv");
    out<<"id,age,n,steps,merges,redraws,sign,old,D,unique,all,g,best,h,r,home,at,more,"
          "four,eight,fresh,random,marks\n";
    returns::World w(id);
    const auto &net=w.s.net;
    Family family(net,square(net,w.origin,id));
    for (int age=1;age<=(1<<(power-6));age*=4) {
        int n=w.n*age;
        while (net.size()<n && w.s.attempts-w.placed<8*n) {
            auto event=w.step();
            if (w.a.live) family.step(net,event,w.f.other,w.s.attempts);
        }
        if (net.size()!=n) throw std::runtime_error("missed crossing");
        w.s.check();
        Stat s;
        if (w.a.live) s.measure(net,family,w.a,gpu,w.origin,id,age);
        out<<id<<','<<age<<','<<n<<','<<w.s.attempts<<','<<w.s.merges<<','<<w.s.redraws
           <<','<<w.a.live<<','<<s.old<<','<<s.D<<','<<s.unique<<','<<s.all<<','<<s.g
           <<','<<s.best<<','<<s.h<<','<<s.r<<','<<s.home<<','<<s.at<<','<<s.more
           <<','<<s.four<<','<<s.eight<<','<<s.fresh<<','<<s.random<<','<<s.marks<<'\n';
    }
    out.close();
    if (!out) throw std::runtime_error("write failed");
}
} // namespace

int main(int argc,char **argv) {return run_queue(argc,argv,run);}
