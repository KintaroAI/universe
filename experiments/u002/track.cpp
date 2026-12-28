// U-002a.02. Compare initially supported and isolated triangles after
// matching the three degrees. The detector never changes natural events.
#include "matches.hpp"
#include <iostream>
#include <sstream>

using namespace patterns;
constexpr int detection = 8192, quota = detection/256;

bool triangle(const Network &g, Triple v) {
    return g.linked(v[0],v[1]) && g.linked(v[1],v[2]) && g.linked(v[0],v[2]);
}

struct Track {
    Triple initial, v;
    int changed = 0;
    bool live = true, turnover = false, healed = false;
    std::array<bool,3> fixed{}, moving{};
    explicit Track(Triple sites) : initial(sites), v(sites) {}

    int role(int site) const {
        return int(std::find(v.begin(), v.end(), site)-v.begin());
    }

    void check_turnover() {
        if (changed != 7 || turnover) return;
        for (int x : initial) if (role(x) < 3) return;
        turnover = true;
    }

    void step(const Network &g, Event e, bool damaged) {
        if (!live || healed) return;
        int a = role(e.v), b = role(e.x);
        if (e.split) {
            if (damaged || a == 3 || b == 3) return;
            if (v[3-a-b] != e.y) {
                live = false;
                return;
            }
            v[a] = g.births()-1;
            changed |= 1<<a;
        } else {
            if (a == 3 && b == 3) return;
            if (a < 3 && b < 3) {
                live = false;
                return;
            }
            if (b < 3) v[b] = e.v;
        }
        if (damaged) healed = triangle(g, v);
        else check_turnover();
    }

#ifdef CHECK_TRACKS
    // Slower independent test. Inspect the actual edges after every event.
    void inspect(const Network &g, Event e, bool damaged) {
        if (!live || healed) return;
        if (!e.split) std::replace(v.begin(), v.end(), e.x, e.v);
        if (v[0] == v[1] || v[1] == v[2] || v[0] == v[2]) live = false;
        else if (damaged) healed = triangle(g, v);
        else if (!triangle(g, v)) {
            int i = role(e.v);
            if (e.split && i != 3) {
                v[i] = g.births()-1;
                changed |= 1<<i;
            }
            live = triangle(g, v);
        }
        if (live && !damaged && changed == 7) {
            bool separate = true;
            for (int x : v) for (int y : initial) separate &= x != y;
            turnover |= separate;
        }
    }
#endif
};

void follow(World &world, std::vector<Track> &tracks, bool damaged) {
    auto &g = world.net;
    if (damaged) {
        for (auto &t : tracks) {
            g.subdivide(t.v[0], t.v[2]);
            assert(!triangle(g, t.v));
        }
    }
    // Conservative index: once a site has carried a role, keep checking it.
    std::vector<char> watched(g.births(), 0);
    for (auto &t : tracks) for (int x : t.v) watched[x] = 1;
#ifdef CHECK_TRACKS
    auto reference = tracks;
#endif
    for (int j = 0; j < (damaged ? 1 : 3); ++j) {
        int target = detection * (4 << (2*j));
        while (g.size() < target) {
            if (!g.edges()) throw std::runtime_error("post-detection collapse");
            auto e = g.update(Both, world.events.draw(100)<95, world.sites, world.selection);
            if (e.split) watched.push_back(0);
            if ((e.split && !damaged && watched[e.v] && watched[e.x]) ||
                (!e.split && (watched[e.x] || watched[e.v]))) {
                for (auto &t : tracks) {
                    t.step(g, e, damaged);
                    if (t.live && !t.healed)
                        for (int x : t.v) watched[x] = 1;
                }
            }
#ifdef CHECK_TRACKS
            for (size_t i=0; i<tracks.size(); ++i) {
                auto &a = tracks[i], &b = reference[i];
                b.inspect(g, e, damaged);
                assert(a.live == b.live && a.turnover == b.turnover && a.healed == b.healed);
                if (a.live) assert(a.v == b.v && a.changed == b.changed);
            }
#endif
        }
        for (auto &t : tracks) {
            t.moving[j] = t.live;
            t.fixed[j] = t.live && !t.changed;
        }
    }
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
