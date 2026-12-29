// U-002a.10. Given an initial unmarked square, follow its material perimeter.
#pragma once
#include "face.hpp"
#include <set>

namespace perimeter {
using namespace universe;
using Circuit=std::vector<int>;

inline Circuit square(const Network &g,int w,unsigned id) {
    assert(g.degree(w)==3);
    int x=-1;
    g.visit_neighbors(w,[&](int v){
        bool isolated=true;
        g.visit_neighbors(w,[&](int u){isolated&=!g.linked(u,v);});
        if (isolated) {assert(x==-1);x=v;}
    });
    assert(x>=0);
    std::vector<std::pair<int,int>> choices;
    g.visit_neighbors(w,[&](int u){
        if (u!=x) g.visit_neighbors(u,[&](int z){
            if (z!=w && g.linked(x,z)) choices.emplace_back(u,z);
        });
    });
    std::sort(choices.begin(),choices.end());
    Random rng{83,id};
    auto pair=choices.at(rng.draw(int(choices.size())));
    return {w,pair.first,pair.second,x};
}

enum Stop {Live,Triangle,Chord,Hub};

inline Stop inspect(const Network &g,const Circuit &r) {
    int k=int(r.size()),best=r.front();
    if (k<4) return Triangle;
    for (int i=0;i<k;++i) {
        int v=r[i];
        assert(g.linked(v,r[(i+1)%k]));
        if (g.degree(v)<g.degree(best)) best=v;
        for (int j=i+2;j<k;++j)
            if ((i || j+1!=k) && g.linked(v,r[j])) return Chord;
    }
    for (int i=0;i<g.degree(best);++i) {
        int u=g.neighbor(best,i);
        if (g.degree(u)>=k && std::all_of(r.begin(),r.end(),[&](int v){return g.linked(v,u);}))
            return Hub;
    }
    return Live;
}

struct Track {
    Circuit start,r,pos;
    int insert=0,slide=0,contract=0,sub=0,peak=0;
    bool back8=false,back16=false;
    Stop lost=Live;
    Track(const Network &g,Circuit c): start(c),r(c),pos(g.births(),-1),peak(c.size()) {
        index();
        assert(inspect(g,r)==Live);
    }
    void index() {
        for (int i=0;i<int(r.size());++i) pos[r[i]]=i;
    }
    bool has(int u) const {return u>=0 && pos[u]>=0;}
    int size() const {return int(r.size());}

    void step(const Network &g,Event e,int other) {
        if (lost) return;
        int v=e.v,x=e.x,k=size();
        if (e.split) {
            int w=g.births()-1;
            assert(w==int(pos.size()));
            pos.push_back(-1);
            if (!has(v) || !has(x)) return;
            int i=pos[v],j=pos[x];
            assert((i+1)%k==j || (j+1)%k==i);
            if (has(e.y)) {
                assert(r[(i+1)%k]==e.y || r[(i+k-1)%k]==e.y);
                pos[v]=-1;
                r[i]=w;
                pos[w]=i;
                ++slide;
            } else {
                r.insert(r.begin()+((i+1)%k==j?j:i),w);
                index();
                ++insert;
            }
        } else {
            if (has(x)) {
                int j=pos[x];
                pos[x]=-1;
                if (has(v)) {
                    r.erase(r.begin()+j);
                    ++contract;
                } else {
                    r[j]=v;
                    ++sub;
                }
                index();
            } else if (other<0 || (!has(v) && !has(other))) return;
            // A restored edge can make a chord or a common hub even
            // if the removed site was outside. No other links are added.
            lost=inspect(g,r);
            if (lost) return;
        }
        peak=std::max(peak,size());
        if (size()==4) {back8|=peak>=8;back16|=peak>=16;}
        assert(size()==int(start.size())+insert-contract);
    }
};

// Slow independent replay. Try the longer path and each endpoint
// replacement on a split. Validate every pair, including on unrelated
// events. For erasures retain every compatible survivor convention.
inline std::set<std::pair<int,int>> edge_set(const Circuit &r) {
    std::set<std::pair<int,int>> key;
    for (int i=0;i<int(r.size());++i) key.insert(std::minmax(r[i],r[(i+1)%r.size()]));
    return key;
}

inline bool simple(const Network &g,const Circuit &r) {
    int k=int(r.size());
    if (k<4 || int(std::set<int>(r.begin(),r.end()).size())!=k) return false;
    for (int i=0;i<k;++i) for (int j=0;j<i;++j)
        if (g.linked(r[i],r[j])!=(i==j+1 || i-j==k-1)) return false;
    int h=r[0];
    for (int i=0;i<g.degree(h);++i) {
        int v=g.neighbor(h,i),s=0;
        for (int u:r) s+=g.linked(v,u);
        if (s==k) return false;
    }
    return true;
}

inline void compare(const Circuit &old,const Network &g,Event e,int other,const Track &t) {
    std::vector<Circuit> proposals;
    if (e.split) {
        auto cycle=edge_set(old);
        if (!cycle.count(std::minmax(e.v,e.x))) proposals.push_back(old);
        else {
            int child=g.births()-1;
            for (int i=0;i<int(old.size());++i) {
                if (g.linked(old[i],old[(i+1)%old.size()])) continue;
                Circuit add=old;
                add.insert(add.begin()+i+1,child);
                proposals.push_back(add);
            }
            for (int u:{e.v,e.x}) {
                Circuit sub=old;
                *std::find(sub.begin(),sub.end(),u)=child;
                proposals.push_back(sub);
            }
        }
    } else {
        for (int u:{e.v,other}) {
            if (u<0 || (u!=e.v && (e.y<0 || !g.linked(e.y,u)))) continue;
            Circuit a;
            for (int x:old) {
                if (x!=e.x) a.push_back(x);
                else if (std::find(old.begin(),old.end(),u)==old.end()) a.push_back(u);
            }
            proposals.push_back(a);
        }
    }
    bool any=false;
    for (const auto &r:proposals) if (simple(g,r)) {
        assert(edge_set(r)==edge_set(t.r));
        any=true;
    }
    assert(any==!t.lost);
}
} // namespace perimeter
