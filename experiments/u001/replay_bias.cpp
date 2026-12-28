// Replay all uniform histories in U-001g.09, testing the link deficit
// after every legal action and the degree formula at each saved crossing.
#include "balanced.hpp"
#include <algorithm>
#include <cassert>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <sstream>
#include <vector>

namespace fs = std::filesystem;
using namespace universe;

std::string replay(unsigned id, fs::path folder) {
    UniformMoves s(id);
    auto &g=s.net;
    std::ifstream counts(folder/"uniform"/"counts.csv");
    std::ostringstream out;
    std::string row;
    std::getline(counts,row);
    int completed=0;
    while (std::getline(counts,row)) {
        std::replace(row.begin(),row.end(),',',' ');
        std::istringstream in(row);
        int hit,n,m,t,splits,merges,idle,empty,miss,redraws,fallback;
        int64_t B,C;
        in >> hit >> n >> m >> t >> splits >> merges >> idle >> empty >> miss
           >> redraws >> fallback;
        assert(in);
        if (!hit) break;
        in >> B >> C;
        assert(in);
        while (g.size()<n && s.attempts<t) {
            s.step();
            assert(2*g.size()-g.edges()==2+(g.size()>1)+g.fallback-s.undo_fallback);
        }
        s.check();
        assert(g.size()==n && g.edges()==m && t==s.attempts && splits==g.splits &&
               merges==s.merges && redraws==s.redraws && fallback==g.fallback &&
               !idle && !empty && !miss && s.choices.total()==B);
        int64_t square=0, leaves=0, triangles=0, boundary=0;
        for (int w : g.live_ids()) {
            int k=g.degree(w);
            square+=int64_t(k)*k;
            leaves+=k==1;
            if (k==3) {
                int pairs=0;
                for (int i=0;i<3;i++) for (int j=0;j<i;j++)
                    pairs+=g.linked(g.neighbor(w,i),g.neighbor(w,j));
                triangles+=(pairs==1 || pairs==2);
            }
            if (k==2) g.visit_neighbors(w,[&](int u) { boundary+=g.degree(u)==1; });
        }
        assert(B==square-2*m+leaves && C==2*triangles+boundary);
        assert(B+28*(2*n-m)>=10*C);
        out << id << ',' << n << ',' << m << ',' << t << ',' << g.fallback
            << ',' << s.undo_fallback << ',' << B << ',' << C << ',' << square
            << ',' << leaves << ',' << triangles << ',' << boundary << '\n';
        ++completed;
    }
    assert(completed==6 && g.size()==1048576);
    return out.str();
}

int main(int argc,char **argv) {
    assert(argc==2);
    fs::path root=argv[1];
    std::vector<std::string> rows(128);
    #pragma omp parallel for schedule(dynamic)
    for (int i=0;i<128;++i) {
        unsigned id=576+i;
        rows[i]=replay(id,root/std::to_string(576+i/64*64)/std::to_string(id));
    }
    std::cout<<"id,n,m,t,F,H,B,C,square,leaves,active,fallback_returns\n";
    for (auto &row : rows) std::cout<<row;
}
