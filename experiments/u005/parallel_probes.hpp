#pragma once
// U-005a.26. Each bit position is a different experiment. An OR over
// different vertices combines messages only within the same experiment.
#include "return_length.hpp"

namespace returns {
struct Parallel {
    using Word=uint64_t;
    std::vector<int> roots,carrier;
    const int words;
    std::vector<std::vector<Word>> a;

    explicit Parallel(const Network &g) : roots(g.live_ids()),carrier(g.births()),
        words((g.size()+63)/64),a(g.births()) {
        std::iota(carrier.begin(),carrier.end(),0);
        for (int i=0;i<g.size();++i) {
            auto &r=a[roots[i]];
            r.resize(4*words);
            r[i/64]=r[2*words+i/64]=Word(1)<<(i%64);
        }
    }

    int follow(int u) const {
        while (carrier[u]!=u) u=carrier[u];
        return u;
    }

    void change(const Bit &f,Event e,int other) {
        auto [split,v,x,y]=e;
        assert(v>=0 && f.live);
        // A positive surviving assignment has a cycle. The singleton
        // and pair cases therefore cannot precede this observation.
        int child=int(a.size());
        if (split) {
            a.emplace_back(4*words,Word(0));
            carrier.push_back(child);
        } else {
            assert(other>=0);
            carrier[x]=v;
        }
        int cost=f.sign(v,x),third=y>=0?f.sign(v,y):0,end=split?0:(cost^f.sign(x,other));
        for (int mode : {0,2}) {
            Word *p=a[v].data()+mode*words,*q=a[x].data()+(mode+cost)*words;
            Word *pp=p+words,*qq=a[x].data()+(mode+1-cost)*words;
            Word *r=nullptr,*rr=nullptr,*s=nullptr,*ss=nullptr;
            if (mode && y>=0) {
                r=a[y].data()+(mode+third)*words;
                rr=a[y].data()+(mode+1-third)*words;
            }
            if (!split && mode) {
                s=a[other].data()+(mode+end)*words;
                ss=a[other].data()+(mode+1-end)*words;
            }
            Word *born=split?a[child].data()+mode*words:nullptr;
            for (int i=0;i<words;++i) {
                Word left=p[i]|q[i],right=pp[i]|qq[i];
                if (r) {left|=r[i];right|=rr[i];}
                if (s) {left|=s[i];right|=ss[i];}
                p[i]=left;pp[i]=right;
                if (born) {q[i]=born[i]=left;qq[i]=born[words+i]=right;}
                if (r) {r[i]=left;rr[i]=right;}
                if (s) {s[i]=left;ss[i]=right;}
            }
        }
        if (!split) std::vector<Word>().swap(a[x]);
    }

    int flags(int i,int v,int mode) const {
        const auto &data=a[v];
        assert(!data.empty());
        int k=mode*words+i/64;
        return int((data[k]>>(i%64))&1)+2*int((data[k+words]>>(i%64))&1);
    }

    int read(int i) const {
        int h=follow(roots[i]);
        int edge=flags(i,h,0),all=flags(i,h,2);
        assert(edge && (edge|all)==all);
        return (edge==3)+2*(all==3);
    }
};

// Separate byte flags for direct replay at every small launch site,
// and at the original record and a fixed sample on larger worlds.
struct Replay {
    std::vector<int> chosen;
    std::vector<Probe> p;

    Replay(const Network &g,const Bit &a,const Parallel &x,unsigned id) {
        int k=g.size()<=300?g.size():8;
        Random draw{81,id,unsigned(g.size())};
        chosen=draw.sample(g.size(),k);
        auto it=std::lower_bound(x.roots.begin(),x.roots.end(),a.home);
        assert(it!=x.roots.end() && *it==a.home);
        chosen.push_back(int(it-x.roots.begin()));
        p.resize(chosen.size());
        for (int i=0;i<int(p.size());++i) p[i].reset(g.births(),x.roots[chosen[i]]);
    }

    void change(const Network &g,const Bit &a,const Parallel &x,Event e,int other) {
        for (int i=0;i<int(p.size());++i) {
            a.receive(p[i],e,other);
            for (int v : {e.v,e.split?e.x:-1,e.y,e.split?g.births()-1:other}) if (v>=0) {
                assert(x.flags(chosen[i],v,0)==p[i].edge[v]);
                assert(x.flags(chosen[i],v,2)==p[i].broad[v]);
            }
        }
    }
};
} // namespace returns
