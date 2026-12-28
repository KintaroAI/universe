// U-001g.04 and independent cohorts. Growth is on CPU, measurements can use CUDA.
#include "fair.hpp"
#include "scale_log.cuh"
#include "device_queue.cuh"

void ledger(std::ostream &out, const char *kind, const Process &s) {
    s.check();
    out << kind << ',' << s.net.size() << ',' << s.net.edges() << ',' << s.attempts
        << ',' << s.net.splits << ',' << s.merges << ',' << s.rejected << ','
        << s.empty << ',' << s.returns << ',' << s.net.fallback << '\n';
}

void run(Arm arm, unsigned id, int last, const fs::path &dir, Accelerator *gpu) {
    Log log;
    std::ostringstream counts;
    counts << "kind,n,m,attempts,splits,merges,rejected,empty,returns,fallback\n";
    Process s(arm, id);
    std::vector<int> marks;
    int target = initial;
    while (s.attempts < 8*last && s.net.size() < last) {
        s.step();
        if (s.net.size() != target) continue;
        if (target == initial) marks = s.net.live_ids();
        ledger(counts, "hit", s);
        observe(log, s.net, s.attempts, 60, 0, id, gpu, marks);
        target = target == initial ? 4096 : 4*target;
    }
    ledger(counts, "stop", s);

    // Fixed-time replay includes histories that never reach a size target.
    Process replay(arm, id);
    while (replay.attempts < 16384) replay.step();
    ledger(counts, "fixed", replay);
    auto out = dir/name(arm);
    log.save(out);
    std::ofstream file(out/"counts.csv");
    file << counts.str();
    file.close();
    if (!file) throw std::runtime_error("ledger write failed");
}

int main(int argc, char **argv) {
    return run_queue(argc, argv, [](unsigned id, int power, const fs::path &path, Accelerator *gpu) {
        for (Arm arm : {Arm::Inverse, Arm::Unrestricted, Arm::Reference}) {
            if (power > 16 && arm == Arm::Unrestricted) continue;
            run(arm, id, 1 << power, path, gpu);
        }
    });
}
