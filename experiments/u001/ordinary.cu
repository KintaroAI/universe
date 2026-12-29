#include "growth.cuh"

// U-001g.13. The full reference retains both fallback directions.
void trial(unsigned id, int power, const fs::path &path, Accelerator *gpu) {
    auto measure=[&](const char *label, Shape shape, int n, bool shared) {
        UniformMoves s(id,shape,n,shared);
        std::ofstream file(path/(std::string(label)+"-leaves.csv"));
        file << "n,leaves\n";
        run(s,label,id,1<<power,path,gpu,&file);
        file.close();
        if (!file) throw std::logic_error("leaf log");
    };
    measure("full",Path,3,false);
    measure("path",Path,3,true);
    measure("triangle",Cycle,3,true);
    measure("neutral",Ring,5,true);
}

int main(int argc, char **argv) { return run_queue(argc,argv,trial); }
