// U-001e.05. One independent lazy walk per GPU thread on a frozen graph.
#include "walk.cuh"

void experiment(unsigned id, unsigned p, std::ostream &balls) {
    Network net(Path, 1);
    Random events{7, p, id, 0}, sites{7, p, id, Both+1};
    int last = p == 95 ? 1<<22 : 1<<20;
    int steps = 0;
    Accelerator gpu;
    for (int n = 65536; n <= last; n *= 4) {
        while (net.size() < n && steps < 4*last) {
            bool split = unsigned(events.draw(100)) < p;
            if (net.edges()) net.update(Both, split, sites);
            else if (split) net.split_singleton();
            ++steps;
        }
        if (net.size() < n) throw std::runtime_error("missed target");
        Snapshot g = net.snapshot(0);
        record(g, p, id, n == (1<<22) ? 1<<25 : 1<<23);
        Random probes{7, p, id, 8, unsigned(n)};
        auto roots = probes.sample(n, 256);
        auto rows = gpu.run(g, roots);
        for (int i=0; i<256; ++i) {
            int *row = rows.data() + i * width(256);
            if (row[256] < 0 || row[i]) throw std::runtime_error("invalid search");
            balls << p << ',' << id << ',' << n << ',' << steps << ',' << roots[i]
                  << ',' << std::accumulate(row, row+256, int64_t(0));
            for (int j=256; j<width(256); ++j) balls << ',' << row[j];
            balls << '\n';
        }
        balls.flush();
        if (!balls) throw std::runtime_error("ball output failed");
    }
}

int main(int argc, char **argv) {
    bool check = argc == 4 && std::string(argv[1]) == "controls";
    if (!check && (argc != 6 || std::string(argv[1]) != "graphs")) {
        std::cerr << "usage: diffusion controls LOG2_WALKS ID | graphs FIRST END STRIDE BALLS\n";
        return 2;
    }
    std::cout << "kind,id,size,walks";
    for (int j = 0; j < columns; ++j) std::cout << ",t" << (1<<j);
    std::cout << '\n';
    if (check) {
        int power = std::stoi(argv[2]);
        if (power < 7 || power > 28) return 2;
        controls(1<<power, std::stoul(argv[3]));
    } else {
        unsigned first=std::stoul(argv[2]), end=std::stoul(argv[3]), stride=std::stoul(argv[4]);
        if (!stride || first>=end) return 2;
        std::ofstream balls(argv[5]);
        balls << "p,id,size,attempts,root,sum,ecc";
        for (int j=0; j<ball_columns; ++j) balls << ",B" << (1<<j);
        balls << '\n';
        for (unsigned id=first; id<end; id+=stride)
            for (unsigned p : {80u, 95u, 100u})
                experiment(id, p, balls);
    }
    if (!std::cout) return 1;
}
