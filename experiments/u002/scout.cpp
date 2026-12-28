#include "matches.hpp"
#include <iostream>
using namespace patterns;

int main() {
    std::cout << "id,n,isolated,supported,other,sampled\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (unsigned id=0; id<64; ++id) {
        World graph(id);
        std::vector<Sample> samples;
        for (int n : {2048,8192,32768}) {
            graph.grow(n);
            samples.push_back(select_pairs(graph.net, id, n/256));
        }
        #pragma omp ordered
        {
            int n=2048;
            for (const auto &s : samples) {
                std::cout << id << ',' << n << ',' << s.isolated << ',' << s.supported
                          << ',' << s.other << ',' << s.pairs.size() << '\n';
                n *= 4;
            }
        }
    }
}
