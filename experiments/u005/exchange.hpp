// Shared exchange rules for exposure and population horizons.
#pragma once
#include "relay.hpp"
#include "../u001/balanced.hpp"
#include <type_traits>
#include <array>
#include <iomanip>
#include <iostream>
#include <optional>
#include <sstream>

using namespace universe;
constexpr int radius[] = {1,2,4,6};
struct Exchange {
    int target=-1, received=0, end=0, K=-1, A=-1;
    bool joined=false, through_merge=false;
    double W=-1;
};

template<bool by_size, class State>
std::string exchange_test(State &s, unsigned id, int horizon, bool audit) {
    constexpr unsigned key=by_size ? 67 : 64;
    auto &g=s.net;
    int prep_limit=by_size ? 8*horizon : (1<<19);
    while (g.size()<127 && s.attempts<prep_limit) s.step();
    s.check();
    if (g.size()!=127) throw std::logic_error("preparation cap");
    int start=s.attempts;

    Random placement{key,id,12}, contacts{key,id,16};
    auto ids=g.live_ids();
    int root=placement.draw(127), sender=ids[root];
    int other=g.neighbor(sender,contacts.draw(g.degree(sender)));
    Search bfs(127);
    bfs.run(g.snapshot(127,ids),root);
    std::array<Exchange,4> targets;
    int open=0;
    for (int j=0;j<4;++j) {
        std::vector<int> shell;
        for (int i=0;i<127;++i)
            if (bfs.distance[i]==radius[j]) shell.push_back(ids[i]);
        if (shell.empty()) continue;
        targets[j].target=shell[placement.draw(int(shell.size()))];
        ++open;
    }

    std::vector<unsigned char> messages(g.births(),0);
    messages[sender]=1;
    std::optional<Relay> independent[5];
    if (audit) independent[0].emplace(g,sender);
    int K=0, A=0, attempts=0;
    double exposure=0, W=0;
    auto pending=[&](){return by_size ? g.size()<horizon : exposure<horizon;};
    auto budget=[&](){return by_size ? s.attempts<8*horizon : attempts<(1<<23);};
    while (open && pending() && budget()) {
        if (!g.edges()) throw std::logic_error("open echo on a singleton");
        if constexpr (!by_size) exposure+=.5/g.edges();
        ++attempts;
        Event e=s.step();
        if (e.v<0) {
            if (audit) assert(g.linked(sender,other));
            continue;
        }
        auto follow=[&](int &v) { if (!e.split && v==e.x) v=e.v; };
        bool lost=(sender==e.v && other==e.x) || (sender==e.x && other==e.v);
        follow(sender);
        follow(other);
        if (audit) {
            assert(lost==!g.linked(sender,other));
            assert((sender==other)==(lost && !e.split));
        }
        if (lost) {
            ++A;
            K+=e.split;
            if (e.split) {
                if constexpr(std::is_same_v<State,UniformMoves>) {
                    int choices=std::max(s.ordinary ? 0 : 1,g.degree(e.v)-1);
                    int active=(s.ordinary && g.degree(e.x)==1) ? 1 : 2;
                    assert(choices>0);
                    W+=2./(active*choices);
                } else W+=1;
            }
            if (g.degree(sender)) other=g.neighbor(sender,contacts.draw(g.degree(sender)));
        }

        // Bit 0 is the request. Bits 1..4 carry the separate replies.
        messages[e.v]|=messages[e.x];
        if (e.split) {
            messages[e.x]=messages[e.v];
            messages.push_back(messages[e.v]);
        } else messages[e.x]=0;
        if (audit) for (auto &r : independent) if (r) r->observe(e);
        for (int j=0;j<4;++j) {
            auto &t=targets[j];
            if (t.target<0 || t.end) continue;
            follow(t.target);
            int mask=2<<j;
            if (audit) {
                assert(bool(messages[t.target]&1)==independent[0]->has(t.target));
                assert(bool(messages[sender]&mask)==
                       (independent[j+1] && independent[j+1]->has(sender)));
            }
            if (!t.received && (messages[t.target]&1)) {
                t.received=attempts;
                messages[t.target]|=mask;
                if (audit) independent[j+1].emplace(g,t.target);
            }
            if (sender==t.target || (messages[sender]&mask)) {
                t.end=attempts;
                t.K=K;
                t.A=A;
                t.W=W;
                t.joined=sender==t.target;
                t.through_merge=!e.split;
                assert(t.received && (t.joined || t.end>t.received));
                --open;
            }
        }
    }
    s.check();
    std::ostringstream out;
    out << std::setprecision(17);
    for (int j=0;j<4;++j) {
        const auto &t=targets[j];
        out << id << ',' << radius[j] << ',' << (t.target>=0) << ',' << start << ','
            << attempts << ',' << s.net.splits+s.merges << ',' << (by_size ? double(g.size()) : exposure) << ','
            << (open && pending()) << ',' << t.received << ',' << t.end << ','
            << t.K << ',' << t.A << ',' << t.joined << ',' << t.through_merge;
        if constexpr (by_size) {
            int redraws=0;
            if constexpr (std::is_same_v<State,UniformMoves>) redraws=s.redraws;
            out<<','<<t.W<<','<<redraws;
        }
        out<<'\n';
    }
    return out.str();
}
