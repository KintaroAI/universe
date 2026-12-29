// U-005a.12. Passive transmissions on actual changes only.
// Preserve completed and censored exchanges for each initial distance.
#include "exchange.hpp"

std::string trial(unsigned id, int horizon, bool audit) {
    Process s(Arm::Inverse,id,64);
    return exchange_test<false>(s,id,horizon,audit);
}

int main(int argc, char **argv) {
    bool audit=argc==5 && std::string(argv[4])=="audit";
    if (argc!=4+audit) {
        std::cerr << "usage: fair_echo FIRST COUNT HORIZON [audit]\n";
        return 2;
    }
    int first=std::stoi(argv[1]), count=std::stoi(argv[2]), horizon=std::stoi(argv[3]);
    if (first<0 || count<=0 || (horizon!=3 && horizon!=5)) return 2;
    std::vector<std::string> records(count);
    #pragma omp parallel for schedule(dynamic)
    for (int i=0;i<count;++i) records[i]=trial(first+i,horizon,audit);
    std::cout << "id,d,eligible,prep,attempts,accepted,H,cap,received,end,K,A,joined,merge\n";
    for (const auto &record : records) std::cout << record;
}
