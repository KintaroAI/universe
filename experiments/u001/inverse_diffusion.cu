// U-001e.06. Share a device between CPU graph histories, one walk batch at a time.
#include "walk.cuh"
#include "balanced.hpp"
#include "device_queue.cuh"

std::mutex walk_batch;

template<class State>
void experiment(State &s, int code, unsigned id, int power, Accelerator &device,
                std::ostream &walks, std::ostream &balls, std::ostream &ledger) {
    const int last=1<<power, cap=8*last, count=1<<23;
    for (int n=65536;n<=last;n*=4) {
        while (s.net.size()<n && s.attempts<cap) s.step();
        if (s.net.size()!=n) throw std::logic_error("arrival cap");
        s.check();
        Snapshot g=s.net.snapshot(0);
        Random rng{7,unsigned(code),id,8,unsigned(n)};
        auto roots=rng.sample(n,256);
        uint64_t seed=(uint64_t(id)<<32) | (uint64_t(code)<<24) | g.size();
        std::lock_guard<std::mutex> lock(walk_batch);
        if (power==16) measure(g,seed,4096,true);
        auto hits=measure(g,seed,count);
        walks<<code<<','<<id<<','<<n<<','<<count;
        for (int x : hits) walks<<','<<x;
        walks<<'\n';
        auto rows=device.run(g,roots);
        for (int i=0;i<256;++i) {
            int *row=rows.data()+i*width(256);
            if (row[256]<0 || row[i]) throw std::logic_error("distance record");
            balls<<code<<','<<id<<','<<n<<','<<s.attempts<<','<<roots[i]
                 <<','<<std::accumulate(row,row+256,int64_t(0));
            for (int j=256;j<width(256);++j) balls<<','<<row[j];
            balls<<'\n';
        }
        int redraws=0;
        if constexpr(std::is_same_v<State,UniformMoves>) redraws=s.redraws;
        ledger<<code<<','<<id<<','<<n<<','<<s.attempts<<','<<s.net.splits<<','
              <<s.merges<<','<<redraws<<'\n';
    }
}

void trial(unsigned id, int power, const fs::path &dir, Accelerator *gpu) {
    if (!gpu || (power!=16 && power!=20)) throw std::logic_error("need GPU and power 16 or 20");
    cudaDeviceProp info{};
    checked(cudaGetDeviceProperties(&info,0));
    std::ofstream device(dir/"device.txt"), walks(dir/"walks.csv"), balls(dir/"balls.csv"),
                  ledger(dir/"ledger.csv");
    device<<info.name<<'\n';
    ledger<<"arm,id,n,attempts,splits,merges,redraws\n";
    walks<<"kind,id,size,walks";
    for (int j=0;j<columns;++j) walks<<",t"<<(1<<j);
    walks<<'\n';
    balls<<"p,id,size,attempts,root,sum,ecc";
    for (int j=0;j<ball_columns;++j) balls<<",B"<<(1<<j);
    balls<<'\n';
    auto run=[&](auto &s, int code){experiment(s,code,id,power,*gpu,walks,balls,ledger);};
    { Process s(Arm::Inverse,id); run(s,61); }
    { Matched s(id); run(s,62); }
    { UniformMoves s(id); run(s,63); }
    { UniformMoves s(id,Ring,5,true); run(s,64); }
    device.close(); walks.close(); balls.close(); ledger.close();
    if (!device || !walks || !balls || !ledger) throw std::runtime_error("cannot save records");
}

int main(int argc, char **argv) {
    if (argc==2 && std::string(argv[1])=="controls") {
        std::cout<<"kind,id,size,walks";
        for (int j=0;j<columns;++j) std::cout<<",t"<<(1<<j);
        std::cout<<'\n';
        controls(1<<22,500);
        return 0;
    }
    return run_queue(argc,argv,trial);
}
