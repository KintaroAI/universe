// A and B each observe a contact outside their shared return channel.
#include "../u001/network.hpp"
#include <iostream>
#include <sstream>

using namespace universe;

int exterior(const Network &net, int v, int excluded, Random &draw) {
    assert(net.linked(v,excluded) && net.degree(v)>=2);
    int w;
    do { w=net.neighbor(v,draw.draw(net.degree(v))); } while (w==excluded);
    return w;
}

bool chosen(Event e, int v, int x) {
    return (e.v==v && e.x==x) || (e.v==x && e.x==v);
}

struct Fixture {
    bool mobile;
    int a,b,left,right,ticks_a=0,ticks_b=0,moves=0,stop=0;
    Random clock_a, clock_b;

    Fixture(const Network &net, unsigned id, int parent, bool move)
        : mobile(move),a(parent),b(net.births()-1),clock_a{57,id,8},clock_b{57,id,9} {
        left=exterior(net,a,b,clock_a);
        right=exterior(net,b,a,clock_b);
    }

    void observe(const Network &net, Event e, int time) {
        if (stop) return;
        bool end=chosen(e,a,b), u=chosen(e,a,left), v=chosen(e,b,right);
        assert(int(end)+u+v<=1);
        assert(end==!net.linked(a,b));
        assert(u==!net.linked(a,left) && v==!net.linked(b,right));
        if (end) {
            stop=time;
            return;
        }
        ticks_a+=u;
        ticks_b+=v;
        int child=net.births()-1;
        bool move=mobile && (e.v==b || e.x==b) && net.linked(a,child);
        if (move) {
            b=child;
            ++moves;
        }
        if (u) left=exterior(net,a,b,clock_a);
        if (v || move) right=exterior(net,b,a,clock_b);
        assert(left!=b && right!=a && a!=b);
    }

    void emit(std::ostream &out, int id) const {
        // A shared-contact control can use the very same A hit for both.
        out<<id<<','<<mobile<<','<<stop<<','<<ticks_a<<','<<ticks_b<<','<<moves<<'\n';
    }
};

void run(std::ostream &out, unsigned id) {
    Random sites{57,id,4};
    Network net(Cycle,3);
    Event departure=net.update(Both,true,sites);
    Fixture fixed(net,id,departure.v,false), moving(net,id,departure.v,true);
    for (int time=1; time<=1024 && !(fixed.stop && moving.stop); ++time) {
        assert(net.edges()==5+2*(time-1));
        Event e=net.update(Both,true,sites);
        fixed.observe(net,e,time);
        moving.observe(net,e,time);
    }
    fixed.emit(out,id);
    moving.emit(out,id);
}

int main(int argc, char **argv) {
    if (argc!=2) {
        std::cerr<<"usage: race FIRST_ID\n";
        return 2;
    }
    int first=std::stoi(argv[1]);
    std::cout<<"id,mobile,stop,A,B,moves\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int i=first; i<first+65536; ++i) {
        std::ostringstream rows;
        run(rows,i);
        #pragma omp ordered
        std::cout<<rows.str();
    }
    return !std::cout;
}
