"""U-002a.14-15. Direct tests of readable sets and pooling old assignments."""
from collections import Counter
from itertools import chain, combinations
import sys

from check_circumference import adjacency, outcomes, connected, graphs, cycle_list, rim
from check_fan import labels
from check_minimum import after
from check_reselect import ratio
from check_return_length import product_graph, tree
from check_return_bound import distances


def visits(adj, graph, bits):
    roots = set(chain.from_iterable(bits))
    pairs = distances({e: int(e in bits) for e in graph})
    use = {i: pairs[i] for i in roots}
    return [1+min(use[u][x, 0]+use[v][x, 0] for u, v in bits) for x in range(len(adj))]


def verify(adj, detect, d, costs, stats, subsets=True):
    n = len(adj)
    g = min(costs)
    assert g == min(map(len, detect))
    assert g >= 4
    for i in range(n):
        needed = min(max(d[i][j] for j in path) for path in detect)
        assert needed == costs[i]//2
        stats["roots"] += 1
        stats["off"] += costs[i] == g+1 and needed == g//2
    for path in detect:
        if len(path) != g:
            continue
        for x, u in enumerate(path):
            for y, v in enumerate(path):
                assert d[u][v] == min(abs(y-x), g-abs(y-x))
        stats["isometric"] += 1
    if subsets:
        least = n
        sets = [set(path) for path in detect]
        for k in range(g, n+1):
            for vertices in combinations(range(n), k):
                if any(c.issubset(vertices) for c in sets):
                    least = min(least, max(d[u][v] for u, v in combinations(vertices, 2)))
                    stats["sets"] += 1
        assert least == g//2


def census(n, cases):
    stats = Counter()
    for graph in cases:
        stats["graphs"] += 1
        adj = adjacency(n, graph)
        signs = [b for b in labels(frozenset(graph)) if b]
        if not signs:
            continue
        rings = list(cycle_list(adj))
        d = [tree(adj, set(), i)[0] for i in range(n)]
        odd = {}
        pooled = [2*n]*n
        for bits in signs:
            costs = [product_graph(adj, bits, x)[0] for x in range(n)]
            flipped = bits ^ {(u, v) for u, v in graph if (u+v) % 2}
            assert visits(adj, graph, bits) == visits(adj, graph, flipped) == costs
            detect = [p for edges, p in rings if len(edges & bits) & 1]
            verify(adj, detect, d, costs, stats)
            odd.update({rim(p): p for p in detect})
            pooled = [min(x, y) for x, y in zip(pooled, costs)]
            stats["signs"] += 1
        verify(adj, list(odd.values()), d, pooled, stats)
        stats["pooled"] += 1
    print(n, dict(stats), flush=True)


def prepared():
    stats = Counter()
    for k in (4, 5, 12, 13):
        n = k+4
        graph = rim(list(range(k))) | {(i-1, i) for i in range(k, n)}
        adj = adjacency(n, graph)
        d = [tree(adj, set(), i)[0] for i in range(n)]
        costs = visits(adj, graph, {(0, 1)})
        assert costs == [k]*k+[k+2*j for j in range(1, 5)]
        verify(adj, [list(range(k))], d, costs, stats, False)
    g = rim([0, 1, 2, 3]) | rim([0, 1, 4, 5, 6])
    adj = adjacency(7, g)
    costs = visits(adj, g, {(0, 1)})
    assert costs == [4, 4, 4, 4, 5, 5, 5]
    d = [tree(adj, set(), i)[0] for i in range(7)]
    verify(adj, [[0, 1, 2, 3], [0, 1, 4, 5, 6]], d, costs, stats)
    print("prepared", dict(stats), flush=True)


def pool(cycles, fields, n):
    detect = [p for edges, p in cycles if any(len(edges & b) % 2 for b in fields)]
    g = min(map(len, detect))
    m = sum(len(p) == g for p in detect)
    sites = {v for r in detect if len(r) <= g+1 for v in r}
    return (n, g, m, len(sites)), sites, [rim(p) for p in detect if len(p) == g]


def dynamic(n, cases):
    stats = Counter()
    for graph in cases:
        stats["graphs"] += 1
        adj = adjacency(n, graph)
        signs = [b for b in labels(frozenset(graph)) if b]
        if not signs:
            continue
        start, near, shortest = pool(list(cycle_list(adj)), signs, n)
        _, g, m, h = start
        gain = drops = 0
        for dead, out, new, parents in outcomes(n, graph):
            rings = list(cycle_list(new))
            answers = []
            birth = dead is None
            for parent in parents:
                forms = [after(graph, out, b, n if birth else dead, parent, birth) for b in signs]
                surviving = [b for b in forms if not any(len(row) == 3 and len(row & b) % 2
                                                         for row, _ in rings)]
                assert not birth or len(surviving) == len(signs)
                if 0 < len(surviving) < len(signs):
                    stats["partial"] += 1
                val = pool(rings, surviving, n+1 if birth else n-1)[0] if surviving else None
                answers.append(val)
                stats["parents"] += 1
            assert len(set(answers)) == 1
            t = ratio(start, val, h, h+1)
            gain += t
            if birth:
                removed, = graph-out
                y = next(iter(new[n]-set(removed)), -1)
                d = sum(removed in r and not any(y in e for e in r) for r in shortest)
                assert t*m >= (h+1)*d and val[1] == g+(d == m)
                assert d == m or val[2] == m-d
                drops += d
            elif dead not in near:
                assert t >= 0
            stats["changes"] += 1
        assert gain >= 2 and (n == g or drops >= 2*m)
        stats["pools"] += 1
    print("dynamic", n, dict(stats), flush=True)
    return stats


if __name__ == "__main__":
    if sys.argv[1] == "held":
        for n in [6, 7]:
            cases = [g for g, _ in connected(n)[n].classes.values()]
            if n == 6:
                assert dynamic(n, cases)["partial"] > 0
            census(n, cases)
        prepared()
    else:
        for n in [4, 5]:
            dynamic(n, graphs(n))
            census(n, graphs(n))
