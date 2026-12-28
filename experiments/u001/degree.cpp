// U-001e.04. Test the pure-split limit on the actual network model.
#include "network.hpp"
#include <array>
#include <iostream>
#include <sstream>

using namespace universe;

std::string run(unsigned n, unsigned id) {
    Random sites{unsigned(Cycle), n, 100, id, Both+1};
    Network net(Cycle, n);
    std::ostringstream rows;
    int steps = 0;
    for (int horizon : {4096, 65536, 262144}) {
        while (steps < horizon) {
            net.update(Both, true, sites);
            ++steps;
        }
        assert(net.edges() == int(n)+2*steps && net.fallback == 0);
        std::array<int,11> hist{};
        for (int v = 0; v < net.size(); ++v) {
            int k = net.degree(v);
            assert(k >= 2);
            if (k <= 10) ++hist[k];
        }
        rows << n << ',' << id << ',' << steps << ',' << net.degree(0);
        for (int k = 2; k <= 10; ++k) rows << ',' << hist[k];
        rows << '\n';
    }
    return rows.str();
}

int main(int argc, char **argv) {
    if (argc != 2) {
        std::cerr << "usage: degree FIRST_ID\n";
        return 2;
    }
    int first = std::stoi(argv[1]);
    std::vector<std::string> rows(256);
    #pragma omp parallel for schedule(dynamic)
    for (int i = 0; i < 256; ++i) rows[i] = run(3+i%2, first+i/2);
    std::cout << "n,id,t,degree,k2,k3,k4,k5,k6,k7,k8,k9,k10\n";
    for (const auto &row : rows) std::cout << row;
}
