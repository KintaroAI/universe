// Efficient proposals for a graph in the closed class of U-002b.02.
// O(m) possible face and inverse tickets plus the uncovered birth weight.
// Only inspect and update edges in the local four-site configuration.
#pragma once
#include "face.hpp"
#include <array>
#include <map>
#include <set>

namespace universe {
using FastFilter = FaceFilter;

struct FastFace {
    Network net;
    int start, attempts=0, merges=0;
    int64_t redraws=0, mass=0;
    Random events, sites, share;
    std::set<std::pair<int,int>> bare;
    std::map<int,int> incidence;

    int c(int v) const { return std::max(1,net.degree(v)-1); }

    // -1 is uncovered, -2 has multiple common neighbors.
    int third(int v,int x) const {
        if (net.degree(x)<net.degree(v)) std::swap(v,x);
        int y=-1;
        for (int i=0;i<net.degree(v);++i) {
            int u=net.neighbor(v,i);
            if (net.linked(x,u)) {
                if (y>=0) return -2;
                y=u;
            }
        }
        return y;
    }

    void insert(int v,int x) {
        if (v>x) std::swap(v,x);
        if (bare.emplace(v,x).second) {
            ++incidence[v]; ++incidence[x]; mass+=c(v)+c(x);
        }
    }

    int count(int v) const {
        auto it=incidence.find(v);
        return it==incidence.end()?0:it->second;
    }

    explicit FastFace(unsigned id,Shape shape=Path,int n=1):
        net(shape,n),start(n),events{71,id,0},sites{71,id,4},share{71,id,8} {
        for (int i=0;i<net.edges();++i) {
            auto [v,x]=net.direction(i,false);
            if (third(v,x)==-1) insert(v,x);
        }
    }

    template<class Apply>
    Event update(int v,int x,int y,int w,Apply apply) {
        // If all edges are covered, the only possible moves in the
        // class are a single-face subdivision or its exact reverse.
        if (bare.empty() && y>=0) return apply();
        const int old=net.births();
        std::array<int,4> local{v,x,y,w};
        std::sort(local.begin(),local.end());
        for (int b : local) if (b>=0 && b<old) {
            for (int a : local) if (a>=0 && a<b && bare.erase({a,b})) {
                mass-=c(a)+c(b);
                if (--incidence[a]==0) incidence.erase(a);
                if (--incidence[b]==0) incidence.erase(b);
            }
        }
        // Other edges of y can change their weight, but not coverage.
        if (y>=0) mass-=int64_t(count(y))*c(y);
        auto result=apply();
        if (y>=0) mass+=int64_t(count(y))*c(y);
        for (int b : local) if (b>=0) {
            for (int a : local) if (a>=0 && a<b && net.linked(a,b) && third(a,b)==-1)
                insert(a,b);
        }
        return result;
    }

    Event step(FastFilter &f, bool feedback) {
        if (!feedback) throw std::logic_error("restricted sampler only");
        f.other=f.erased_share=-1;
        f.doubled=false;
        ++attempts;
        if (!net.edges()) {
            int v=net.live_ids().front();
            net.split_singleton();
            insert(v,net.births()-1);
            return {true,-1,-1,-1};
        }
        const int m=net.edges();
        for (;;++redraws) {
            int64_t ticket=events.draw64(3LL*m+mass);
            if (ticket<m) {
                auto [v,x]=net.direction(int(ticket),false);
                int y=third(v,x);
                if (y<0) { ++f.forbidden_births; continue; }
                if (sites.draw(2)) std::swap(v,x);
                f.doubled=true;
                return update(v,x,y,net.births(),[&]{return net.split_chosen(v,x,y,share);});
            }
            if (ticket<3LL*m) {
                int i=int((ticket-m)/2);
                bool flip=(ticket-m)%2;
                auto [v,w]=net.direction(i,flip);
                int y=net.inverse_share(v,w);
                if (y==-2) continue;
                int x=restored_end(net,v,w,y);
                if (x>=0 && !allowed_face(net,v,x,y,w)) {
                    ++f.forbidden_deaths;
                    continue;
                }
                bool d=double_death(net,v,w,y);
                if (!f.keep(d,f.rejected_deaths,f.doubled_deaths)) continue;
                f.doubled=d;
                f.other=x;
                f.erased_share=y;
                ++merges;
                return update(v,x,y,w,[&]{return net.propose(false,true,i,flip,share);});
            }
            ticket-=3LL*m;
            int v=-1,x=-1;
            for (auto [s,t] : bare) {
                if (ticket<c(s)) {v=s; x=t; break;}
                ticket-=c(s);
                if (ticket<c(t)) {v=t; x=s; break;}
                ticket-=c(t);
            }
            if (v<0) throw std::logic_error("uncovered ticket");
            bool d=net.size()==2;
            if (!f.keep(d,f.rejected_births,f.doubled_births)) continue;
            int y=-1;
            if (net.degree(v)>1) {
                y=net.neighbor(v,int(ticket));
                if (y==x) y=net.neighbor(v,net.degree(v)-1);
            }
            f.doubled=d;
            return update(v,x,y,net.births(),[&]{return net.split_chosen(v,x,y,share);});
        }
    }

    void check() const {
        assert(net.size()==start+attempts-2*merges);
        int64_t total=0;
        std::map<int,int> actual;
        for (int i=0;i<net.edges();++i) {
            auto [v,x]=net.direction(i,false);
            bool free=third(v,x)==-1;
            assert(free==bool(bare.count(std::minmax(v,x))));
            if (free) {
                ++actual[v]; ++actual[x];
                total+=c(v)+c(x);
            }
        }
        assert(total==mass && actual==incidence);
    }
};
} // namespace universe
