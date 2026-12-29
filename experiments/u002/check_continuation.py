"""U-002b.08. A square always has a continuation after its own selected birth."""
from collections import Counter
from itertools import combinations
import sys

from check_circumference import adjacency, connected, graphs, rim, edge
from check_tip import slide, expected
from check_minimum import after


def choices(n, g, strong):
    a = adjacency(n, g)
    tri = [sum(x in a[y] for x, y in combinations(row, 2)) for row in a]
    for t, row in enumerate(a):
        if len(row) != 3 or tri[t] != 1:
            continue
        p, q = next((p, q) for p, q in combinations(row, 2) if q in a[p])
        u, = row-{p, q}
        for x, y in [(p, q), (q, p)]:
            if strong and tri[x] < 2:
                continue
            for v in a[x] & a[u] - {t}:
                yield t, x, y, u, v


def change(n, g, role):
    t, x, y, u, v = role
    return slide(g, n, u, v, t), (n, t, u, v, x)


def census(n, cases):
    witness = None
    stats = Counter()
    for g in cases:
        stats["graphs"] += 1
        for strong in (False, True):
            roles = list(choices(n, g, strong))
            for r in roles:
                stats["strong" if strong else "weak"] += 1
                t, x, y, u, v = r
                old = {t, x, u, v}
                marks = {edge(t, u)}
                if strong:
                    new, _ = change(n, g, r)
                    for other in roles:
                        if other[0] == t:
                            continue
                        stats["competitors"] += 1
                        if other not in set(choices(n+1, new, True)):
                            stats["interrupted"] += 1
                            if not witness:
                                witness = sorted(g), r, other
                graph = g
                for k in range(n, n+4):
                    t, x, y, u, v = r
                    assert len(rim([t, u, v, x]) & marks) % 2
                    new, r = change(k, graph, r)
                    assert r in set(choices(k+1, new, strong))
                    marks = after(graph, new, marks, k, u, True)
                    graph = new
                t, x, y, u, v = r
                assert len(rim([t, u, v, x]) & marks) % 2
                assert not old & {t, u, v, x}
    print(n, dict(stats), witness, flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "held":
        for n in (6, 7):
            census(n, [g for g, _ in connected(n)[n].classes.values()])
        for n in (11, 32, 256):
            g = expected(n)
            a, b = [list(choices(n, g, s)) for s in (False, True)]
            print("strip", n, len(a), len(b), a, b)
            assert len(a) > len(b) == 1
    else:
        for n in (4, 5):
            census(n, graphs(n))
