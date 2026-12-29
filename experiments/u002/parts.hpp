// U-002a.09. No extra state in the world. Rebuild tests from an undirected snapshot.
#pragma once
#include "face.hpp"
#include <iterator>
#include <unordered_map>

namespace parts {
using namespace universe;

struct Components {
    std::vector<int> p;
    int count;
    explicit Components(int n) : p(n,-1),count(n) {}
    int root(int i) {return p[i]<0?i:p[i]=root(p[i]);}
    void join(int a,int b) {
        a=root(a);b=root(b);
        if (a==b) return;
        if (p[a]>p[b]) std::swap(a,b);
        p[a]+=p[b];
        p[b]=a;
        --count;
    }
};

// Exact sparse binary elimination, one triangle per input row.
struct Faces {
    std::vector<std::vector<int>> basis;
    int rank=0;
    explicit Faces(int m): basis(m) {}
    void insert(int a,int b,int c) {
        std::vector<int> row{a,b,c},tmp;
        std::sort(row.begin(),row.end());
        while (!row.empty()) {
            auto &x=basis[row.back()];
            if (x.empty()) {
                x.swap(row);
                ++rank;
                return;
            }
            tmp.clear();
            std::set_symmetric_difference(row.begin(),row.end(),x.begin(),x.end(),
                                          std::back_inserter(tmp));
            row.swap(tmp);
        }
    }
};

struct SnapshotParts {
    static uint64_t key(int u,int v) {return (uint64_t(u)<<32)|unsigned(v);}
    std::unordered_map<uint64_t,int> half;
    Components local;
    std::vector<char> covered;
    int b=0,bare=0,visible=0,triangles=0;
    int id(int u,int v) const {return half.at(key(u,v));}
    int group(int u,int v) {return local.root(id(u,v));}
    bool open(int u,int v) const {return !covered[id(u,v)/2];}
    explicit SnapshotParts(const Network &g) : local(2*g.edges()),covered(g.edges()) {
        int n=g.size(),m=g.edges();
        Faces faces(m);
        Components core(g.births());
        for (int i=0;i<m;++i) {
            auto [u,v]=g.direction(i,false);
            half[key(u,v)]=2*i;
            half[key(v,u)]=2*i+1;
        }
        for (int i=0;i<m;++i) {
            auto [u,v]=g.direction(i,false);
            if (g.degree(u)>g.degree(v)) std::swap(u,v);
            g.visit_neighbors(u,[&](int x) {
                if (x<=u || x<=v || !g.linked(x,v)) return;
                int uv=id(u,v),ux=id(u,x),vx=id(v,x);
                local.join(uv,ux);
                local.join(uv^1,vx);
                local.join(ux^1,vx^1);
                covered[i]=covered[ux/2]=covered[vx/2]=1;
                faces.insert(i,ux/2,vx/2);
                ++triangles;
            });
        }
        Components separated=local;
        int singles=0;
        for (int i=0;i<m;++i) {
            auto [u,v]=g.direction(i,false);
            separated.join(2*i,2*i+1);
            if (covered[i]) core.join(u,v); else ++singles;
        }
        b=m-n+1-faces.rank;
        visible=local.count-separated.count-n+1;
        bare=singles-(core.count-g.births()+n)+1;
        assert(0<=bare && bare<=visible && visible<=b);
    }
};

// One wave per part, or one per bare link and a common label for
// *all* covered links. The latter tests for a bare incident side.
struct Waves {
    std::vector<int> label,depth,stamp,q;
    int epoch=0;
    explicit Waves(const Network &g): label(g.births()),depth(g.births()),stamp(g.births()) {}
    int shortest(const Network &g,SnapshotParts &p,int h,bool bare,int cap=8) {
        int first=-2;
        bool mixed=false;
        ++epoch;q.clear();
        g.visit_neighbors(h,[&](int x) {
            int s=bare?(p.open(h,x)?x:-1):p.group(h,x);
            if (first==-2) first=s;
            mixed|=first!=s;
            q.push_back(x);
            stamp[x]=epoch;label[x]=s;depth[x]=1;
        });
        if (!mixed) return -1;
        int best=cap+1;
        for (size_t k=0;k<q.size();++k) {
            int u=q[k];
            // A meeting through depth j has length at least 2j.
            if (2*depth[u]>=best) break;
            g.visit_neighbors(u,[&](int v) {
                if (v==h) return;
                if (stamp[v]!=epoch) {
                    stamp[v]=epoch;
                    depth[v]=1+depth[u];
                    label[v]=label[u];
                    q.push_back(v);
                } else if (label[v]!=label[u]) best=std::min(best,depth[u]+depth[v]+1);
            });
        }
        assert(best>=4);
        return best<=cap?best:0;
    }
};
} // namespace parts
