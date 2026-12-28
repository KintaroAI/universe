// Uniform event exposure, measured before each draw, with no fit to outcomes.
#include "../u002/matches.hpp"
#include "ball.hpp"
#include <iomanip>
#include <iostream>
#include <sstream>

using namespace patterns;
constexpr int radius = 3;

struct Region {
    int center, initial, degree_sum=0, source2=0;
    double exposure=0;
    neighborhoods::Ball<radius+1> ball;

    Region(const Network &net, int v) : center(v) {
        refresh(net);
        initial = ball.count[radius];
    }

    void refresh(const Network &net) {
        ball.rebuild(net, center);
        degree_sum = 0;
        for (int u : ball.sites)
            if (ball.depth(u)<=radius) degree_sum += net.degree(u);
    }

    void observe(const Network &net, bool check) {
        if (check) {
            auto ids = net.live_ids();
            auto g = net.snapshot(0);
            Search full(g.size());
            full.run(g, int(std::find(ids.begin(), ids.end(), center)-ids.begin()));
            int ends = 0;
            for (int x=0; x<g.size(); ++x)
                if (full.distance[x]<=radius) ends += g.degree(x);
            assert(degree_sum == ends && ball.count[radius] == full.ball(radius));
        }
        exposure += double(degree_sum) / (2*net.edges());
    }

    void advance(const Network &net, Event event) {
        int a = ball.depth(event.v), b = ball.depth(event.x);
        source2 += event.split ? 2*(a<=radius) : -(a<=radius)-(b<=radius);
        if (!event.split && event.x == center) center = event.v;
        // One extra layer captures an event just outside the ball
        // that changes the degree of a vertex on its boundary.
        if (std::min(a,b)<=radius+1) refresh(net);
    }

    void write(std::ostream &out, int id, int group) const {
        out << id << ',' << group << ',' << initial << ',' << ball.count[radius]
            << ',' << std::setprecision(17) << exposure << ',' << source2*.5 << '\n';
    }
};

std::string run(unsigned id, bool check) {
    int size = check ? 512 : 8192;
    World world(id);
    auto &net = world.net;
    world.grow(size);
    auto pair = select_pairs(net, id, 1).pairs.at(0);
    Region supported(net, pair.supported[0]), isolated(net, pair.isolated[0]);
    while (net.size()<4*size) {
        if (!net.edges()) throw std::runtime_error("post-detection collapse");
        supported.observe(net, check);
        isolated.observe(net, check);
        Event e = net.update(Both, world.events.draw(100)<95, world.sites);
        supported.advance(net, e);
        isolated.advance(net, e);
    }
    std::ostringstream rows;
    supported.write(rows,id,1);
    isolated.write(rows,id,0);
    return rows.str();
}

int main(int argc, char **argv) {
    if (argc<3 || argc>4 || (argc==4 && std::string(argv[3])!="check")) {
        std::cerr << "usage: exposure FIRST END_EXCLUSIVE [check]\n";
        return 2;
    }
    int first=std::stoi(argv[1]), last=std::stoi(argv[2]);
    if (first<0 || first>=last) return 2;
    std::cout << "id,supported,initial,final,exposure,source\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int i=first; i<last; ++i) {
        std::string rows = run(unsigned(i), argc==4);
        #pragma omp ordered
        std::cout << rows;
    }
    return !std::cout;
}
