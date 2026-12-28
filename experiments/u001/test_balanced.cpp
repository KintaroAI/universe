#include "balanced.hpp"
#include <iostream>

using namespace universe;

int main() {
    int steps=0, tickets=0, directions=0, mergers=0, pair_returns=0;
    for (int id=4000;id<4128;++id) {
        UniformMoves s(id);
        Matched paired(id);
        while (s.net.size()<64 && s.attempts<1000) {
            s.step();
            paired.step();
            s.check();
            paired.check();
            ++steps;
            pair_returns+=s.net.size()==1;
            mergers+=s.merges>0;
            int64_t ticket=0;
            for (int v : s.net.live_ids()) {
                std::vector<int> row;
                s.net.visit_neighbors(v,[&](int x) { row.push_back(x); });
                int k=int(row.size());
                for (int x : row) {
                    int common=0, shared=-1;
                    for (int y : row) {
                        if (x!=y && s.net.linked(y,x)) { ++common; shared=y; }
                        if (x!=y || k==1) {
                            assert(s.choices.parent(ticket++)==v);
                            ++tickets;
                        }
                    }
                    int inverse=s.net.inverse_share(v,x);
                    if (inverse>=0) {
                        assert(common==1 && shared==inverse);
                        // Every possible matched-neighbor slot at the survivor.
                        int accepted=0;
                        for (int i=0;i<k-1;++i)
                            accepted+=((row[i]==x ? row.back() : row[i])==inverse);
                        assert(accepted==1);
                    } else if (inverse==-1) assert(k==1);
                    ++directions;
                }
            }
            assert(ticket==s.choices.total());
        }
    }
    assert(pair_returns && mergers);
    // Stress sparse rows and totals larger than a signed 32-bit count.
    Choices big;
    for (int v=0;v<257;++v) big.update(v,v==128 ? 100000 : 0);
    assert(big.total()==9999900000LL && big.parent(big.total()-1)==128);
    big.update(128,0);
    big.update(256,3);
    assert(big.total()==6 && big.parent(0)==256);
    std::cout << steps << " states, " << tickets << " split tickets, " << directions
              << " directions, " << pair_returns << " returns to one\n";
}
