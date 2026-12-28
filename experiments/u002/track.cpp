// U-002a.02. Compare initially supported and isolated triangles after
// matching the three degrees. The detector never changes natural events.
#include "tracks.hpp"
#include <iostream>
#include <sstream>

using namespace patterns;
constexpr int detection = 8192, quota = detection/256;

void follow(World &world, std::vector<Track> &tracks, bool damaged) {
    follow_tracks(world.net, tracks, damaged, detection, [&]() {
        if (!world.net.edges()) throw std::runtime_error("post-detection collapse");
        return world.net.update(Both, world.events.draw(100)<95, world.sites, world.selection);
    }, [](){});
}

std::string run(unsigned id, Selection policy) {
    World world(id, policy);
    world.grow(detection);
    auto sample = select_pairs(world.net, id, quota);
    if (sample.pairs.empty()) throw std::runtime_error("no matches");
    std::vector<Track> tracks;
    std::vector<Triple> degrees;
    for (auto &pair : sample.pairs) {
        Triple d;
        assert(triangle(world.net, pair.supported) && triangle(world.net, pair.isolated));
        for (int i=0; i<3; ++i) {
            d[i] = world.net.degree(pair.supported[i]);
            assert(world.net.degree(pair.isolated[i]) == d[i]);
        }
        degrees.push_back(d);
        tracks.emplace_back(pair.supported);
        tracks.emplace_back(pair.isolated);
    }
    auto disrupted = tracks;
    {
        World copy = world;
        follow(copy, disrupted, true);
    }
    follow(world, tracks, false);
    Random labels{20, id, 11};
    std::ostringstream rows;
    for (size_t i=0; i<degrees.size(); ++i) {
        int swap = labels.draw(2);
        for (int j=0; j<2; ++j) {
            auto &t = tracks[2*i+j], &d = disrupted[2*i+j];
            rows << id << ',' << i << ',' << (1-j) << ',' << swap;
            for (int k : degrees[i]) rows << ',' << k;
            for (int h=0; h<3; ++h) rows << ',' << t.fixed[h] << ',' << t.moving[h];
            rows << ',' << t.turnover << ',' << (t.live && t.turnover)
                 << ',' << d.healed << ',' << !d.live << '\n';
        }
    }
    return rows.str();
}

int main(int argc, char **argv) {
    if (argc < 3 || argc > 4 || (argc == 4 && std::string(argv[3]) != "weighted")) {
        std::cerr << "usage: track FIRST END_EXCLUSIVE [weighted]\n";
        return 2;
    }
    int first=std::stoi(argv[1]), last=std::stoi(argv[2]);
    if (first<0 || first>=last) return 2;
    std::cout << "id,pair,support,swap,d0,d1,d2,fixed4,alive4,fixed16,alive16,fixed64,alive64,"
                 "turnover,renewed64,repair,coalescence\n";
    #pragma omp parallel for ordered schedule(dynamic)
    for (int i=first; i<last; ++i) {
        std::string rows = run(unsigned(i), argc == 4 ? Selection::Redundancy : Selection::Edge);
        #pragma omp ordered
        std::cout << rows << std::flush;
    }
    return !std::cout;
}
