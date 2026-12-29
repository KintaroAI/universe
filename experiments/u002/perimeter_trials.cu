// U-002a.10. Joint perimeter and whole-graph distances with two size-matched controls.
#include "../u001/device_queue.cuh"
#include "../u005/return_length.hpp"
#include "perimeter.hpp"
#include <fstream>

namespace {
using namespace perimeter;

struct Spread {
    int diameter=0;
    int64_t total=0;
    void measure(const Snapshot &g,const Circuit &c,Accelerator *gpu) {
        int k=int(c.size());
        if (size_t(k)*g.size()>450000000) throw std::runtime_error("large distance batch");
        auto rows=gpu?gpu->run(g,c):reference(g,c);
        for (int i=0;i<k;++i) {
            assert(rows[i*width(k)+k]>0);
            for (int j=0;j<i;++j) {
                int d=rows[i*width(k)+j];
                assert(d>0 && d==rows[j*width(k)+i]);
                diameter=std::max(diameter,d);
                total+=d;
            }
        }
    }
};

static Circuit nearby(const Snapshot &g,int k,Random &rng) {
    std::vector<char> used(g.size());
    Circuit layer{rng.draw(g.size())},out;
    used[layer[0]]=true;
    while (true) {
        assert(!layer.empty());
        for (int i=0;i<int(layer.size());++i) {
            std::swap(layer[i],layer[i+rng.draw(int(layer.size())-i)]);
            out.push_back(layer[i]);
            if (int(out.size())==k) return out;
        }
        Circuit next;
        for (int u:layer) for (int i=g.offsets[u];i<g.offsets[u+1];++i) {
            int v=g.neighbors[i];
            if (!used[v]) {used[v]=true;next.push_back(v);}
        }
        layer.swap(next);
    }
}

static void consistent(const returns::World &w,const Track &t) {
    if (t.lost) return;
    const auto &g=w.s.net;
    assert(inspect(g,t.r)==Live);
    int parity=0;
    for (int i=0;i<t.size();++i) {
        int u=t.r[i],v=t.r[(i+1)%t.size()];
        assert(t.pos[u]==i && g.linked(u,v));
        parity^=w.a.sign(u,v);
    }
    if (w.a.live) assert(parity);
}

static void run(unsigned id,int power,const fs::path &path,Accelerator *gpu) {
    if (power>16) throw std::invalid_argument("use 12, 14 or 16");
    std::ofstream out(path/"perimeter.csv");
    out<<"id,age,n,steps,merges,redraws,sign,stop,loss_at,k,peak,back8,back16,"
          "insert,slide,contract,sub,founders,new,L,D,total,U,uniform,B,ball\n";
    returns::World w(id);
    const auto &g=w.s.net;
    Track t(g,square(g,w.origin,id));
    assert(w.a.sign(w.origin,t.r[3]));
    int loss_at=0;
    for (int age=1;age<=(1<<(power-6));age*=4) {
        const int n=age*w.n;
        while (g.size()<n && w.s.attempts-w.placed<8*n) {
            bool check=power==12 && !t.lost;
            Circuit prev=check?t.r:Circuit();
            Event e=w.step();
            t.step(g,e,w.f.other);
            if (t.lost && !loss_at) loss_at=w.s.attempts;
            if (check) {
                compare(prev,g,e,w.f.other,t);
                consistent(w,t);
            }
        }
        if (g.size()!=n) throw std::runtime_error("missed crossing");
        w.s.check();
        consistent(w,t);
        int old=0,fresh=0,k=0,l=0;
        Spread d,u,b;
        if (!t.lost) {
            k=t.size();
            for (int v:t.start) old+=t.has(v);
            for (int v:t.r) fresh+=v>w.origin;
            auto snap=g.snapshot(k,t.r);
            Random root{84,id,unsigned(age)},uniform{85,id,unsigned(age)},ball{86,id,unsigned(age)};
            d.measure(snap,snap.markers,gpu);
            u.measure(snap,uniform.sample(n,k),gpu);
            b.measure(snap,nearby(snap,k,ball),gpu);
            assert(2*d.diameter<=k);
            if (w.a.live) {
                int h=t.r[root.draw(k)];
                returns::Search search(g);
                auto sign=[&](int x,int y){return w.a.sign(x,y);};
                l=search.certificate(g,h,sign);
                assert(l>=4 && l<=k && l<=2*d.diameter+1);
                if (power==12) assert(l==search.lifted(g,h,sign).l);
            }
        }
        out<<id<<','<<age<<','<<n<<','<<w.s.attempts<<','<<w.s.merges<<','<<w.s.redraws
           <<','<<w.a.live<<','<<t.lost<<','<<loss_at<<','<<k<<','<<t.peak<<','<<t.back8
           <<','<<t.back16<<','<<t.insert<<','<<t.slide<<','<<t.contract<<','<<t.sub
           <<','<<old<<','<<fresh<<','<<l<<','<<d.diameter<<','<<d.total<<','<<u.diameter
           <<','<<u.total<<','<<b.diameter<<','<<b.total<<'\n';
    }
    out.close();
    if (!out) throw std::runtime_error("write error");
}
} // namespace

int main(int argc,char **argv) {return run_queue(argc,argv,run);}
