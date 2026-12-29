// Paired inverse choices on unmarked graphs, U-001g.09.
#pragma once
#include "fair.hpp"

namespace universe {

// Number of complete splits at each permanent birth ID. Maintain prefix
// sums in a growable Fenwick tree. Absorbed sites have zero weight.
class Choices {
    std::vector<int64_t> tree{0};
    int64_t sum = 0;
    int64_t prefix(int n) const {
        int64_t s = 0;
        while (n) {
            s += tree[n];
            n -= n & -n;
        }
        return s;
    }

public:
    static int64_t weight(int k) { return int64_t(k)*std::max(1,k-1); }
    int64_t total() const { return sum; }

    void update(int v, int k) {
        int i = v+1;
        assert(i > 0 && i <= int(tree.size()));
        if (i == int(tree.size())) {
            tree.push_back(sum-prefix(i-(i & -i))+weight(k));
            sum += weight(k);
        } else {
            int64_t delta = weight(k)-(prefix(i)-prefix(i-1));
            sum += delta;
            for (; i < int(tree.size()); i += i & -i) tree[i] += delta;
        }
    }

    int parent(int64_t ticket) const {
        assert(ticket >= 0 && ticket < sum);
        int bit = 1, v = 0;
        while (2*bit < int(tree.size())) bit *= 2;
        for (; bit; bit /= 2) {
            int next = v+bit;
            if (next < int(tree.size()) && tree[next] <= ticket) {
                ticket -= tree[next];
                v = next;
            }
        }
        return v;
    }
};

struct Matched : Process {
    Random match;
    explicit Matched(unsigned id) : Process(Arm::Inverse,id), match{60,id,12} {}
    Event step() { return Process::step(&match); }
};

struct UniformMoves {
    Network net;
    const int start;
    const bool ordinary;
    const int deficit;
    Random events, sites, share;
    Choices choices;
    int attempts=0, merges=0, redraws=0, undo_fallback=0;

    explicit UniformMoves(unsigned id, Shape shape=Path, int n=1, bool shared_only=false)
        : net(shape,n), start(n), ordinary(shared_only), deficit(2*n-net.edges()),
          events{60,id,0}, sites{60,id,4}, share{60,id,8} {
        for (int i=0;i<n;++i) index(i);
    }

    int weight_degree(int v) const {
        int k=net.degree(v);
        return ordinary && k==1 ? 0 : k;
    }

    void index(int v) { choices.update(v,weight_degree(v)); }

    Event step() { return step_if([](int,int,int){return true;}); }

    // Optional extra inverse test after the ordinary local criterion.
    template<class Allow>
    Event step_if(Allow allow) {
        return step_when([](int,int,int){return true;},allow);
    }

    // The predicates see the full proposed local change on the old graph.
    // Rejecting either side redraws the entire proposal.
    template<class Birth, class Death>
    Event step_when(Birth birth, Death death) {
        if (ordinary && net.size()<3) throw std::logic_error("no ordinary move");
        Event e=draw_action(birth,death);
        if (ordinary && (2*net.size()-net.edges()!=deficit || net.fallback || undo_fallback))
            throw std::logic_error("changed charge");
        return e;
    }

private:
    template<class Birth, class Death>
    Event draw_action(Birth birth, Death death) {
        ++attempts;
        if (!net.edges()) {
            int v=net.live_ids().front();
            net.split_singleton();
            choices.update(v,1);
            choices.update(net.births()-1,1);
            return {true,-1,-1,-1};
        }
        while (true) {
            // Redraw the *entire* choice on an illegal direction. This samples
            // every complete legal action once, without a split probability.
            int64_t total=choices.total();
            if (events.draw64(total+2*net.edges()) < uint64_t(total)) {
                int v=choices.parent(sites.draw64(total));
                Event e=net.split_if(v,sites.draw(net.degree(v)),share,birth);
                if (e.v<0) { ++redraws; continue; }
                if (e.y>=0) index(e.y);
                index(net.births()-1);
                return e;
            }
            int i=sites.draw(net.edges());
            bool flip=sites.draw(2);
            auto [v,x]=net.direction(i,flip);
            int y=net.inverse_share(v,x);
            if (y==-2 || (ordinary && y<0) || !death(v,x,y)) { ++redraws; continue; }
            Event e=net.propose(false,true,i,flip,share);
            assert(e.v==v && e.x==x);
            ++merges;
            if (y==-1 && net.size()>1) ++undo_fallback;
            choices.update(x,0);
            if (y>=0) index(y);
            if (net.size()==1) choices.update(v,0);
            return e;
        }
    }

public:
    void check() const {
        if (attempts!=net.splits+merges || net.size()!=start+net.splits-merges ||
            net.edges()<net.size()-1 || net.births()!=start+net.splits)
            throw std::logic_error("uniform ledger");
        int64_t total=0;
        for (int v : net.live_ids()) total+=Choices::weight(weight_degree(v));
        if (total!=choices.total()) throw std::logic_error("wrong split mass");
    }
};
}  // namespace universe
