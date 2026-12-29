#include "flux.hpp"
#include <iostream>

using namespace flux;

Snapshot snapshot(int n, const std::vector<Link> &links) {
    Snapshot g;
    std::vector<std::vector<int>> adj(n);
    for (auto [u,v] : links) { adj[u].push_back(v); adj[v].push_back(u); }
    for (auto &row : adj) {
        g.offsets.push_back(int(g.neighbors.size()));
        g.neighbors.insert(g.neighbors.end(),row.begin(),row.end());
    }
    g.offsets.push_back(int(g.neighbors.size()));
    return g;
}

// Enumerate orientations, pruning after the third outgoing edge.
bool orient(const std::vector<Link> &links, std::vector<int> &sent, size_t i=0) {
    if (i==links.size()) return true;
    auto [u,v]=links[i];
    for (int x : {u,v}) {
        if (sent[x]>=2) continue;
        ++sent[x];
        if (orient(links,sent,i+1)) return true;
        --sent[x];
    }
    return false;
}

void exhaust(int n) {
    std::vector<Link> possible;
    for (int u=0;u<n;++u) for (int v=u+1;v<n;++v) possible.emplace_back(u,v);
    int tested=0, oriented=0, zero=0, cuts=0;
    for (unsigned mask=0;mask<(1u<<possible.size());++mask) {
        if (__builtin_popcount(mask)!=2*n) continue;
        std::vector<Link> links;
        for (size_t i=0;i<possible.size();++i) if (mask>>i&1) links.push_back(possible[i]);
        auto g=snapshot(n,links);
        bool connected=true;
        int p=0,q=1;
        for (int set=1;set<(1<<n)-1;++set) {
            int boundary=0, charge=0;
            for (auto [u,v] : links) boundary+=((set>>u)^(set>>v))&1;
            if (!boundary) { connected=false; break; }
            for (int v=0;v<n;++v) if (set>>v&1) charge+=4-g.degree(v);
            if (charge*q>boundary*p) { p=charge; q=boundary; }
        }
        if (!connected) continue;
        auto w=solve(g);
        assert(w.p*q==w.q*p);
        std::vector<int> out(n);
        bool ok=orient(links,out);
        assert(ok==(w.p<=w.q));
        ++tested;
        cuts+=(1<<n)-2;
        oriented+=ok;
        zero+=w.p==0;
    }
    std::cout<<"n, graphs, cuts, orientable, zero "<<n<<' '<<tested<<' '<<cuts<<' '
             <<oriented<<' '<<zero<<'\n';
}

// A neutral dense core attached to a cycle by a single link.
void narrow(int length) {
    int r=length+5;
    std::vector<Link> links;
    auto cycle=[&](int base,int size) {
        for (int i=0;i<size;++i) links.emplace_back(base+i,base+(i+1)%size);
    };
    cycle(0,r);
    for (int gap=2;gap<r && int(links.size())<2*r+length-1;++gap)
        for (int i=0;i+gap<r && int(links.size())<2*r+length-1;++i)
            links.emplace_back(i,i+gap);
    cycle(r,length);
    links.emplace_back(0,r);
    Snapshot g=snapshot(r+length,links);
    for (int v=0;v<g.size();++v) assert(g.degree(v)>=2);
    auto w=solve(g);
    assert(w.p>=w.q*(2*length-1));
    std::cout<<"cycle, required capacity "<<length<<' '<<w.p<<'/'<<w.q<<'\n';
}

void one_step() {
    std::vector<Link> links;
    for (int u=0;u<6;++u) for (int v=u+1;v<6;++v) {
        if ((u==1 && v==2) || (u==3 && v==4) || (u==0 && v==5)) continue;
        links.emplace_back(u,v);
    }
    links.emplace_back(0,6);
    links.emplace_back(0,5);
    auto before=solve(snapshot(7,links));
    // Split at 0. Transfer 5 and share 6, creating site 7.
    links.pop_back();
    for (int v : {0,5,6}) links.emplace_back(v,7);
    auto after=solve(snapshot(8,links));
    std::vector<int> sent(8);
    assert(orient(links,sent) && after.p<=after.q && before.p==3*before.q);
    std::cout<<"inverse capacity "<<after.p<<'/'<<after.q<<" -> "<<before.p<<'/'<<before.q<<'\n';
}

int main() {
    one_step();
    for (int n=5;n<=7;++n) exhaust(n);
    for (int k : {3,8,32,128}) narrow(k);
}
