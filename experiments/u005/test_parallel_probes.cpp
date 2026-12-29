#include "parallel_probes.hpp"
using namespace returns;

int main() {
    int total=0,yes=0,no=0;
    for (int n : {4,63,64,65,129}) {
        Random rng{81,0};
        Network g(Cycle,n);
        Bit a(g,0,1,true);
        Parallel x(g);
        Replay r(g,a,x,0);
        assert(!x.read(0));
        for (int i=0;i<n;++i) {
            Event e=g.split_chosen(i,(i+1)%n,i?n+i-1:n-1,rng);
            x.change(a,e,-1);
            r.change(g,a,x,e,-1);
            a.step(g,e,-1);
            ++total;
        }
        assert(x.read(0)==3);
        for (int i=0;i<n;++i) {
            yes+=x.read(i)==3;
            no+=x.read(i)==0;
        }
    }
    assert(yes>=5 && no>0);
    std::cout<<"splits both neither "<<total<<' '<<yes<<' '<<no<<"\n";
}
