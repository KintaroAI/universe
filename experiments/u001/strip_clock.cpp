#include "strip_clock.hpp"

static void test() {
    int edges=0;
    for (int mask=1;mask<(1<<10);++mask) {
        Strip s;
        s.step(0);
        std::string w;
        for (int i=mask;i>1;i/=2) {
            s.insert(i%2,true);
            w+=char('0'+i%2);
        }
        std::map<std::string,int> want,seen;
        for (auto side : {'0','1'}) {++want[side+w];++want[w+side];}
        if (w.empty()) want["T"]=2;
        else {
            ++want[w.substr(1)];
            ++want[w.substr(0,w.size()-1)];
            for (size_t i=0;i<w.size();++i) {
                ++want[w.substr(0,i)+w[i]+w.substr(i)];
                if (i && w[i-1]==w[i]) ++want[w.substr(0,i)+w.substr(i+1)];
            }
        }
        assert(s.word()==w);
        for (int t=0;t<s.total();++t) {
            auto copy=s;
            copy.step(t);
            ++seen[copy.word()];
            Hops check(copy);
            ++edges;
        }
        assert(seen==want);
    }
    std::cout<<"1023 words, "<<edges<<" tickets\n";
}

static std::string run(unsigned id) {
    Random draw{72,id,0};
    Strip s;
    int x=0,y=0,t=0,returns=0;
    double exposure=0;
    std::ostringstream out;
    for (unsigned j : {1u,4u,16u,32u,64u,128u}) {
        while (x<int(j) && t<32000000) {
            auto z=s.total();
            int ticket=draw.draw(z);
            exposure+=1.0/z;
            s.step(ticket);
            x+=ticket==0;
            y+=ticket==1;
            returns+=s.triangle;
            ++t;
        }
        Hops graph(s);
        Random pairs{72,id,4,j};
        int hops=0;
        for (int i=0;i<16;++i) {
            int a=pairs.draw(s.n()), b=pairs.draw(s.n()-1);
            hops+=graph.distance(a,b+(b>=a));
        }
        out<<id<<','<<j<<','<<x<<','<<y<<','<<std::setprecision(15)<<exposure<<','
           <<t<<','<<s.n()<<','<<s.r()<<','<<s.diameter()<<','<<hops<<','<<returns<<'\n';
        if (x<int(j)) break;
    }
    return out.str();
}

int main(int argc,char **argv) {
    if (argc==1) {test();return 0;}
    if (argc!=3) return 1;
    int start=std::stoi(argv[1]),end=std::stoi(argv[2]);
    std::cout<<"id,j,x,y,I,t,n,r,D,hops,returns\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int i=start;i<end;++i) {
        auto output=run(i);
        #pragma omp ordered
        std::cout<<output<<std::flush;
    }
}
