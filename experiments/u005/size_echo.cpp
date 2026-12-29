#include "exchange.hpp"

std::string trial(int arm, int id, int horizon, bool audit) {
    auto run=[&](auto &s){return exchange_test<true>(s,id,horizon,audit);};
    if (arm==61) { Process s(Arm::Inverse,id); return run(s); }
    if (arm==62) { Matched s(id); return run(s); }
    if (arm==63) { UniformMoves s(id); return run(s); }
    if (arm==64) { UniformMoves s(id,Ring,5,true); return run(s); }
    throw std::logic_error("unknown arm");
}

int main(int argc,char **argv) {
    bool audit=argc==6 && std::string(argv[5])=="audit";
    if (argc!=5+audit) {
        std::cerr<<"usage: size_echo ARM FIRST COUNT POPULATION [audit]\n";
        return 2;
    }
    int arm=std::stoi(argv[1]), first=std::stoi(argv[2]), count=std::stoi(argv[3]),
        horizon=std::stoi(argv[4]);
    if (first<0 || count<1 || (horizon!=16384 && horizon!=65536)) return 2;
    std::vector<std::string> records(count);
    #pragma omp parallel for schedule(dynamic)
    for (int i=0;i<count;++i) records[i]=trial(arm,first+i,horizon,audit);
    std::cout<<"id,d,eligible,prep,attempts,accepted,H,cap,received,end,K,A,joined,merge,W,redraws\n";
    for (auto &row : records) std::cout<<row;
}
