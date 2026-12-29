"""U-002a.09. Direct checks of loop tests from each site's neighbor components."""
from collections import Counter
from itertools import combinations
from math import comb, factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u005"))
from check_inverse_drift import adjacency, edge, graphs
from check_detailed_balance import connected
from reachability import construct, verify
from check_return_length import cycle_list


def components(adj, subset):
    rest = set(subset)
    while rest:
        q = [rest.pop()]
        for x in q:
            for y in adj[x] & rest:
                q.append(y)
                rest.remove(y)
        yield q


def rank(rows):
    basis = {}
    for v in rows:
        while v:
            j = v.bit_length()
            if j not in basis:
                basis[j] = v
                break
            v ^= basis[j]
    return len(basis)


def shortest(adj, h, groups):
    # First meeting of breadth-first waves from different parts, omitting h.
    q = [v for group in groups for v in group]
    d = {v: 1 for v in q}
    label = {v: j for j, group in enumerate(groups) for v in group}
    best = None
    for u in q:
        for v in adj[u]-{h}:
            if v not in d:
                label[v], d[v] = label[u], d[u]+1
                q.append(v)
            elif label[v] != label[u]:
                cost = d[u]+1+d[v]
                best = min(best, cost) if best else cost
    return best


def check(n, links):
    stats = Counter(inputs=1)
    adj = adjacency(n, links)
    bit = {e: 1 << i for i, e in enumerate(sorted(links))}
    sites = range(n)
    boundary = lambda u, group: sum(bit[edge(u, v)] for v in group)
    triangles = [bit[a, b] | bit[a, c] | bit[b, c]
                 for a, b in links for c in adj[a] & adj[b] if c > b]
    bare = [bit[a, b] for a, b in links if not adj[a] & adj[b]]
    faces = rank(triangles)
    holes = len(links)-n+1-faces
    cuts = [boundary(u, adj[u]) for u in sites]
    assert rank(cuts) == n-1
    groups = [list(components(adj, adj[u])) for u in sites]
    signs, index = [], {}
    local, distance = [], []
    for h, parts in enumerate(groups):
        row = []
        for part in parts:
            for v in part:
                index[h, v] = len(signs)
            row.append(boundary(h, part))
            signs.append(row[-1])
        # Direct check every possible subset of incident edges.
        valid = {0}
        for r in row:
            valid |= {r ^ u for u in valid}
        choices = {0}
        for v in adj[h]:
            choices |= {bit[edge(h, v)] ^ u for u in choices}
        assert valid == {x for x in choices if all(not (x & t).bit_count() % 2 for t in triangles)}
        separate = len(list(components(adj, set(sites)-{h})))
        k = len(parts)-separate
        assert k == rank(cuts+row)-(n-1)
        local.append(k)
        distance.append(shortest(adj, h, parts))
        stats["active"] += k > 0
        stats["assignments"] += len(choices)

    p = len(signs)
    resolved = {edge(index[u, v], index[v, u]) for u, v in links}
    k = len(list(components(adjacency(p, resolved), range(p))))
    visible = p-k-n+1
    assert visible == rank(cuts+signs)-(n-1)
    assert holes-visible == len(resolved)-p+k-faces
    weaker = rank(cuts+bare)-(n-1)
    assert 0 <= weaker <= visible <= holes
    stats.update(holes=holes, visible=visible, missed=holes-visible, bare=weaker)
    if visible < holes:
        # Look for the required dense subgraph even if total density is low.
        assert any(sum(u in group and v in group for u, v in links) >= 2*size
                   for size in range(5, n+1) for group in combinations(sites, size))
        stats["gap"] += 1
    best = [None]*n
    residual = triangles.copy()
    local_values = [[] for _ in sites]
    for circuit, seq in cycle_list(adj):
        r = sum(bit[e] for e in circuit)
        tests = 0
        for i, v in enumerate(seq):
            left, right = index[v, seq[i-1]], index[v, seq[(i+1) % len(seq)]]
            if left != right:
                tests += 1
                local_values[v].append((1 << left) | (1 << right))
                best[v] = min(best[v] or n, len(seq))
        nonzero = rank(triangles+[r]) > faces
        assert not tests or nonzero
        if any(r & e for e in bare):
            assert tests >= 2
        if not tests:
            residual.append(r)
        stats["cycles"] += 1
        stats["silent"] += nonzero and not tests
    assert best == distance and local == list(map(rank, local_values))
    # A resolved simple cycle need not project to a simple circuit.
    assert rank(residual)-faces <= holes-visible
    return stats


def show(label, n, sets):
    total = Counter()
    for links in sets:
        total.update(check(n, links))
    print(label, *(total[k] for k in FIELDS), flush=True)
    return total


def labeled(n):
    # Subtract disconnected graphs by the component containing site zero.
    return 2**comb(n, 2)-sum(comb(n-1, k-1)*labeled(k)*2**comb(n-k, 2) for k in range(1, n))


def held():
    layers = connected(7)
    for n, layer in layers.items():
        assert sum(factorial(n)//aut for _, aut in layer.classes.values()) == labeled(n)
    cases = [links for links, _ in layers[7].classes.values()]
    results = show("seven", 7, cases)
    print("labeled", labeled(7))
    assert results["missed"] > 0
    ear = {edge(i, (i+1) % 4) for i in range(4)}
    ear |= {(v, i+4) for i in range(4) for v in [i, (i+1) % 4]}
    r = show("ears", 8, [ear])
    assert r["visible"] == 1 and r["bare"] == 0
    for k in (6, 7, 8, 12):
        ring = {edge(i, (i+j) % k) for j in (1, 2) for i in range(k)}
        r = show("ring"+str(k), k, [ring])
        assert r["visible"] == 0 and r["missed"] == int(k >= 7)
        if k >= 7:
            path = construct(k, ring)
            verify(path)
            print("from one, changes and peak", len(path)-1, max(n for n, _ in path))
    r = show("leaf", 8, [set(combinations(range(7), 2)) | {(6, 7)}])
    assert not r["holes"]


FIELDS = "inputs assignments active cycles holes visible bare missed gap silent".split()
if __name__ == "__main__":
    print("size", *FIELDS)
    if sys.argv[1] == "held":
        held()
    else:
        for size in range(1, int(sys.argv[1])+1):
            show(size, size, graphs(size))
