"""U-002a.16. Count immediate repairs and check restored-link closure."""
from collections import Counter
from itertools import combinations
import sys

from check_circumference import adjacency, connected, edge, graphs, rim
from check_distinct import births, deaths
from check_minimum import after, minimum


def account(n, g, bits, with_births):
    a = adjacency(n, g)
    assert minimum(a, bits) == 5
    state = frozenset(range(n)), frozenset(g)
    z = sum(len(row)*max(1, len(row)-1)
            -sum(int(edge(u, v) in g) for u, v in combinations(row, 2)) for row in a)
    if with_births:
        moves = births(state, n)
        assert z == len(moves)
        for (_, links), parents in moves.items():
            new = adjacency(n+1, links)
            for p in parents:
                sign = after(g, links, bits, n, p, True)
                assert minimum(new, sign) >= 5
    answers = set()
    erase = deaths(state)
    for (live, links), parents in erase.items():
        dead, = state[0]-live
        new = adjacency(n, links)
        added, = links-g
        u, v = added
        for p in parents:
            sign = after(g, links, bits, dead, p, False)
            closes = any(len(sign & rim([u, v, b, a])) % 2 for a in new[u]-{v}
                         for b in new[v]-{u} if b in new[a])
            assert closes == (minimum(new, sign) == 4)
            if closes:
                answers.add((dead, added))
    return answers, z+len(erase)


def pair(n, graph, u, v, y, with_births=False):
    w = n
    base = (graph-{edge(u, v)}) | {edge(u, w), edge(v, w)}
    bits = {edge(v, w)}
    x, zx = account(n+1, base, bits, with_births)
    z, zz = account(n+1, base | {edge(w, y)}, bits, with_births)
    assert x | {(w, edge(u, v))} <= z and (w, edge(u, v)) not in x
    return len(x), len(z), zx, zz


def census(n, cases):
    stats = Counter()
    witness = None
    for graph in cases:
        stats["graphs"] += 1
        a = adjacency(n, graph)
        for u in range(n):
            for v in a[u]:
                if a[u] & a[v]:
                    continue
                left = {x for x in a[u]-{v} if a[x] & (a[v]-{u})}
                if not left:
                    continue
                for y in a[u]-{v}-left:
                    row = pair(n, graph, u, v, y, n <= 5)
                    x, z, zx, zz = row
                    stats["pairs"] += 1
                    stats["extra"] += z > x+1
                    stats["reversal"] += z*zx < x*zz
                    stats["no_external"] += x == 0
                    if z > x+1 and not witness:
                        witness = sorted(graph), (u, v, y), row
    print(n, dict(stats), "extra example", witness, flush=True)
    return stats


def held():
    for n in (6, 7):
        census(n, [g for g, _ in connected(n)[n].classes.values()])
    print("leaf", pair(5, rim([0, 1, 2, 3]) | {(0, 4)}, 0, 1, 4))
    print("longer", pair(7, rim([0, 1, 2, 3]) | rim([0, 1, 4, 5, 6]), 0, 1, 6))
    for r in (3, 6, 7, 8, 12):
        g = {(0, 1), (0, 2)}
        n = 3
        for _ in range(r):
            a, b, t = n, n+1, n+2
            g.update([(0, a), (a, b), (1, b), (a, t), (b, t)])
            n += 3
        g.update((2, j) for j in range(n, n+2*r-1))
        x, z, zx, zz = pair(n+2*r-1, g, 0, 1, 2)
        print("hub", r, x, z, zx, zz, z*zx-x*zz, flush=True)
        assert (x, z) == (2*r, 2*r+1)
        assert zx == 6*r*r+19*r+3 and zz-zx == 4*r+3
        assert (z*zx < x*zz) == (r >= 7)


if __name__ == "__main__":
    if sys.argv[1] == "held":
        held()
    else:
        for n in (4, 5):
            census(n, graphs(n))
