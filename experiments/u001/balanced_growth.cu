// U-001g.09. Compare two measures with detailed balance and the fair baseline.
#include "growth.cuh"

void trial(unsigned id, int power, const fs::path &path, Accelerator *gpu) {
    int last=1<<power;
    {
        Process s(Arm::Inverse,id);
        run(s,"inverse",id,last,path,gpu);
    }
    {
        Matched s(id);
        run(s,"matched",id,last,path,gpu);
    }
    {
        UniformMoves s(id);
        run(s,"uniform",id,last,path,gpu);
    }
}

int main(int argc, char **argv) {
    return run_queue(argc,argv,trial);
}
