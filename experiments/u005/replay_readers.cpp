// U-005a.26. Replay single sources without bit packing or CUDA.
// Input lines: world root expected_length expected_count expected_receipt.
#include "return_length.hpp"

int main() {
    unsigned id;
    int h,l,read,positive=0,zero=0;
    returns::Count count;
    while (std::cin>>id>>h>>l>>count>>read) {
        returns::World w(id);
        w.grow(256);
        const auto &g=w.s.net;
        assert(w.a.live && g.degree(h)>0);
        // Change coordinates at the launch and erase all earlier arrivals.
        Random rng{82,id,unsigned(h)};
        std::vector<bool> flip(g.births());
        for (auto u:g.live_ids()) flip[u]=rng.draw(2);
        for (int i=0;i<g.edges();++i) {
            auto [x,y]=g.direction(i,false);
            w.a.put(x,y,w.a.sign(x,y)^flip[x]^flip[y]);
        }
        returns::Search search(g);
        auto shortest=search.lifted(g,h,[&](int u,int v){return w.a.sign(u,v);});
        assert(shortest.l==l && shortest.paths==count);
        w.a.home=h;
        w.a.early.reset(g.births(),h);
        w.grow(1024);
        assert(w.a.live && w.a.read(w.a.early)==read);
        positive+=read>0;
        zero+=!read;
    }
    if (!std::cin.eof() || !positive || !zero) return 2;
    std::cout<<"replayed at 256 "<<positive<<" receipts, "<<zero<<" misses\n";
}
