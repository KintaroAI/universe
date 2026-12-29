"""U-005b.01. Test connectivity, local continuity and uniqueness on finite degrees."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_inverse_drift import adjacency, distances_from, graphs, splits
from reachability import grow, connect, verify


def sectors():
    # Verify a path from every graph at fixed D to a common representative
    # at its size, and grow that representative to the next larger size.
    # Paths for all unordered pairs are concatenations of these witnesses.
    groups = defaultdict(lambda: defaultdict(list))
    for n in range(3, 6):
        for edges in graphs(n):
            groups[2*n-len(edges)][n].append((n, edges))
    pairs = steps = 0
    for deficit, layers in groups.items():
        total = sum(map(len, layers.values()))
        pairs += total*(total-1)//2
        root = None
        for n, layer in sorted(layers.items()):
            current = layer[0]
            for other in layer[1:]+([root] if root else []):
                path = [other]
                grow(path, n)
                connect(path, current)
                assert path[-1] == current
                assert max(s for s, g in path) <= n+1
                assert all(2*s-len(g) == deficit for s, g in path)
                verify(path)
                steps += len(path)-1
            root = current
    print("sectors, unordered pairs, verified steps", len(groups), pairs, steps)


def census(n, edges):
    adj = adjacency(n, edges)
    feature = Counter(tuple(sorted((len(adj[a]), len(adj[b])))) for a, b in edges)
    feature["triangles"] = sum(len(adj[a] & adj[b]) for a, b in edges)//3
    feature["bridges"] = sum(b not in distances_from(adjacency(n, edges-{(a, b)}), a)
                             for a, b in edges)
    return feature


def rank(rows):
    pivots = {}
    for values in rows:
        row = list(values)
        for j in range(len(row)):
            y = row[j]
            if not y:
                continue
            if j not in pivots:
                pivots[j] = row
                break
            base = pivots[j]
            x = base[j]
            h = gcd(x, y)
            row = [a*(x//h)-b*(y//h) for a, b in zip(row, base)]
    return len(pivots)


def fixtures(cap):
    # All trees have v=0, x=1, y=2. When y has at least two
    # neighbors, let its other neighbor z=3 have arbitrary degree.
    for c in range(1, cap):
        for d in range(1, cap+1 if c > 1 else 2):
            g = {(0, 1), (0, 2)}
            g.update((2, i) for i in range(3, c+2))
            g.update((3, i) for i in range(c+2, c+1+d))
            n = c+1+d
            yield n, g, next(h for x, y, h in splits(g, 0, n) if (x, y) == (1, 2))


def system(cap):
    names = [e for e in combinations_with_replacement(range(1, cap+1), 2) if e != (1, 1)]
    expected = [Fraction(4-i, i)+Fraction(4-j, j) for i, j in names]+[0, 0]
    names += ["triangles", "bridges"]
    rows = set()

    def difference(n, g, h):
        a, b = census(n, g), census(n+1, h)
        assert all(key in names for key in a.keys() | b.keys())
        return tuple(b[k]-a[k] for k in names)

    for n, g, h in fixtures(cap):
        rows.add(difference(n, g, h))
    for g in [{(0, 1), (0, 2), (0, 3), (2, 3)},
              {(0, 1), (0, 2), (0, 3), (1, 3)}]:
        h = next(h for x, y, h in splits(g, 0, 4) if (x, y) == (1, 2))
        rows.add(difference(4, g, h))
    assert all(sum(a*b for a, b in zip(row, expected)) == 0 for row in rows)
    r = rank(rows)
    assert r == len(names)-1
    path = {(0, 1), (1, 2)}
    rows.add(difference(3, path, next(splits(path, 0, 3))[2]))
    assert rank(rows) == len(names)
    print("degree, unknowns, ordinary rank, with fallback", cap, len(names), r, rank(rows))


def continuity():
    counts = Counter()
    for n in range(1, 6):
        for g in graphs(n):
            before = [4-len(row) for row in adjacency(n, g)]+[0]
            for v in range(n):
                for x, y, h in splits(g, v, n):
                    after = [4-len(row) for row in adjacency(n+1, h)]
                    difference = [a-b for a, b in zip(after, before)]
                    prediction = [0]*(n+1)
                    if y is not None:
                        prediction[n], prediction[y] = 1, -1
                        counts["shared"] += 1
                        # 3-degree would change by minus one.
                        assert sum(after)-(n+1) == sum(before)-n-1
                    elif x is not None:
                        prediction[n] = 2
                        counts["fallback"] += 1
                    else:
                        prediction[n], prediction[v] = 3, -1
                        counts["singleton"] += 1
                    assert prediction == difference
    print(counts)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    sectors()
    continuity()
    for k in range(3, 13):
        system(k)
