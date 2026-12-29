#include "return_length.hpp"
using namespace returns;

static std::string survey(unsigned id,bool check) {
    World w(id);
    std::ostringstream out;
    for (int age : {4,16,64}) {
        w.grow(age);
        const Network &g=w.s.net;
        Census c(g,w.a,check,id);
        out<<id<<','<<age<<','<<w.n<<','<<w.placed<<','<<w.s.attempts<<','<<w.s.merges<<','
           <<w.s.redraws<<','<<g.degree(w.a.home)<<','<<c.old.l<<','<<c.old.paths<<',';
        for (auto x:c.choices)
            out<<x.x<<':'<<x.fresh.l<<':'<<x.fresh.paths<<':'<<x.difference<<' ';
        out<<'\n';
    }
    return out.str();
}

int main(int argc,char **argv) {
    if (argc!=3 && argc!=4) return 2;
    int first=std::stoi(argv[1]),end=std::stoi(argv[2]);
    std::vector<std::string> rows(end-first);
    #pragma omp parallel for schedule(dynamic)
    for (int id=first;id<end;++id) rows[id-first]=survey(id,argc==4);
    std::cout<<"id,age,size,start,steps,merges,redraws,degree,length,ways,choices\n";
    for (const auto &row : rows) std::cout<<row;
}
