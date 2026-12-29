// U-001g.16. Exact tickets on runs. No population or time rescaling.
#include "network.hpp"
#include <array>
#include <deque>
#include <iostream>
#include <iomanip>
#include <map>
#include <sstream>

using namespace universe;

struct Strip {
    struct Run {
        int side;
        std::vector<int> extras;
    };
    // One ticket per run and one pair of tickets per excess letter.
    std::vector<Run> runs;
    std::deque<int> order;
    std::vector<std::pair<int,int>> excess;
    bool triangle=true;

    int r() const {return int(order.size());}
    int m() const {return int(excess.size());}
    int n() const {return triangle ? 3 : 4+r()+m();}
    int total() const {return triangle ? 3 : 6+r()+2*m();}
    int diameter() const {
        if (triangle) return 1;
        int d[2]={1,1};
        for (int id : order) {
            int side=runs[id].side;
            d[side]=1+std::min(d[0],d[1]);
            if (!runs[id].extras.empty()) d[side]=1+std::min(d[0],d[1]);
        }
        return 1+std::min(d[0],d[1]);
    }

    void add(int id) {
        auto &bag=runs[id].extras;
        bag.push_back(m());
        excess.emplace_back(id,int(bag.size())-1);
    }
    void reduce(int id) {
        auto &bag=runs[id].extras;
        int slot=bag.back();
        auto [other,key]=excess.back();
        runs[other].extras[key]=slot;
        excess[slot]=excess.back();
        excess.pop_back();
        bag.pop_back();
    }
    void insert(int side,bool right) {
        if (r()) {
            int id=right ? order.back() : order.front();
            if (runs[id].side==side) {add(id);return;}
        }
        int id=int(runs.size());
        runs.push_back({side,{}});
        if (right) order.push_back(id); else order.push_front(id);
    }
    void erase(bool right) {
        if (!r()) {triangle=true;return;}
        int id=right ? order.back() : order.front();
        if (!runs[id].extras.empty()) reduce(id);
        else if (right) order.pop_back();
        else order.pop_front();
    }
    void step(int t) {
        assert(0<=t && t<total());
        if (triangle) {triangle=false;return;}
        if (t<4) {insert(t/2,t%2);return;}
        if (t<6) {erase(t%2);return;}
        t-=6;
        if (t<r()) {add(order[t]);return;}
        t-=r();
        int id=excess[t/2].first;
        if (t%2) reduce(id); else add(id);
    }
    std::string word() const {
        std::string w;
        for (int id : order) {
            auto &a=runs[id];
            for (int i=0;i<int(a.extras.size());++i) {
                assert(excess[a.extras[i]]==std::make_pair(id,i));
            }
            w.append(1+a.extras.size(),char('0'+a.side));
        }
        assert(int(w.size())==r()+m());
        return triangle?"T":w;
    }
};

// For distances, explicitly restore the graph of the word.
struct Hops {
    std::vector<std::vector<int>> adj;
    std::vector<int> d,q;
    explicit Hops(const Strip &s) : adj(s.n()),d(s.n()),q(s.n()) {
        auto link=[&](int a,int b){adj[a].push_back(b); adj[b].push_back(a);};
        link(0,1);link(0,2);link(1,2);
        if (!s.triangle) {
            int end[2]={1,2},x=3;
            for (auto c : s.word()) {
                link(x,end[0]);link(x,end[1]);end[c-'0']=x++;
            }
            link(x,end[0]);link(x,end[1]);
        }
        assert(distance(0,s.n()-1)==s.diameter());
    }
    int distance(int a,int b) {
        std::fill(d.begin(),d.end(),-1);
        int front=0,last=1;
        q[0]=a;d[a]=0;
        while (front<last) {
            int v=q[front++];
            for (int x:adj[v]) if (d[x]<0) {
                d[x]=d[v]+1;
                if (x==b) return d[x];
                q[last++]=x;
            }
        }
        throw std::logic_error("disconnected");
    }
};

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
