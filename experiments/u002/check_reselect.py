"""U-002a.14. Reselect an odd circuit anywhere, before and after every vote."""
from collections import Counter
from fractions import Fraction as Q
from math import factorial
from itertools import chain
import sys

from check_circumference import outcomes, adjacency, connected, cycle_list, edge, graphs, rim
from check_fan import labels
from check_minimum import after
from check_return_length import product_graph


def static(adj, bits, cycles):
    live = {v for v in range(len(adj)) if adj[v]}
    odd = [(r, path) for r, path in cycles if len(r & bits) % 2]
    assert odd
    g = min(len(r) for r, _ in odd)
    if g == 3:
        return None
    shortest = [r for r, _ in odd if len(r) == g]
    u = {x for r, p in odd if len(r) <= g+1 for x in p}
    walks = {v: product_graph(adj, bits, v) for v in live}
    assert g == min(x for x, _ in walks.values())
    assert u == {v for v, (length, _) in walks.items() if length <= g+1}
    assert sum(t for z, t in walks.values() if z == g) == 2*g*len(shortest)
    return (len(live), g, len(shortest), len(u)), u, shortest


def ratio(start, end, M, c):
    n, g, m, _ = start
    N = factorial(M)
    R = (c+1)*N**c
    assert m <= N
    if end is None or end[3] > M:
        delta = Q(R**(M+1-g)*m**c, N**c)
    else:
        n2, g2, m2, _ = end
        assert m2 <= N
        delta = Q(R)**(g2-g)*Q(m, m2)**c
        if n2 == g2:
            delta /= 2
    return delta*(1+(n == g))-1


def inspect(n, links, adj, bits, moves, cycles, stats):
    start, u, shortest = static(adj, bits, cycles)
    _, g, m, h = start
    assert len(u) == h
    keys = [(M, M+t) for M in [h, n+1] for t in [1, 2]]
    gains = Counter()
    bare = n == g
    count = Counter()
    for (dead, out, new, parents), rings in moves:
        birth = dead is None
        child = n if birth else dead
        expected = None
        for p in parents:
            sign = after(links, out, bits, child, p, birth)
            read = static(new, sign, rings)
            value = read[0] if read is not None else None
            if expected is None:
                expected = [value]
            else:
                assert expected[0] == value
            stats["parents"] += 1
        stats["changes"] += 1
        if birth:
            assert value is not None
            missing, = links-out
            others = new[n]-set(missing)
            if not others:
                assert all(missing not in r for r in shortest)
            shared = next(iter(others), -1)
            d = sum(missing in r and not any(shared in e for e in r) for r in shortest)
            assert value[1] == g+(d == m)
            assert d == m or value[2] == m-d
            if d == m:
                count["extend"] += 1
            if bare:
                assert not d and value[0] > value[1]
            count["drops"] += d
        else:
            assert not bare
            if value is None:
                count["lost"] += 1
                assert dead in u and g == 4
            else:
                assert g-1 <= value[1] <= g+1
                if value[1] < g or (value[1] == g and value[2] > m) or value[0] == value[1]:
                    count["danger"] += 1
                    assert dead in u
                if value[1] == g and value[2] == m+1:
                    count["extra"] += 1
        for M, c in keys:
            v = ratio(start, value, M, c)
            if birth:
                assert v*m >= c*d
            elif dead not in u:
                assert v >= 0
            gains[M, c] += v
    assert count["danger"] <= 2*h and (bare or count["drops"] >= 2*m)
    assert all(x >= (2*g if bare else 2) for x in gains.values())
    stats.update(count)
    stats["assignments"] += 1
    stats["prices"] += len(keys)
    return count


def batch(n, cases):
    stats = Counter()
    for links in cases:
        stats["graphs"] += 1
        signs = [b for b in labels(frozenset(links)) if b]
        if not signs:
            continue
        adj = adjacency(n, links)
        cycles = list(cycle_list(adj))
        moves = [(x, list(cycle_list(x[2]))) for x in outcomes(n, links)]
        for bits in signs:
            inspect(n, links, adj, bits, moves, cycles, stats)
    print(n, dict(stats), flush=True)


def branches(r, common):
    g = set(rim([0, 1, 2, 3]))
    n = 4
    if common:
        c, d = 4, 5
        n += 2
    for _ in range(r):
        if not common:
            c, d = n, n+1
            n += 2
        x, ear = n, n+1
        n += 2
        for a, b in [(0, c), (c, x), (x, d), (1, d), (c, ear), (x, ear)]:
            g.add(edge(a, b))
    # For larger tests obtain g and m from the two-layer BFS.
    # Compute over all endpoints of currently marked links. When
    # marking just one edge, only the first endpoint is needed.
    marks = {(0, 1)}
    def measure(adj, signs):
        roots = set(chain.from_iterable(signs))
        values = [product_graph(adj, signs, i) for i in roots]
        length = min(x for x, _ in values)
        if len(signs) == 1:
            assert values[0] == values[1] and values[0][1] % 2 == 0
            return length, values[0][1]//2
        total = sum(k for d, k in (product_graph(adj, signs, i)
                    for i in range(len(adj)) if adj[i]) if d == length)
        assert total % (2*length) == 0
        return length, total//(2*length)
    assert measure(adjacency(n, g), marks) == (4, 1)
    counts = Counter()
    for dead, out, adj, parents in outcomes(n, g):
        birth = dead is None
        sign = after(g, out, marks, n if birth else dead, parents[0], birth)
        t = measure(adj, sign)
        counts[birth, t] += 1
        if not birth and t == (4, 2):
            assert dead >= 4
    print("paths", r, common, dict(counts), flush=True)
    assert counts[True, (5, 1)] + sum(a for (b, (k, m)), a in counts.items()
                                     if b and k == 5 and m > 1) == (4 if common else 4*r)
    assert counts[False, (4, 2)] >= r
    assert not common or counts[False, (4, 2)] == r


if __name__ == "__main__":
    if sys.argv[1] == "held":
        for n in (6, 7):
            batch(n, [g for g, _ in connected(n)[n].classes.values()])
    elif sys.argv[1] == "paths":
        for r in (3, 8, 32):
            for common in (True, False):
                branches(r, common)
    else:
        for n in (4, 5):
            batch(n, graphs(n))
