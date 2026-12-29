// U-001g.17. Permanent run IDs label the same actual hubs until an
// end deletion. Reconstruct the site indices of those hubs for BFS.
#include "strip_clock.hpp"

struct Interval {
    std::vector<int> ids;
    int buffer=0;
    bool lost=false;

    void place(const Strip &s,bool alternate) {
        if (s.r()<8) return;
        buffer=alternate ? 12 : s.r()/4;
        ids.assign(s.order.begin()+buffer,s.order.end()-buffer);
        assert(ids.size()>=2);
    }

    void monitor(const Strip &s) {
        if (!ids.empty() && !lost) {
            assert(s.r()>=int(ids.size()));
            lost=s.order.front()==ids.front() || s.order.back()==ids.back();
        }
    }

    std::pair<int,int> read(const Strip &s) const {
        if (ids.empty() || lost) return {-1,-1};
        int end[2]={1,2},x=3;
        std::vector<int> hub(s.runs.size(),-1);
        std::vector<int> d(ids.size(),0);
        for (int i : s.order) {
            int side=s.runs[i].side;
            hub[i]=end[1-side];
            x+=int(s.runs[i].extras.size())+1;
            end[side]=x-1;
        }
        Hops g(s);
        for (size_t q=0;q<ids.size();++q) {
            int i=ids[q];
            assert(hub[i]>=0 && g.adj[hub[i]].size()==4+s.runs[i].extras.size());
            if (q) d[q]=1+d[q-1];
            if (q>=2 && s.runs[ids[q-1]].extras.empty()) d[q]=std::min(d[q],1+d[q-2]);
        }
        int dist=g.distance(hub[ids.front()],hub[ids.back()]);
        assert(d.back()==dist && dist<int(ids.size()) && 2*dist>=int(ids.size())-1);
        return {dist,1+int(s.runs[ids[ids.size()/2]].extras.size())};
    }
};

static std::string run(unsigned id,unsigned alt) {
    std::ostringstream out;
    Random rng{75,id,alt};
    Strip s;
    Interval record;
    if (alt) {
        s.step(0);
        for (int i=0;i<41;++i) s.insert(i%2,true);
    }
    int ticks=0,steps=0;
    const auto schedule=alt ? std::array<int,3>{0,16,64} : std::array<int,3>{32,64,128};
    for (int j : schedule) {
        while (ticks<j && steps<32000000) {
            int t=rng.draw(s.total());
            s.step(t);
            record.monitor(s);
            ++steps;
            ticks+=t==0;
        }
        if (j==schedule.front()) record.place(s,alt);
        auto [dist,k]=record.read(s);
        out<<id<<','<<alt<<','<<j<<','<<ticks<<','<<steps<<','<<s.n()<<','<<s.r()<<','
           <<s.diameter()<<','<<record.buffer<<','<<record.ids.size()<<','<<record.lost
           <<','<<dist<<','<<k<<'\n';
        if (ticks<j) break;
    }
    return out.str();
}

int main(int argc,char **argv) {
    if (argc!=3) return 1;
    int first=std::stoi(argv[1]),end=std::stoi(argv[2]);
    std::cout<<"id,alt,j,ticks,steps,n,r,diameter,buffer,cores,lost,hops,k\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int i=first;i<end;++i) {
        auto a=run(i,0),b=run(i,1);
        #pragma omp ordered
        std::cout<<a<<b<<std::flush;
    }
}
