"""U-002a.12. Unoriented family outputs and all surviving binary measurements."""
from collections import Counter
from functools import lru_cache
from itertools import chain, combinations
import sys

from check_circumference import (outcomes, frontier, cycle_list, graphs, adjacency,
                                 edge, rim, lift, collapse, connected)
from check_return_length import assignments


@lru_cache(maxsize=4000)
def labels(links):
    return tuple(assignments(links, [({(x, y), (x, z), (y, z)}, (x, y, z))
                                     for x, y in links for a, z in links
                                     if a == x and y < z and (y, z) in links]))


def projection(pieces, child, parent):
    image = set()
    for seq in pieces:
        for a, b in rim(seq):
            u, v = [parent if x == child else x for x in (a, b)]
            if u != v:
                image ^= {edge(u, v)}
    return frozenset(image)


def fan(adj, seq):
    chord = {e for e in combinations(seq, 2) if e[1] in adj[e[0]] and edge(*e) not in rim(seq)}
    if not chord:
        yield [seq]
        return
    centers = set.intersection(*map(set, chord))
    assert centers
    for c in centers:
        for order in [seq, seq[::-1]]:
            i = order.index(c)
            rest = order[i+1:]+order[:i]
            pos = [j for j, x in enumerate(rest) if x in adj[c]]
            assert pos[0] == 0 and pos[-1] == len(rest)-1
            yield [[c]+rest[a:b+1] for a, b in zip(pos, pos[1:])]


def divide(seq, change, n):
    dead, links, adj, parents = change
    if dead is None:
        opts = [r for r in lift(seq, links, n, parents) if frontier(adj, r) is not None]
        assert len(opts) == 1
    else:
        opts = collapse(seq, dead, parents)
    expected = None
    for t in opts:
        assert len(t) >= 3 and len(set(t)) == len(t)
        for pieces in fan(adj, t):
            assert sum(len(a)-2 for a in pieces) == len(t)-2
            assert projection(pieces, -1, -1) == rim(t)
            for a in pieces:
                assert all(len(adj[u] & set(a)) == 2 for u in a)
            keep = [r for r in pieces if frontier(adj, r) is not None]
            stats = (Counter(map(rim, pieces)), Counter(map(rim, keep)))
            if expected is not None:
                assert stats == expected
            else:
                expected = stats
                result = pieces, keep, len(t)-len(seq)
    return result


def track(seq, change, n, graph, stats):
    dead, links, adj, parents = change
    pieces, keep, change_k = divide(seq, change, n)
    cost = sum(len(a)-2 for a in pieces if a not in keep)
    assert sum(len(a)-2 for a in keep) == len(seq)-2+change_k-cost
    assert change_k <= 0 if dead is not None else change_k >= 0
    stats["votes"] += 1
    stats["chord"] += len(pieces) > 1
    stats["split"] += len(keep) >= 2
    stats["triangle"] += len(pieces) > 1 and len(keep) == sum(len(a) >= 4 for a in pieces) == 1
    live = labels(frozenset(graph) if dead is None else links)
    for p in parents:
        if dead is None:
            before = rim(seq)
            after = projection(keep, n, p)
        else:
            before = projection([seq], dead, p)
            after = projection(keep, -1, -1)
        assert not (before | after)-(graph if dead is None else links)
        for bits in live:
            parity = len(before & bits) % 2
            assert parity == len(after & bits) % 2
            stats["sums"] += 1
            stats["positive"] += parity
        if dead is not None and len(keep) > 1:
            works = [all(len((before ^ rim(a)) & bits) % 2 == 0 for bits in live) for a in keep]
            stats["need_all"] += not any(works)


def shortest_births(n, adj, graph, changes, stats):
    # A shortest positive circuit can have at most one equal-length
    # descendant per birth. Try all new simple circuits in small cases.
    cycles = list(cycle_list(adj))
    for sign in labels(frozenset(graph)):
        if not sign:
            continue
        low = min(len(r) for c, r in cycles if len(c & sign) % 2)
        shortest = {rim(r) for c, r in cycles if len(r) == low and len(c & sign) % 2}
        drops = Counter()
        for change in changes:
            dead, links, new, parents = change
            if dead is not None:
                continue
            t = set()
            for r in capped(n, links, low):
                row = projection([r], n, parents[0])
                if len(row & sign) % 2:
                    assert len(r) == low and row in shortest and row not in t
                    t.add(row)
            drops.update(shortest-set(t))
            stats["births"] += 1
        for c in shortest:
            sites = set(chain.from_iterable(c))
            count = sum(len((adj[x] | adj[y])-sites) for x, y in c)
            assert drops[c] == count and (n == low or count >= 2)


@lru_cache(maxsize=2000)
def capped(n, links, bound):
    adj = adjacency(n+1, links)
    result = []

    def walk(r):
        if len(r) >= 4 and r[1] < r[-1] and r[0] in adj[r[-1]]:
            result.append(r)
        if len(r) < bound:
            for x in adj[r[-1]]:
                if x > r[0] and x not in r:
                    walk(r+[x])
    for v in range(n+1):
        walk([v])
    return result


def batch(name, n, cases, prescribed=None):
    stats = Counter()
    for links in cases:
        stats["graphs"] += 1
        adj = adjacency(n, links)
        seqs = [r for _, r in cycle_list(adj) if frontier(adj, r) is not None] if prescribed is None else [prescribed]
        if not seqs:
            continue
        changes = list(outcomes(n, links))
        for r in seqs:
            for change in changes:
                track(r, change, n, links, stats)
        if n <= 6:
            shortest_births(n, adj, links, changes, stats)
    print(name, *(stats[k] for k in FIELDS), flush=True)
    return stats


def fixtures():
    cases = [g for g, _ in connected(7)[7].classes.values()]
    batch("seven", 7, cases)
    for k in (6, 8, 12):
        seq = list(range(k))
        graph = rim(seq) | {(0, k), (k//2, k), (k, k+1), (0, k+1)}
        row = batch("two"+str(k), k+2, [graph], seq)
        assert row["need_all"] > 0
    # Erase corner zero into an outside vertex attached also at
    # sites one, four and seven. A replacement makes three pieces.
    seq = list(range(11))
    graph = rim(seq) | {(x, 11) for x in (0, 1, 4, 7)}
    row = batch("fan", 12, [graph], seq)
    assert row["need_all"] > 0
    actual = [divide(seq, c, 12)[1] for c in outcomes(12, graph) if c[0] == 0]
    assert any(len(a) == 3 for a in actual)


FIELDS = "graphs votes chord triangle split need_all sums positive births".split()
if __name__ == "__main__":
    print("n", *FIELDS)
    if sys.argv[1] == "held":
        fixtures()
    else:
        for n in range(4, int(sys.argv[1])+1):
            batch(n, n, graphs(n))
