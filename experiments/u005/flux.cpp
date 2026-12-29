#include "flux.hpp"
#include "pure.hpp"
#include <iostream>
#include <sstream>

using namespace flux;

// Pure and mixed snapshots use the same choice index.

std::string test(int id, int last) {
    std::ostringstream rows;
    for (int pure=0;pure<=1;++pure) {
        UniformMoves s(id,Ring,5,true);
        for (int n=127;n<=last;n=n==127 ? 4096 : 4*n) {
            while (s.net.size()<n && s.attempts<8*last) {
                if (pure) grow_only(s);
                else s.step();
            }
            if (s.net.size()!=n) throw std::logic_error("arrival cap");
            s.check();
            auto g=s.net.snapshot(0);
            int leaves=0;
            for (int v=0;v<n;++v) leaves+=g.degree(v)==1;
            auto w=solve(g);
            assert(!pure || (w.p<=w.q && !leaves));
            assert(!leaves || w.p>=3*w.q);
            rows<<id<<','<<pure<<','<<n<<','<<s.attempts<<','<<s.merges<<','<<s.redraws
                <<','<<leaves<<','<<w.p<<','<<w.q<<','<<w.cut_size<<','<<w.boundary
                <<','<<w.iterations<<'\n';
        }
    }
    return rows.str();
}

int main(int argc,char **argv) {
    if (argc!=4) return 2;
    int first=std::stoi(argv[1]), end=std::stoi(argv[2]), power=std::stoi(argv[3]);
    if (first<0 || end<=first || power<12 || power>20 || power%2) return 2;
    std::cout<<"id,pure,n,t,merges,redraws,leaves,p,q,sites,boundary,iterations\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int id=first;id<end;++id) {
        auto rows=test(id,1<<power);
        #pragma omp ordered
        std::cout<<rows<<std::flush;
    }
}
