// U-005b.03. Exactly two outgoing links per live site in the new arm.
#include "../u001/balanced.hpp"
#include "../u001/device_queue.cuh"
#include "../u001/scale_log.cuh"
#include <array>

struct Oriented {
    UniformMoves s;
    std::vector<std::array<int,2>> arrows;
    explicit Oriented(unsigned id) : s(id,Ring,5,true) {
        for (int i=0;i<5;++i) arrows.push_back({(i+1)%5,(i+2)%5});
    }
    bool points(int from,int to) const {
        return arrows[from][0]==to || arrows[from][1]==to;
    }
    void check(int v) const {
        auto row=arrows.at(v);
        assert(row[0]!=row[1]);
        for (int x : row) assert(s.net.linked(v,x) && !points(x,v));
    }
    void replace(int v,int old,int fresh) {
        assert(points(v,old) && !points(v,fresh));
        arrows[v][arrows[v][0]!=old]=fresh;
    }
    void step() {
        int x=-1, y=-1;
        auto e=s.step_if([&](int v, int w, int shared) {
            assert(shared>=0);
            if (!points(w,shared)) return false;
            y=shared;
            s.net.visit_neighbors(w,[&](int u){ if (u!=v && u!=shared) x=u; });
            assert(x>=0 && (points(v,w)!=points(x,w)));
            return true;
        });
        int v=e.v;
        if (e.split) {
            int w=s.net.births()-1;
            assert(w==int(arrows.size()));
            x=e.x;
            y=e.y;
            assert(points(v,x)!=points(x,v));
            int from=points(v,x) ? v : x, to=from==v ? x : v;
            replace(from,to,w);
            arrows.push_back({to,y});
            check(w);
        } else {
            int w=e.x;
            if (points(v,w)) replace(v,w,x);
            else replace(x,w,v);
            arrows[w]={-1,-1};
        }
        check(v); check(x); check(y);
    }
};

void run(unsigned id, int last, const fs::path &dir, Accelerator *gpu, bool directed) {
    Oriented history(id);
    auto &s=history.s;
    auto &g=s.net;
    Log log;
    std::vector<int> marks;
    std::ostringstream rows;
    rows<<"n,m,attempts,splits,merges,fallback,redraws,B,C,active,leaves\n";
    for (int n=initial;n<=last;n=n==initial ? 4096 : n*4) {
        while (g.size()<n && s.attempts<8*last) {
            if (directed) history.step();
            else s.step();
        }
        if (g.size()!=n) throw std::logic_error("arrival cap");
        s.check();
        if (n==initial) marks=g.live_ids();
        int64_t C=0, active=0, leaves=0;
        for (int v : g.live_ids()) {
            leaves+=g.degree(v)==1;
            if (directed) history.check(v);
            g.visit_neighbors(v,[&](int w) {
                if (directed) assert(history.points(v,w)!=history.points(w,v));
                int y=g.inverse_share(v,w);
                if (y>=0) {
                    ++C;
                    active+=!directed || history.points(w,y);
                }
            });
        }
        assert(!directed || !leaves);
        rows<<n<<','<<g.edges()<<','<<s.attempts<<','<<g.splits<<','<<s.merges<<','
            <<g.fallback<<','<<s.redraws<<','<<s.choices.total()<<','<<C<<','<<active
            <<','<<leaves<<'\n';
        observe(log,g,s.attempts,60,0,id,gpu,marks);
    }
    log.save(dir);
    std::ofstream file(dir/"counts.csv");
    file<<rows.str();
    file.close();
    if (!file) throw std::logic_error("cannot save arrow ledger");
}

void trial(unsigned id,int power,const fs::path &path,Accelerator *gpu) {
    run(id,1<<power,path/"plain",gpu,false);
    run(id,1<<power,path/"directed",gpu,true);
}

int main(int argc,char **argv) { return run_queue(argc,argv,trial); }
