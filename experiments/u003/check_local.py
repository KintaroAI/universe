"""Count the symmetric source and actual contact losses without the degree rule."""
from collections import Counter
from fractions import Fraction
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_inverse_drift import adjacency, edge, graphs, splits


def verify(n, edges, results):
    adj = adjacency(n, edges)
    unit = factorial(max(map(len, adj))-1)
    source2, losses, accepted = Counter(), Counter(), Counter()

    def count(graph, removed, survivor, weight):
        for a, b in edges:
            u = survivor if a == removed else a
            v = survivor if b == removed else b
            if u == v or edge(u, v) not in graph:
                losses[a] += weight
                losses[b] += weight

    for v in range(n):
        for x, y, result in splits(edges, v, n):
            weight = unit//max(1, len(adj[v])-1)
            source2[v] += 2*weight
            count(result, None, None, weight)
        for w in adj[v]:
            merge = {edge(v if a == w else a, v if b == w else b)
                     for a, b in edges if edge(v, w) != (a, b)}
            if any(g == edges for _, _, g in splits(merge, v, w)):
                for site in (v, w):
                    accepted[site] += 1
                    source2[site] -= unit
                count(merge, w, v, unit)
    for v in range(n):
        k = len(adj[v])
        h = accepted[v]
        # All rates are expressed in multiples of 1/(4m).
        assert losses[v] == unit*(2*k+h)
        assert source2[v] == unit*(2*k-h)
        assert losses[v]+source2[v] == 4*k*unit
        if n > 2:
            assert 3*h <= 4*k and (k == 3 or h <= k)
            assert 3*source2[v] >= 2*k*unit and 3*losses[v] <= 10*k*unit
        else:
            assert h == 2 and source2[v] == 0
        results[Fraction(h, 2*k)] += 1


def main():
    for n in range(2, 7):
        results = Counter()
        for graph in graphs(n):
            verify(n, graph, results)
        print(n, "sites tested", sum(results.values()), "max", max(results),
              "attained", results[max(results)], "zero", results[0], flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    main()
