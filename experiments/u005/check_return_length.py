"""U-005a.25. Compare rooted odd walk length, counts and independent formulas."""
from collections import Counter
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_inverse_drift import adjacency, edge, graphs


def product_graph(adj, marks, h):
    """Lift with parity as an explicit second coordinate."""
    start = h, 0
    dist = {start: 0}
    paths = {start: 1}
    q = [start]
    for u, bit in q:
        if (u, bit) == (h, 1):
            return dist[u, bit], paths[u, bit]
        for v in adj[u]:
            nxt = v, bit ^ (edge(u, v) in marks)
            d = dist[u, bit]+1
            if nxt not in dist:
                q.append(nxt)
                dist[nxt] = d
                paths[nxt] = 0
            if dist[nxt] == d:
                paths[nxt] += paths[u, bit]
    return None, 0


def direct(adj, marks, h):
    """Try every non-backtracking walk, no parity-based state merging."""
    # A minimal walk in the lift uses at most 2n-1 links.
    if not marks:
        return None, 0
    level = [([h], 0)]
    for length in range(1, 2*len(adj)):
        found = 0
        new = []
        for path, b in level:
            for v in adj[path[-1]]:
                if len(path) > 1 and v == path[-2]:
                    continue
                val = b ^ (edge(v, path[-1]) in marks)
                if v == h and val:
                    found += 1
                new.append((path+[v], val))
        if found:
            return length, found
        level = new
    return None, 0


def tree(adj, marks, h, reverse=False):
    d, p, q = {h: 0}, {h: 0}, [h]
    for u in q:
        for v in sorted(adj[u], reverse=reverse):
            if v in d:
                continue
            q.append(v)
            d[v] = d[u]+1
            p[v] = p[u] ^ (edge(u, v) in marks)
    return d, p


def score(d, p, links, marks):
    return min((d[u]+d[v]+1 for u, v in links if p[u] ^ p[v] ^ ((u, v) in marks)),
               default=None)


def cycle_list(adj):
    def step(path):
        for u in adj[path[-1]]:
            if u == path[0]:
                if len(path) > 2 and path[1] < path[-1]:
                    yield path
            elif u > path[0] and u not in path:
                yield from step(path+[u])
    for i in range(len(adj)):
        for path in step([i]):
            yield {edge(u, v) for u, v in zip(path, path[1:]+path[:1])}, path


def assignments(links, cycles):
    # Gauge fix one spanning tree built in edge order.
    component = {}
    chords = []
    for u, v in sorted(links):
        left, right = component.setdefault(u, u), component.setdefault(v, v)
        if left == right:
            chords.append((u, v))
        else:
            component = {x: (right if k == left else k) for x, k in component.items()}
    triangles = [row for row, path in cycles if len(path) == 3]
    for m in range(1 << len(chords)):
        marks = {e for i, e in enumerate(chords) if m & (1 << i)}
        if not any(len(row & marks) % 2 for row in triangles):
            yield marks


def check(n, links, rng, total, full):
    adj = adjacency(n, links)
    cycles = list(cycle_list(adj))
    total["graphs"] += 1
    for marks in assignments(links, cycles):
        total["fields"] += 1
        flips = [rng.getrandbits(1) for _ in adj]
        shifted = marks ^ {(u, v) for u, v in links if flips[u] != flips[v]}
        odd = [p for row, p in cycles if len(row & marks) % 2]
        for h in range(n):
            total["queries"] += 1
            actual = length, ways = product_graph(adj, marks, h)
            assert actual == product_graph(adj, shifted, h)
            assert (length is None) == (not marks)
            if full:
                assert direct(adj, marks, h) == actual
                total["direct"] += 1
            d, p = tree(adj, marks, h)
            cost = min((len(c)+2*min(d[v] for v in c) for c in odd), default=None)
            assert score(d, p, links, marks) == cost == length
            assert score(*tree(adj, marks, h, True), links, marks) == cost
            if length is not None:
                assert length >= 4 and ways >= 2 and ways % 2 == 0
                total["max"] = max(length, total["max"])
                total["multiple"] += ways > 2
                total["tail"] += not any(h in c for c in odd)
    for u, v in links:
        if adj[u] & adj[v]:
            continue
        d = tree(adjacency(n, links-{(u, v)}), set(), u)[0]
        length, ways = product_graph(adj, {(u, v)}, u)
        assert length == (1+d[v] if v in d else None)
        total["marked"] += 1
        total["bridge"] += v not in d


def batch(name, n, cases, full):
    rng = Random(79+n)
    total = Counter()
    for links in cases:
        check(n, links, rng, total, full)
    assert total["graphs"] > 0 and total["queries"] >= n
    print(name, *(total[k] for k in ("graphs", "fields", "queries", "direct", "marked",
                                     "bridge", "tail", "multiple", "max")), flush=True)


def fixtures(reserve):
    ring = {(0, 1), (1, 2), (2, 3), (0, 3)}
    adj = adjacency(5, ring | {(3, 4)})
    assert product_graph(adj, {(0, 1)}, 4) == (6, 2)
    assert product_graph(adj, set(), 4) == (None, 0)
    if reserve:
        long = ring | {(i, i+1) for i in range(3, 17)}
        assert product_graph(adjacency(18, long), {(0, 1)}, 17) == (32, 2)
        batch("stem", 18, [long], False)
        eight = ring | {(0, 4), (4, 5), (5, 6), (0, 6)}
        assert product_graph(adjacency(7, eight), {(0, 1), (0, 4)}, 0) == (4, 4)
        batch("eight", 7, [eight], True)
        many = {(u, v) for u in range(2) for v in range(2, 9)}
        assert product_graph(adjacency(9, many), {(0, 2)}, 0) == (4, 12)
        batch("parallel", 9, [many], False)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    stop = int(sys.argv[1])
    assert 1 <= stop <= 6
    print("size graphs fields queries direct marks bridges off-cycle tied longest")
    for size in range(1, stop+1):
        batch(size, size, graphs(size), size <= 5)
    fixtures(stop == 6)
