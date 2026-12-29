"""U-002a.11. Check local vote rates, rim bounds, and a three-vote obstruction."""
from collections import Counter
import sys

from check_circumference import (outcomes, census, frontier, cycle_list, graphs, adjacency,
                                 edge, rim, lift, collapse, connected)
from check_rewrites import merge
from check_inverse_drift import splits


def monitors(adj, changes, stats):
    n = len(adj)
    touched = [[] for _ in adj]
    for dead, _, new, parents in changes:
        count = 0
        for v in range(n):
            if dead == v or adj[v] == new[v]:
                continue
            count += 1
            # Encode as the largest possible acting degree for an
            # increase, or negative neighbor degree on a substitution.
            if dead is not None or n == 1:
                assert dead is None or dead in adj[v]
                code = 0
            elif len(new[v]) > len(adj[v]):
                assert set(parents) <= adj[v] and new[v] == adj[v] | {n}
                code = max(len(adj[u]) for u in parents)
            else:
                u, = adj[v]-new[v]
                assert new[v] == (adj[v]-{u}) | {n}
                code = -len(adj[u])
            touched[v].append(code)
        assert count <= 3
    maximum = max(map(len, adj))
    for v, codes in enumerate(touched):
        for threshold in range(max(2, len(adj[v])+1), max(2, maximum)+2):
            a = sum(x >= threshold for x in codes)
            b = sum(x <= -threshold for x in codes)
            c = len(codes)-a-b
            assert a <= b and c <= 4*threshold**2
            stats["queries"] += 1
            stats["hot"] += a > 0
            stats["equal"] += 0 < a == b


def update(seq, change, child):
    dead, links, new, parents = change
    options = lift(seq, links, child, parents) if dead is None else collapse(seq, dead, parents)
    ways = [s for s in options if frontier(new, s) is not None]
    assert len(set(map(rim, ways))) <= 1
    return ways[0] if ways else None


def incident(adj, seq):
    k = len(seq)
    return sum(len(adj[x]) for x in seq)-2*k


def charges(n, adj, seq, changes, stats):
    outside = frontier(adj, seq)
    if outside is None:
        return
    k = len(seq)
    E = incident(adj, seq)
    R = sum(len(adj[w])*len(adj[w] & set(seq)) for w in outside)
    F, S, q = census(adj, seq, outside)
    assert E <= F <= 2*E and S <= k and q <= E
    fixed_rise = ext_drop = slide_drop = rim_drop = 0
    longer = shortened = 0
    for change in changes:
        dead, _, new, _ = change
        t = update(seq, change, n)
        if t is None:
            assert dead is not None
            continue
        longer += len(t) > k
        shortened += len(t) < k
        delta = incident(new, t)-E
        if dead is None:
            fixed_rise += delta == 1 and len(t) == k
            if len(t) == k+1:
                assert delta == 1
            elif set(seq) != set(t):
                slide_drop += max(0, -delta)
            else:
                assert delta >= 0
        elif dead in seq:
            assert delta >= -2
            rim_drop += max(0, -delta)
        else:
            assert delta >= -3
            ext_drop += max(0, -delta)
    assert longer == F and shortened <= S
    assert slide_drop <= 2*E and ext_drop <= 6*E and rim_drop <= 4*k
    assert 2*fixed_rise >= R-E
    stats.update(tracks=1, changes=len(changes), fixed=fixed_rise, drops=slide_drop+ext_drop+rim_drop)


def recipe(n, graph, s, stats):
    # The first three entries are the oriented triple. Check direct
    # membership of each proposed change and every reverse parent.
    a, p, x = s[:3]
    w, b = n, n+1
    one = graph-{edge(p, x)} | {edge(v, w) for v in (p, x, a)}
    assert any(out == one for _, _, out in splits(graph, p, w))
    t = [a, w]+s[2:]
    assert frontier(adjacency(n+1, one), t) is not None
    two = one-{edge(w, x)} | {edge(v, b) for v in (p, w, x)}
    assert any(out == two for _, _, out in splits(one, w, b))
    u = [a, w, b]+s[2:]
    assert frontier(adjacency(n+2, two), u) is not None
    three = merge(two, p, b)
    choices = [z for z in (p, w, x) if any(out == two for _, _, out in splits(three, z, b))]
    assert choices == [p] and edge(a, p) in three
    assert frontier(adjacency(n+1, three), [a, w, p]+s[2:]) is None
    stats["recipes"] += 1


def interfere(n, graph, s, stats):
    a, p, x = s[:3]
    w, b = n, n+1
    g = set(graph)
    for stage in range(3):
        if stage == 1:
            g = g-{edge(p, x)} | {edge(v, w) for v in (p, x, a)}
            s = [a, w]+s[2:]
        if stage == 2:
            g = g-{edge(w, x)} | {edge(v, b) for v in (p, w, x)}
            s = [a, w, b]+s[2:]
        guard = {a, p, x} | set(range(n, n+stage))
        keep = s[:3+(stage == 2)]
        adj = adjacency(n+stage, g)
        for change in outcomes(n+stage, g):
            dead, _, new, _ = change
            if dead in guard or any(adj[v] != new[v] for v in guard):
                continue
            t = update(s, change, n+stage)
            if t is None:
                continue
            assert set(keep) <= set(t)
            assert all(edge(u, v) in rim(t) for u, v in zip(keep, keep[1:]))
            if stage:
                assert p not in t and a in new[p] and w in new[p] and x not in new[p]
            stats["interference"] += 1


def batch(label, n, cases, extra=False, only=None):
    totals = Counter()
    for graph in cases:
        adj = adjacency(n, graph)
        changes = list(outcomes(n, graph))
        totals["graphs"] += 1
        monitors(adj, changes, totals)
        seqs = (seq for _, seq in cycle_list(adj)) if only is None else [only]
        for seq in seqs:
            if frontier(adj, seq) is None:
                continue
            charges(n, adj, seq, changes, totals)
            for r in (seq, seq[::-1]):
                for j in range(len(r)):
                    s = r[j:]+r[:j]
                    recipe(n, graph, s, totals)
                    if extra:
                        interfere(n, graph, s, totals)
    print(label, *(totals[key] for key in FIELDS), flush=True)
    return totals


def held():
    batch("seven", 7, [g for g, _ in connected(7)[7].classes.values()])
    for size in (8, 32, 80):
        ring = list(range(6))
        links = rim(ring) | {(6, x) for x in range(6, size+6) if x != 6} | {(0, 6)}
        stats = batch("hub"+str(size), size+6, [links], True, ring)
        # The plain star has leaf fallbacks and two extra choices on
        # the rim link. Equality needs the other rim neighbors in common.
        assert stats["hot"] and not stats["equal"]
        shared = links | {(1, 6), (5, 6)}
        equal = batch("shared"+str(size), size+6, [shared], False, ring)
        assert equal["hot"] and equal["equal"]
        # The fixed degree-three rim site at 0 can gain on size-1
        # distinct splittings of the remote leaves despite that degree.
        assert sum(len(adj[0]) > 3 for _, _, adj, _ in
                   outcomes(size+6, links)) >= size-1
    ring = list(range(16))
    fans = rim(ring) | {(v, 16) for v in range(9)} | {(v % 16, 17) for v in range(8, 17)}
    batch("fans", 18, [fans], True, ring)


FIELDS = "graphs queries hot equal tracks changes recipes fixed drops interference".split()
if __name__ == "__main__":
    print("n", *FIELDS)
    if sys.argv[1] == "held":
        held()
    else:
        for n in range(1, int(sys.argv[1])+1):
            batch(n, n, graphs(n), n <= 5)
