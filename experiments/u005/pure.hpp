#pragma once
#include "../u001/balanced.hpp"

namespace universe {
// Sample all ordinary splits with the same weights as in the mixed
// process. The split-only arm never encounters a leaf from K5.
inline Event grow_only(UniformMoves &s) {
    int v=s.choices.parent(s.sites.draw64(s.choices.total()));
    Event e=s.net.split_at(v,s.sites.draw(s.net.degree(v)),s.share);
    assert(e.y>=0);
    s.index(e.y);
    s.index(s.net.births()-1);
    ++s.attempts;
    return e;
}
}  // namespace universe
