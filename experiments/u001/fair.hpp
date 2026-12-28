// Matched fair and reference proposals from a singleton.
#pragma once
#include "network.hpp"

namespace universe {
enum class Arm { Inverse, Unrestricted, Reference };
inline const char *name(Arm a) {
    switch (a) {
    case Arm::Inverse: return "inverse";
    case Arm::Unrestricted: return "unrestricted";
    case Arm::Reference: return "reference";
    }
    throw std::logic_error("invalid arm");
}

struct Process {
    Network net{Path, 1};
    Arm arm;
    Random events, sites, share;
    int attempts = 0, merges = 0, rejected = 0, empty = 0, returns = 0;

    explicit Process(Arm a, unsigned id, unsigned code = 60)
        : arm(a), events{code, id, 0}, sites{code, id, 4}, share{code, id, 8} {}

    // No edge on a singleton. Both such outcomes have v = -1.
    int mismatches = 0;
    Event step(Random *match = nullptr) {
        ++attempts;
        bool split = events.draw(100) < (arm == Arm::Reference ? 95 : 50);
        if (!net.edges()) {
            if (split) net.split_singleton();
            else ++empty;
            return {split, -1, -1, -1};
        }
        int edge = sites.draw(net.edges());
        bool flip = sites.draw(2);
        if (match && !split) {
            assert(arm == Arm::Inverse);
            auto [v,x] = net.direction(edge, flip);
            int y = net.inverse_share(v,x);
            if (y >= 0 && net.degree(v) > 2) {
                // Skip x by replacing its slot with the last neighbor.
                int u = net.neighbor(v, match->draw(net.degree(v)-1));
                if (u == x) u = net.neighbor(v, net.degree(v)-1);
                if (u != y) {
                    ++mismatches;
                    ++rejected;
                    return {false,-1,-1,-1};
                }
            }
        }
        Event e = net.propose(split, arm == Arm::Inverse, edge, flip, share);
        if (e.v == -1) ++rejected;
        else if (!split) {
            ++merges;
            if (net.size() == 1) ++returns;
        }
        return e;
    }

    void check() const {
        if (attempts != net.splits + merges + rejected + empty ||
            net.size() != 1 + net.splits - merges ||
            net.edges() < net.size() - 1 || net.births() != 1 + net.splits ||
            (arm != Arm::Inverse && rejected))
            throw std::logic_error("proposal ledger failed");
    }
};
}  // namespace universe
