"""U-002b.07. Worst vote weights for changing a finite set of minima."""
from collections import Counter
from fractions import Fraction as Q
from math import factorial
import sys

from check_circumference import adjacency, connected, cycle_list, edge, graphs, outcomes, rim
from check_fan import labels
from check_minimum import after
from check_reselect import static, ratio


def verify(n, graph, choices, stats):
    adj = adjacency(n, graph)
    cycles = list(cycle_list(adj))
    moves = [(c, list(cycle_list(c[2]))) for c in outcomes(n, graph)]
    for bits in choices:
        if not bits:
            continue
        stats["tests"] += 1
        start, near, paths = static(adj, bits, cycles)
        _, g, m, h = start
        for b in (1, 3):
            N = factorial(h)
            scale = N+(N+1)*3*h*b
            net = a = 0
            for (dead, links, new, parents), rings in moves:
                birth = dead is None
                sign = after(graph, links, bits, n if birth else dead, parents[0], birth)
                val = static(new, sign, rings)
                diff = val is None or set(map(frozenset, paths)) != set(map(frozenset, val[2]))
                gain = ratio(start, val[0] if val else None, h, 3*h*b+1)
                p = Q(N**(3*h*b+1), m**(3*h*b+1)) / (1+int(n == g))
                p *= ((3*h*b+2)*N**(3*h*b+1))**(g-4)
                slack = 2*scale*gain*p-int(diff)
                if birth:
                    removed, = graph-links
                    y = next(iter(new[n]-set(removed)), -1)
                    row = [any(y in e for e in r) for r in paths if removed in r]
                    d = row.count(False)
                    if not any(row):
                        assert slack >= 0
                    low = max(Q(1, len(adj[x])) for x in parents)
                    a += low*d/m
                    if diff:
                        assert row
                else:
                    assert not diff or dead in near
                    low = 0
                net += slack*(low if slack >= 0 else b)
                stats["prices"] += 1
                stats["change"] += diff
                stats["negative"] += slack < 0
            assert net >= 0 and (n == g or 3*a >= 2)
            stats["bound"] += 1


def batch(n, cases):
    stats = Counter()
    for graph in cases:
        stats["graphs"] += 1
        verify(n, graph, labels(frozenset(graph)), stats)
    print(n, dict(stats), flush=True)


def held():
    batch(6, [g for g, _ in connected(6)[6].classes.values()])
    stats = Counter()
    g = set(rim([0, 1, 2, 3])) | {(0, 4), (1, 5)}
    for x in (6, 8, 10):
        g.update([(4, x), (5, x), (4, x+1), (x, x+1)])
    verify(12, g, [{(0, 1)}], stats)
    print("junction", dict(stats), flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "held":
        held()
    else:
        for n in (4, 5):
            batch(n, graphs(n))
