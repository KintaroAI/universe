// Passive switching and fixed trackers for both sampling comparisons.
#pragma once
#include "matches.hpp"

namespace patterns {
inline bool triangle(const Network &g, Triple v) {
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

template<class Step, class RepairIndex>
void follow_tracks(Network &g, std::vector<Track> &tracks, bool damaged, int detection,
                   Step step, RepairIndex on_subdivision) {
    if (damaged) {
        for (auto &t : tracks) {
            g.subdivide(t.v[0], t.v[2]);
            on_subdivision();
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
            auto e = step();
            if (e.split) watched.push_back(0);
            if (e.v<0) continue;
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
}  // namespace patterns
