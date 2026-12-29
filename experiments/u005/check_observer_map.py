"""U-005a.26. Ordinary distance layers, parity path counts and all-source envelope."""
from collections import Counter
import sys

from check_return_length import assignments, cycle_list, product_graph
from check_inverse_drift import adjacency, edge, graphs, distances_from


def middle(adj, marks, root):
    n = len(adj)
    d, ways = [-1]*n, [[0, 0] for _ in adj]
    d[root] = 0
    ways[root][0] = 1
    queue = [root]
    for u in queue:
        for v in adj[u]:
            if d[v] == -1:
                d[v] = d[u]+1
                queue.append(v)
            if d[v] == d[u]+1:
                a = edge(u, v) in marks
                ways[v][a] += ways[u][0]
                ways[v][1-a] += ways[u][1]
    counts = Counter()
    for u in queue:
        p, q = ways[u]
        if p*q:
            counts[2*d[u]] += 2*p*q
        for v in adj[u]:
            if d[u] == d[v]:
                a = edge(u, v) in marks
                w = p*ways[v][1-a]+q*ways[v][a]
                if w:
                    counts[2*d[u]+1] += w
    if not counts:
        return None, 0
    return min(counts), counts[min(counts)]


def check(n, links, c):
    adj = adjacency(n, links)
    cycles = list(cycle_list(adj))
    c["graphs"] += 1
    for marks in assignments(links, cycles):
        c["signs"] += 1
        r = [middle(adj, marks, h) for h in range(n)]
        for h, outcome in enumerate(r):
            assert outcome == product_graph(adj, marks, h)
            c["checks"] += 1
        if not marks:
            continue
        odd = [path for row, path in cycles if len(row & marks) % 2]
        g = min(map(len, odd))
        centers = {v for path in odd if len(path) == g for v in path}
        assert centers == {v for v, (l, w) in enumerate(r) if l == g}
        c["finite"] += n
        remainder = {}
        for h, (l, w) in enumerate(r):
            lengths = distances_from(adj, h)
            dist = min(lengths[v] for v in centers)
            assert g <= l <= g+2*dist
            c["odd"] += l % 2
            c["strict"] += l < g+2*dist
            c["minimum"] += l == g
            # Peel shortest walks that return along their first link.
            residual = w-sum(r[u][1] for u in adj[h] if r[u][0]+2 == l)
            assert residual >= 0 and residual % 2 == 0
            c["peeled"] += residual < w
            c["mixed"] += 0 < residual < w
            remainder[h] = residual
        for h, (l, w) in enumerate(r):
            d = distances_from(adj, h)
            paths = {h: 1}
            for v in sorted(d, key=d.get)[1:]:
                paths[v] = sum(paths[u] for u in adj[v] if d[u]+1 == d[v])
            assert l == min(2*d[v]+r[v][0] for v in d if remainder[v])
            assert w == sum(paths[v]*remainder[v] for v in d if 2*d[v]+r[v][0] == l)


def batch(label, n, inputs):
    c = Counter()
    for links in inputs:
        check(n, links, c)
    assert c["checks"] >= n and c["checks"] == c["signs"]*n
    print(label, *(c[k] for k in ("graphs", "signs", "checks", "finite", "minimum",
                                   "odd", "strict", "peeled", "mixed")), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    ceiling = int(sys.argv[1])
    assert ceiling in (5, 6)
    print("size graphs fields checks finite minimum odd strict peeled mixed")
    for n in range(1, ceiling+1):
        batch(n, n, graphs(n))
    if ceiling == 6:
        ring = {(0, 1), (1, 2), (2, 3), (0, 3)}
        batch("ear", 5, [ring | {(0, 4), (1, 4)}])
        batch("two", 8, [ring | {(0, 4), (4, 5), (5, 6), (6, 7), (0, 7)}])
        batch("mixed", 9, [ring | {(0, 4), (4, 5), (5, 6), (6, 7), (7, 8), (0, 8)}])
        batch("stem", 18, [ring | {(i, i+1) for i in range(3, 17)}])
        batch("parallel", 9, [{(u, v) for u in range(2) for v in range(2, 9)}])
