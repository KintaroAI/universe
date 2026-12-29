"""A deterministic sliding square. Check against current adjacency only."""
from collections import Counter
from itertools import combinations
from random import Random
import sys

from check_circumference import adjacency, edge, rim
from check_minimum import after


def expected(n):
    return {(u, u+d) for d in (3, 4) for u in range(n-d)} | {(x, x+1) for x in range(n-4, n-1)}


def actions(adj):
    tri = [sum(x in adj[y] for x, y in combinations(row, 2)) for row in adj]
    result = []
    for t, row in enumerate(adj):
        if len(row) != 3 or tri[t] != 1:
            continue
        x, y = next((x, y) for x, y in combinations(row, 2) if x in adj[y])
        if tri[x] == 1:
            x, y = y, x
        if (tri[x], tri[y]) != (2, 1):
            continue
        u, = row-{x, y}
        for v in adj[u] & adj[x]:
            if tri[v] == 2:
                result.append((u, v, t))
    return result


def near(adj, marks):
    odd = set()

    def walk(path, parity):
        v = path[-1]
        for u in adj[v]:
            bit = parity ^ (edge(v, u) in marks)
            if u == path[0] and bit:
                odd.add(rim(path))
            elif len(path) < 5 and u > path[0] and u not in path:
                walk(path+[u], bit)
    for i in range(len(adj)):
        walk([i], False)
    n = len(adj)
    shortest = {r for r in odd if len(r) <= 4}
    assert shortest == {rim(list(range(n-4, n)))}
    sites = {v for row in odd for pair in row for v in pair}
    assert len(sites) <= 20
    return len(sites), len(odd)-1


def slide(g, n, u, v, t):
    assert edge(u, v) in g and edge(u, t) in g
    return (g-{edge(u, v)}) | {(x, n) for x in [u, v, t]}


def run():
    g = set(rim([0, 1, 2, 3]))
    marks = {(0, 3)}
    counts = Counter()
    for n in range(4, 257):
        assert g == expected(n)
        adj = adjacency(n, g)
        choice = n-4, n-3, n-1
        if n >= 11:
            assert actions(adj) == [choice], (n, actions(adj))
        assert marks == {e for e in g if {i % 4 for i in e} == {0, 3}}
        counts[near(adj, marks)] += 1
        new = slide(g, n, *choice)
        marks = after(g, new, marks, n, choice[0], True)
        g = new
    print("through 256", dict(counts))


def held():
    rng = Random(92)
    for n in (11, 32, 257, 4096, 16384):
        g = expected(n)
        marks = {e for e in g if {i % 4 for i in e} == {0, 3}}
        pair = near(adjacency(n, g), marks)
        for _ in range(8):
            ids = list(range(n))
            rng.shuffle(ids)
            h = {edge(ids[a], ids[b]) for a, b in g}
            chosen, = actions(adjacency(n, h))
            assert chosen == (ids[-4], ids[-3], ids[-1])
            ids.append(n)
            assert slide(h, n, *chosen) == {edge(ids[a], ids[b]) for a, b in expected(n+1)}
        print("permutations", n, pair, 8, flush=True)


def attachments():
    for n in (11, 32):
        g = expected(n)
        move = (n-4, n-3, n-1)
        stall = []
        for j in range(n):
            got = actions(adjacency(n+1, g | {(j, n)}))
            if not got:
                stall.append(j)
            else:
                assert got == [move]
        assert n-1 in stall and 0 not in stall
        pair = g | {(a+n, b+n) for a, b in g} | {(0, n)}
        moves = actions(adjacency(2*n, pair))
        assert moves == [move, tuple(u+n for u in move)]
        print("leaves", n, "stall", stall, "two strips", moves)


if __name__ == "__main__":
    if sys.argv[1] == "held":
        held()
        attachments()
    else:
        run()
