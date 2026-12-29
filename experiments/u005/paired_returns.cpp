#include "return_length.hpp"
#include <array>
#include <optional>

using namespace returns;

struct Deadlines {
    int interaction=0,tick=0;
    std::array<int,3> taken{};

    static std::pair<int,int> nominate(const Network &g,int h) {
        int a=g.births(),b=a;
        g.visit_neighbors(h,[&](int v) {
            if (v<a) {b=a;a=v;}
            else b=std::min(b,v);
        });
        return {a==g.births()?-1:a,b==g.births()?-1:b};
    }

    static std::vector<int> contacts(const Network &g,int h) {
        std::vector<int> x;
        g.visit_neighbors(h,[&](int v){x.push_back(v);});
        std::sort(x.begin(),x.end());
        return x;
    }

    void step(const Event &e,int other,int h,std::pair<int,int> watch) {
        interaction+=(e.v==h || e.x==h || e.y==h || (!e.split && other==h) || e.v<0);
        if (e.split && e.y==watch.second && watch.first>=0 &&
            ((e.v==h && e.x==watch.first) || (e.x==h && e.v==watch.first))) ++tick;
    }
};

struct Row {
    int same=0,present=0,count=0,tick=0,steps=0;
    int live=0,a=0,b=0,c=0;
    void record(const Deadlines &w, const Bit &old,const Bit &fresh,const Bit &sum,
                int origin,int t) {
        same=old.home==origin;
        present=1;
        count=w.interaction;
        tick=w.tick;
        steps=t;
        live=int(old.live)+2*int(fresh.live)+4*int(sum.live);
        a=old.read(old.early);
        b=fresh.read(fresh.early);
        c=sum.read(sum.early);
    }
    void write(std::ostream &out) const {
        for (int i : {same,present,count,tick,steps,live,a,b,c}) out<<','<<i;
    }
};

// A linear test over two generator signs cannot be nonzero on
// exactly one of the three nonzero combinations in either channel.
static void check_linear(const Bit &a,const Bit &b,const Bit &c) {
    assert(a.home==b.home && b.home==c.home);
    const int alive=a.live+b.live+c.live;
    assert(alive!=2);
    if (alive!=3) return;
    for (int mask : {1,2}) {
        int n=0;
        for (auto p : {&a,&b,&c}) n+=(p->read(p->early)&mask)!=0;
        assert(n!=1);
    }
}

struct Pair {
    std::array<Row,3> row;
    Length sum;
    int steps=0,merges=0,redraws=0;
    void measure(World w,const Candidate *fresh,int eq,int delay,bool validate) {
        if (!fresh && (!validate || eq<0)) return;
        const int head=w.a.home;
        auto &s=w.s;
        const auto &g=s.net;
        int t=s.attempts,m=s.merges,r=s.redraws;
        w.a.early.reset(g.births(),head);
        Bit b(g,head,fresh?fresh->x:eq,true);
        Bit c=b;
        for (auto k : w.a.ones)
            if (!c.ones.erase(k)) c.ones.insert(k);
        if (fresh) {
            Search search(g);
            sum=search.lifted(g,head,[&](int u,int v){return c.sign(u,v);});
            assert(sum.l==fresh->difference && sum.l>=fresh->fresh.l);
        }
        std::optional<Bit> control;
        if (validate && eq>=0) control.emplace(g,head,eq,true);
        Deadlines d;
        int launch=g.size();
        int target=8*launch;
        assert(launch==delay*w.n);
        while (g.size()<target && s.attempts-w.placed<8*target) {
            const int h=w.a.home;
            auto watch=Deadlines::nominate(g,h);
            std::vector<int> neighbors;
            if (validate) neighbors=Deadlines::contacts(g,h);
            int nc=d.interaction,nt=d.tick;
            Event e=w.step();
            b.step(g,e,w.f.other);
            c.step(g,e,w.f.other);
            d.step(e,w.f.other,h,watch);
            if (validate) {
                auto after=Deadlines::contacts(g,w.a.home);
                assert(d.interaction-nc==(h!=w.a.home || neighbors!=after));
                if (!neighbors.empty()) {
                    assert(watch.first==neighbors[0] &&
                           watch.second==(neighbors.size()>1?neighbors[1]:-1));
                    const bool loss=g.degree(h)>0 && g.degree(watch.first)>0 &&
                                    !g.linked(h,watch.first);
                    bool hit=loss && e.split &&
                        (watch.second<0?g.degree(g.births()-1)==2:g.linked(g.births()-1,watch.second));
                    assert(d.tick-nt==int(hit));
                } else assert(d.tick==nt);
                if (control) {
                    control->step(g,e,w.f.other);
                    assert(control->live==w.a.live && control->home==w.a.home);
                    assert(control->read(control->early)==w.a.read(w.a.early));
                }
            }
            if (fresh) check_linear(w.a,b,c);
            std::array<bool,3> hit={g.size()==4*launch,d.interaction==4,d.tick==1};
            if (fresh) for (int j=0;j<3;++j)
                if (hit[j] && !row[j].present)
                    row[j].record(d,w.a,b,c,head,s.attempts-t);
        }
        if (g.size()!=target) throw std::runtime_error("missed size crossing");
        s.check();
        if (fresh) {
            steps=s.attempts-t;
            merges=s.merges-m;
            redraws=s.redraws-r;
            assert(row[0].present);
        }
    }
};

static std::string run(unsigned id,bool validate) {
    World w(id);
    std::ostringstream out;
    for (int age : {4,16,64}) {
        w.grow(age);
        Census c(w.s.net,w.a,validate,id);
        int eq=-1,count=0;
        std::vector<Candidate> options;
        for (auto x:c.choices) {
            count+=x.fresh.l>0;
            if (x.difference==-1) eq=x.x;
            if (x.fresh.l==c.old.l && x.difference>0) options.push_back(x);
        }
        Random draw{80,id,unsigned(age)};
        const Candidate *pick=options.empty()?nullptr:&options[draw.draw(int(options.size()))];
        Pair p;
        if (pick || (validate && eq>=0)) p.measure(w,pick,eq,age,validate);
        out<<id<<','<<age<<','<<w.n<<','<<w.s.attempts<<','<<w.s.merges<<','<<w.s.redraws
           <<','<<w.s.net.degree(w.a.home)<<','<<c.old.l<<','<<c.old.paths<<','<<count<<','
           <<int(eq>=0)<<','<<options.size()<<','<<(pick?pick->fresh.paths:0)<<','
           <<p.sum.l<<','<<p.sum.paths<<','<<p.steps<<','<<p.merges<<','<<p.redraws;
        for (const auto &row : p.row) row.write(out);
        out<<'\n';
    }
    return out.str();
}

int main(int argc,char **argv) {
    if (argc!=3 && argc!=4) return 2;
    int first=std::stoi(argv[1]),end=std::stoi(argv[2]);
    std::vector<std::string> rows(end-first);
    #pragma omp parallel for schedule(dynamic,4)
    for (int i=first;i<end;++i) rows[i-first]=run(i,argc==4);
    std::cout<<"id,age,size,base,erased,redraws,degree,L,old,finite,eq,options,new,D,diff,steps,losses,retries";
    for (const auto &name : {"size","local","watch"})
        for (const auto &k : {"same","hit","activity","ticks","time","live","a","b","c"})
            std::cout<<','<<name<<'_'<<k;
    std::cout<<'\n';
    for (auto &row : rows) std::cout<<row;
}
