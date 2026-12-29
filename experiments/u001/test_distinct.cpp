// Compare the sampler's local decisions with grouped labeled adjacencies.
#include "distinct.hpp"
#include <iostream>
#include <map>
#include <set>

using namespace universe;
using Link = std::pair<int,int>;
using Links = std::set<Link>;

Link edge(int v,int u) { return std::minmax(v,u); }

Links links(const Network &g) {
    Links a;
    for (int v : g.live_ids())
        g.visit_neighbors(v,[&](int u){a.insert(edge(v,u));});
    assert(int(a.size())==g.edges());
    return a;
}

void judge(const std::vector<bool> &row) {
    assert(row.size()==1 || row.size()==2);
    for (bool duplicate : row) assert(duplicate==(row.size()==2));
}

struct Check {
    std::map<Links,std::vector<bool>> up;
    std::map<std::pair<int,Links>,std::vector<bool>> down;

    explicit Check(const Network &g) {
        const Links a=links(g);
        const int w=g.births();
        if (g.size()==1) {
            auto b=a;
            b.insert(edge(g.live_ids().front(),w));
            up[b].push_back(false);
        }
        for (int v : g.live_ids()) g.visit_neighbors(v,[&](int x) {
            auto split=[&](int y) {
                auto b=a;
                b.erase(edge(v,x));
                b.insert(edge(v,w));
                b.insert(edge(x,w));
                if (y>=0) b.insert(edge(y,w));
                up[b].push_back(double_birth(g,v,x,y));
            };
            if (g.degree(v)==1) split(-1);
            else g.visit_neighbors(v,[&](int y){if (x!=y) split(y);});
            int y=g.inverse_share(v,x);
            if (y==-2) return;
            auto b=a;
            g.visit_neighbors(x,[&](int u){
                b.erase(edge(x,u));
                if (u!=v) b.insert(edge(v,u));
            });
            down[{x,b}].push_back(double_death(g,v,x,y));
        });
        DistinctCensus c(g);
        assert(int64_t(up.size())==c.b && int64_t(down.size())==c.c);
        int b=0,d=0;
        for (const auto &p : up) {judge(p.second); b+=p.second.size();}
        for (const auto &p : down) {judge(p.second); d+=p.second.size();}
        assert(b==c.B && d==c.C);
    }
};

int main() {
    int states=0, births=0, deaths=0, repeats=0, twin_b=0, twin_c=0;
    for (int id=18100;id<18132;++id) {
        UniformMoves s(id);
        DistinctFilter f(id);
        while (s.net.size()<22 && s.attempts<4096) {
            Check control(s.net);
            ++states;
            births+=control.up.size();
            deaths+=control.down.size();
            auto e=f.step(s);
            s.check();
            auto output=links(s.net);
            if (e.split) assert(control.up.count(output));
            else assert(control.down.count({e.x,output}));
            repeats+=s.net.size()==1;
        }
        assert(s.net.size()==22);
        twin_b+=f.doubled_births;
        twin_c+=f.doubled_deaths;
    }
    assert(repeats && twin_b && twin_c);
    std::cout<<states<<" states, "<<births<<" births, "<<deaths<<" deaths, "
             <<repeats<<" returns, "<<twin_b<<" and "<<twin_c<<" accepted doubles\n";
}
