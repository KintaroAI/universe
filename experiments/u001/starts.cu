// U-001g.11. Supply the graph at 127, preserving the same sampler.
#include "growth.cuh"

void trial(unsigned id, int power, const fs::path &path, Accelerator *gpu) {
    for (auto shape : {Path,Tree,Cycle,Star,Ring}) {
        UniformMoves s(id,shape,initial);
        run(s,name(shape),id,1<<power,path,gpu);
    }
}

int main(int argc, char **argv) { return run_queue(argc,argv,trial); }
