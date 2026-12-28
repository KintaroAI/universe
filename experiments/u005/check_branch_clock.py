"""Compare seven graph and path weights with explicit small graph rewrites."""
from fractions import Fraction as F
from itertools import combinations
from math import isclose
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"u001"))
from check_inverse import recoveries
from check_inverse_drift import adjacency, graphs, splits
from check_rewrites import distances, merge


def exact(n, edges):
    old = distances(range(n), edges)
    adj = adjacency(n, edges)
    pairs = list(combinations(range(n), 2))
    B = C = 0
    M = F(0)
    counts = {p: [F(0), 0, 0, F(0)] for p in pairs}
    for v in range(n):
        weight = F(1, max(1, len(adj[v])-1))
        for _, _, updated in splits(edges, v, n):
            B += 1
            d = distances(range(n+1), updated)
            for p in pairs:
                a, b = p
                if d[a][b] > old[a][b]:
                    counts[p][0] += weight
                    counts[p][1] += 1
        for w in adj[v]:
            if recoveries(edges, v, w):
                C += 1
                M += weight
                d = distances(set(range(n))-{w}, merge(edges, v, w))
                for p in pairs:
                    a, b = p
                    if d[v if a == w else a][v if b == w else b] < old[a][b]:
                        counts[p][2] += 1
                        counts[p][3] += weight
    total = [F(0)]*4
    for p in pairs:
        for i, x in enumerate(counts[p]):
            total[i] += x*(2 if 0 in p else 1)
        yield B, C, M, *counts[p]
    yield B, C, M, *total


def verify(binary):
    cases, answers = [], []
    for n in range(2, 6):
        for links in graphs(n):
            cases.append(f"{n} {len(links)}\n"+"".join(f"{u} {v}\n" for u, v in sorted(links)))
            answers.extend(exact(n, links))
    actual = subprocess.check_output([binary, "branch"], input="".join(cases), text=True).splitlines()
    assert len(actual) == len(answers)
    for line, expected in zip(actual, answers):
        values = list(map(float, line.split()))
        assert len(values) == len(expected)
        assert all(isclose(x, float(y), abs_tol=1e-12, rel_tol=0)
                   for x, y in zip(values, expected)), (line, expected)
    print(len(cases), "graphs", len(answers), "queries times seven coefficients matched")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    verify(sys.argv[1])
