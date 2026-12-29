// Local graph dynamics. Edges have dense indices for unbiased constant-time draws.
// Live vertices keep permanent birth IDs. Removed IDs point to the survivor.
#pragma once

#include <algorithm>
#include <cassert>
#include <cstdint>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <vector>

namespace universe {

enum Shape { Path, Tree, Cycle, Star, Ring };
enum Rule { Leaf, Share, Transfer, Both };
enum class Selection { Edge, Parent, Redundancy };
inline const char *name(Shape s) {
    static const char *names[] = {"path", "tree", "cycle", "star", "ring"};
    return names[s];
}
inline const char *name(Rule r) {
    static const char *names[] = {"leaf", "share", "transfer", "both"};
    return names[r];
}

class Random {
    std::mt19937_64 engine;
public:
    Random(std::initializer_list<unsigned> key) {
        std::seed_seq seed(key);
        engine.seed(seed);
    }

    uint64_t draw64(uint64_t n) {
        assert(n > 0);
        // The accepted interval has a length divisible by n.
        uint64_t skip = (-n) % n, x;
        do { x = engine(); } while (x < skip);
        return x % n;
    }

    int draw(int count) {
        assert(count > 0);
        return int(draw64(count));
    }

    std::vector<int> sample(int n, int size) {
        std::vector<int> ids(n);
        std::iota(ids.begin(), ids.end(), 0);
        size = std::min(size, n);
        for (int i = 0; i < size; ++i)
            std::swap(ids[i], ids[i + draw(n - i)]);
        ids.resize(size);
        return ids;
    }
};

struct Snapshot {
    // Compact adjacency for independent measurements.
    std::vector<int> offsets, neighbors, markers;
    int size() const { return int(offsets.size()) - 1; }
    int degree(int u) const { return offsets[u+1] - offsets[u]; }
};

struct Event {
    // The old parent v, selected neighbor x, shared neighbor y (if any).
    // For merges v survives and x is removed.
    bool split;
    int v, x, y;
};

class Network {
    struct Link {
        int a, b, ia, ib;
        int other(int u) const { return a == u ? b : a; }
        int &slot(int u) { return a == u ? ia : ib; }
    };
    std::vector<Link> links;
    std::vector<std::vector<int>> adj;
    std::vector<int> parent;
    std::unordered_set<uint64_t> present;
    int live = 0;

    static uint64_t key(int u, int v) {
        return (uint64_t(std::min(u, v)) << 32) | uint32_t(std::max(u, v));
    }

    int birth() {
        int id = int(parent.size());
        parent.push_back(id);
        adj.emplace_back();
        ++live;
        return id;
    }

    // Contraction may present a duplicate link. Only keep one copy.
    void connect(int u, int v) {
        assert(u != v);
        if (!present.insert(key(u, v)).second) return;
        int id = int(links.size());
        links.push_back({u, v, degree(u), degree(v)});
        adj[u].push_back(id);
        adj[v].push_back(id);
    }

    void detach(int u, int slot) {
        int last = adj[u].back();
        adj[u][slot] = last;
        links[last].slot(u) = slot;
        adj[u].pop_back();
    }

    void erase(int i) {
        Link e = links[i];
        present.erase(key(e.a, e.b));
        detach(e.a, e.ia);
        detach(e.b, e.ib);
        if (i != int(links.size()) - 1) {
            Link last = links.back();
            links[i] = last;
            adj[last.a][last.ia] = i;
            adj[last.b][last.ib] = i;
        }
        links.pop_back();
    }

    void contract(int v, int x) {
        while (!adj[x].empty()) {
            int i = adj[x].back(), u = links[i].other(x);
            erase(i);
            if (u != v) connect(v, u);
        }
        parent[x] = v;
        --live;
    }

    int common_neighbors(int i) const {
        int a = links[i].a, b = links[i].b;
        if (degree(a) > degree(b)) std::swap(a,b);
        int n = 0;
        for (int j : adj[a]) {
            int u = links[j].other(a);
            if (u != b && linked(u, b)) ++n;
        }
        return n;
    }

    Event apply(Rule rule, bool split, int i, int v, int x, Random &share, int chosen=-1) {
        int y = -1;
        if (!split) {
            contract(v, x);
        } else {
            ++splits;
            int w = birth();
            if (rule == Transfer || rule == Both) erase(i);
            if (rule == Share) y = x;
            if (rule == Both) {
                if (degree(v)) {
                    y = chosen<0 ? neighbor(v,share.draw(degree(v))) : chosen;
                    assert(y!=x && linked(v,y));
                } else ++fallback;
            }
            connect(v, w);
            if (rule == Transfer || rule == Both) connect(w, x);
            if (y != -1) connect(w, y);
        }
        return {split, v, x, y};
    }

public:
    int splits = 0, fallback = 0;

    Network(Shape shape, int n) {
        for (int i = 0; i < n; ++i) {
            birth();
            if (i) connect(shape == Star ? 0 : shape == Tree ? (i - 1) / 2 : i - 1, i);
        }
        if (shape == Cycle || shape == Ring) {
            assert(n >= 3);
            connect(n-1, 0);
        }
        if (shape == Ring) {
            assert(n >= 5);
            for (int i=0;i<n;++i) connect(i,(i+2)%n);
        }
    }

    int size() const { return live; }
    int edges() const { return int(links.size()); }
    int degree(int v) const { return int(adj[v].size()); }
    int births() const { return int(parent.size()); }
    bool linked(int v, int w) const { return present.count(key(v,w)) != 0; }
    int neighbor(int v, int index) const { return links[adj[v].at(index)].other(v); }
    template<class Visit>
    void visit_neighbors(int v, Visit visit) const {
        for (int i : adj[v]) visit(links[i].other(v));
    }

    // External intervention for U-002a. Keep it separate from update().
    void subdivide(int v, int x) {
        assert(linked(v, x));
        for (int index : adj[v]) {
            if (links[index].other(v) == x) {
                erase(index);
                int child = birth();
                connect(v, child);
                connect(child, x);
                ++splits;
                return;
            }
        }
        throw std::logic_error("subdivision requires an existing edge");
    }

    // Extra U-001f boundary action. At size one no edge can be sampled.
    void split_singleton() {
        assert(live == 1);
        int v = 0;
        while (parent[v] != v) v = parent[v];
        connect(v, birth());
        ++splits;
    }

    std::vector<int> live_ids() const {
        std::vector<int> sites;
        for (int v = 0; v < int(parent.size()); ++v)
            if (parent[v] == v) sites.push_back(v);
        return sites;
    }

    Event update(Rule rule, bool split, Random &sites, Selection policy = Selection::Edge) {
        int i, v, x;
        if (split && policy == Selection::Parent) {
            // Rejection on birth IDs is uniform on the surviving sites.
            do { v = sites.draw(int(parent.size())); } while (parent[v] != v);
            i = adj[v][sites.draw(degree(v))];
            x = links[i].other(v);
        } else {
            // Redraw only the edge, leaving the event type unchanged.
            do { i = sites.draw(edges()); }
            while (policy == Selection::Redundancy && sites.draw(1+common_neighbors(i)) != 0);
            v = links[i].a;
            x = links[i].b;
            if (split && sites.draw(2)) std::swap(v, x);
        }
        // Either naming gives the same quotient graph and marker map.
        if (!split && degree(v) < degree(x)) std::swap(v, x);
        return apply(rule, split, i, v, x, sites);
    }

    // L-018. Return the shared site on recovery, -1 if there was no
    // sharing (including the pair boundary), or -2 if no split recovers x.
    int inverse_share(int v, int x) const {
        assert(linked(v, x));
        if (live == 2) return -1;
        if (degree(x) == 2 && degree(v) == 1) return -1;
        if (degree(x) != 3) return -2;
        int common = 0, shared = -1;
        visit_neighbors(x, [&](int u) {
            if (u != v && linked(v, u)) { ++common; shared = u; }
        });
        return common == 1 ? shared : -2;
    }

    bool inverse_eligible(int v, int x) const { return inverse_share(v,x) != -2; }

    std::pair<int,int> direction(int i, bool flip) const {
        const Link &e = links.at(i);
        return flip ? std::make_pair(e.b, e.a) : std::make_pair(e.a, e.b);
    }

    // Preview the same neighbor draw as split_at before changing the graph.
    // Erasing index moves the last neighbor into that slot.
    template<class Allow>
    Event split_if(int v, int index, Random &share, Allow allow) {
        int i=adj[v].at(index), x=links[i].other(v), y=-1;
        if (degree(v)>1) {
            int j=share.draw(degree(v)-1);
            y=neighbor(v,j==index ? degree(v)-1 : j);
        }
        if (!allow(v,x,y)) return {true,-1,-1,-1};
        return apply(Both,true,i,v,x,share,y);
    }

    // An already chosen legal instruction. Locate the dense edge
    // using its smaller adjacency list, then preserve its orientation.
    Event split_chosen(int v, int x, int y, Random &share) {
        assert(linked(v,x) && ((y<0 && degree(v)==1) ||
               (y>=0 && y!=x && linked(v,y))));
        int a=degree(v)<degree(x) ? v : x;
        for (int i : adj[a]) {
            if (links[i].other(a)==(a==v ? x : v))
                return apply(Both,true,i,v,x,share,y);
        }
        throw std::logic_error("missing chosen edge");
    }

    Event split_at(int v, int index, Random &share) {
        int i = adj[v].at(index);
        return apply(Both, true, i, v, links[i].other(v), share);
    }

    // U-001g.04. Retain the sampled orientation even for unrestricted
    // contractions. A rejected proposal returns v = -1 without a redraw.
    Event propose(bool split, bool inverse, int i, bool flip, Random &share) {
        auto [v,x] = direction(i, flip);
        if (!split && inverse && !inverse_eligible(v, x))
            return {false, -1, -1, -1};
        return apply(Both, split, i, v, x, share);
    }

    Snapshot snapshot(int marked, const std::vector<int> &locations = {}) const {
        Snapshot s;
        std::vector<int> index(parent.size(), -1);
        int id = 0;
        for (int v = 0; v < int(parent.size()); ++v)
            if (parent[v] == v) index[v] = id++;
        assert(id == live);
        s.neighbors.reserve(2 * edges());
        for (int v = 0; v < int(parent.size()); ++v) {
            if (index[v] < 0) continue;
            s.offsets.push_back(int(s.neighbors.size()));
            for (int i : adj[v]) s.neighbors.push_back(index[links[i].other(v)]);
        }
        s.offsets.push_back(int(s.neighbors.size()));
        for (int m = 0; m < marked; ++m) {
            int v = locations.empty() ? m : locations.at(m);
            while (parent[v] != v) v = parent[v];
            s.markers.push_back(index[v]);
        }
        return s;
    }
};
}  // namespace universe
