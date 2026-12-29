// U-002a.12. A family of moving circuits. Branches do not influence graph updates.
#pragma once
#include "perimeter.hpp"
#include "holes.hpp"
#include <limits>

namespace perimeter {

inline std::vector<Circuit> divide(const Network &g,const Circuit &r) {
    int n=int(r.size());
    std::vector<std::pair<int,int>> chords;
    for (int i=0;i<n;++i) for (int j=i+2;j<n;++j)
        if ((i || j+1!=n) && g.linked(r[i],r[j])) chords.emplace_back(i,j);
    if (chords.empty()) return {r};
    int center=-1;
    for (int i:{chords.front().first,chords.front().second}) {
        bool ok=true;
        for (const auto &xy:chords) ok&=xy.first==i || xy.second==i;
        if (ok) {center=i; break;}
    }
    if (center<0) throw std::runtime_error("chords have no common endpoint");
    int c=r[center];
    std::vector<Circuit> pieces;
    Circuit current{c,r[(center+1)%n]};
    for (int j=2;j<n;++j) {
        int u=r[(center+j)%n];
        current.push_back(u);
        if (g.linked(c,u)) {
            pieces.emplace_back(std::move(current));
            current={c,u};
        }
    }
    assert(pieces.size()==chords.size()+1 && current.size()==2);
    return pieces;
}

inline void credit(int64_t &n,int64_t x=1) {
    if (x<0 || std::numeric_limits<int64_t>::max()-n<x)
        throw std::overflow_error("perimeter ledger");
    n+=x;
}

struct Family {
    std::vector<Track> members;
    int first=0,failed=0;
    bool triangle=true;
    int64_t excess,added=0,shorter=0,dropped=0,chords=0,branches=0;

    Family(const Network &g,const Circuit &root) : excess(int(root.size())-2) {
        members.emplace_back(g,root);
    }

    void step(const Network &g,Event e,int other,int number) {
        if (members.empty()) return;
        std::vector<Track> born;
        bool prune=false;
        assert(!triangle || members.size()==1);
        for (auto &m:members) {
            int k=m.size();
            m.step(g,e,other);
            if (m.size()==k+1) {credit(excess);credit(added);}
            else if (m.size()==k-1) {--excess;credit(shorter);}
            else assert(m.size()==k);
            if (!m.lost) continue;
            if (!first) {first=int(m.lost);failed=number;}
            prune=true;
            auto pieces=divide(g,m.r);
            credit(chords,pieces.size()-1);
            int retained=0,long_count=0,budget=0;
            for (auto &p:pieces) {
                int cost=int(p.size())-2;
                budget+=cost;
                long_count+=p.size()>=4;
                auto state=inspect(g,p);
                assert(state!=Chord);
                if (state==Live) {
                    born.emplace_back(g,p);
                    ++retained;
                } else {
                    credit(dropped,cost);
                    excess-=cost;
                }
            }
            assert(budget==m.size()-2 && excess>=0);
            if (retained>1) credit(branches);
            if (long_count!=1 || retained!=1) triangle=false;
        }
        if (prune) {
            auto dead=[](const Track &t){return t.lost!=Live;};
            members.erase(std::remove_if(members.begin(),members.end(),dead),members.end());
            for (auto &m:born) members.emplace_back(std::move(m));
        }
        int64_t total=0;
        for (auto &m:members) credit(total,m.size()-2);
        assert(total==excess && (!triangle || members.size()==1));
    }
};

// Linear observations are separate. Reduce forms modulo exactly
// the admissibility constraints accumulated since placement.
using Observer=loops::Observer<256>;
using Bits=Observer::Bits;

inline Bits reduce(Bits x,const Observer &old) {
    for (size_t j=0;j<x.size();++j)
        if (x[j] && old.equations.pivots[j].any()) x^=old.equations.pivots[j];
    return x;
}
inline Bits response(const Observer &old,const Circuit &r) {
    Bits x;
    for (size_t i=0;i<r.size();++i) x^=old.read(r[i],r[(i+1)%r.size()]);
    return reduce(x,old);
}

struct Information {
    Circuit sites;
    int longest=0,initial=0,rank=0,zero=0,matches=0,all_long=0;
    int64_t perimeter=0;
    Information(const Network &g,const Family &fam,const Observer &old,Bits original) {
        auto goal=reduce(original,old);
        initial=int(goal.any());
        loops::Basis<256> basis;
        Bits sum;
        for (const auto &m:fam.members) {
            assert(inspect(g,m.r)==Live);
            sites.insert(sites.end(),m.r.begin(),m.r.end());
            auto p=response(old,m.r);
            basis.insert(p);
            sum^=p;
            credit(perimeter,m.size());
            if (!p.any()) ++zero;
            bool ok=initial && goal==p;
            matches+=ok;
            if (m.size()>longest) {all_long=ok;longest=m.size();}
            else if (m.size()==longest) all_long&=ok;
        }
        if (sum!=goal) throw std::runtime_error("lost original response");
        rank=basis.rank;
        assert(initial<=rank && perimeter-int64_t(2*fam.members.size())==fam.excess);
        std::sort(sites.begin(),sites.end());
        sites.erase(std::unique(sites.begin(),sites.end()),sites.end());
    }
};
} // namespace perimeter
