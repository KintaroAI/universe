// U-005a.15. Count pairs within each strongly connected component.
// DFS uses explicit stacks so that long paths cannot exhaust recursion.
#include "orientation.hpp"
#include <iostream>
#include <sstream>

using namespace universe;
using Int=int64_t;

void inspect(const Oriented &state,const std::vector<int> &ids,const std::vector<int> &label) {
    const auto &g=state.s.net;
    std::vector<std::vector<char>> reach(g.births(),std::vector<char>(g.births(),false));
    for (int i : ids) {
        std::vector<int> queue{i};
        reach[i][i]=true;
        for (size_t j=0;j<queue.size();++j) {
            int v=queue[j];
            g.visit_neighbors(v,[&](int x) {
                if (state.points(v,x) && !reach[i][x]) {
                    reach[i][x]=true;
                    queue.push_back(x);
                }
            });
        }
    }
    for (int i : ids) for (int j : ids)
        assert((label[i]==label[j])==(reach[i][j] && reach[j][i]));
}

void count(std::ostream &out,const Oriented &state,int id,bool pure) {
    auto &s=state.s;
    auto &g=s.net;
    s.check();
    auto ids=g.live_ids();
    int n=g.size(), zero=0;
    std::vector<char> seen(g.births(),0);
    std::vector<int> order,stack;
    for (int i : ids) {
        state.check(i);
        zero+=g.degree(i)==2;
        if (seen[i]) continue;
        stack.push_back(i);
        while (!stack.empty()) {
            int v=stack.back();
            if (seen[v]==2) {
                stack.pop_back();
                order.push_back(v);
                continue;
            }
            int u=state.arrows[v][seen[v]++];
            if (!seen[u] && u!=v) stack.push_back(u);
        }
    }
    assert(int(order.size())==n);
    int biggest=0, components=0;
    Int pairs=0;
    std::vector<int> label(g.births(),-1);
    for (auto it=order.rbegin();it!=order.rend();++it) {
        int root=*it;
        if (label[root]!=-1) continue;
        int size=0;
        stack.push_back(root);
        label[root]=components;
        while (!stack.empty()) {
            int v=stack.back();
            stack.pop_back();
            ++size;
            g.visit_neighbors(v,[&](int u) {
                if (state.points(u,v) && label[u]==-1) {
                    label[u]=components;
                    stack.push_back(u);
                }
            });
        }
        assert(g.degree(root)!=2 || size==1);
        ++components;
        biggest=std::max(biggest,size);
        pairs+=Int(size)*(size-1);
    }
    if (n==127) inspect(state,ids,label);
    assert(pairs<=Int(n-zero)*(n-zero-1));
    assert(!pure || (biggest==n && !zero));
    out<<id<<','<<pure<<','<<n<<','<<s.attempts<<','<<s.merges<<','<<s.redraws
       <<','<<zero<<','<<components<<','<<biggest<<','<<pairs<<'\n';
}

std::string simulate(unsigned id, int last) {
    std::ostringstream rows;
    for (bool pure : {false,true}) {
        Oriented state(id);
        for (int n=127;n<=last;n=n==127 ? 4096 : 4*n) {
            auto &s=state.s;
            while (s.net.size()<n && s.attempts<8*last) state.step(pure);
            if (s.net.size()!=n) throw std::logic_error("arrival cap");
            count(rows,state,id,pure);
        }
    }
    return rows.str();
}

int main(int argc,char **argv) {
    if (argc!=4) return 2;
    int first=std::stoi(argv[1]), end=std::stoi(argv[2]), power=std::stoi(argv[3]);
    if (first<0 || end<=first || power<12 || power>20 || power%2) return 2;
    std::cout<<"id,pure,n,t,merges,redraws,zero,components,largest,pairs\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int i=first;i<end;++i) {
        auto record=simulate(i,1<<power);
        #pragma omp ordered
        std::cout<<record<<std::flush;
    }
}
