"""Verify the identity-based source and the clock potential by direct event counts."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"u001"))
from check_inverse import recoveries
from check_inverse_drift import adjacency, graphs


def increments(h):
    u = [F(0), F(0), F(1), F(1)]
    for n in range(4, h+1):
        u.append((2*u[-1]+F(2, n))/3)
    return u


def check(n, u):
    stats = Counter()
    for links in graphs(n):
        adj = adjacency(n, links)
        branches = [max(1, len(row)-1) for row in adj]
        factors = [[len(row) for row in adj], [len(row) for row in adj],
                   [len(row)*b for row, b in zip(adj, branches)]]
        losses = [[F(0)]*n for _ in range(3)]
        for w in range(n):
            for v in adj[w]:
                if recoveries(links, v, w):
                    losses[0][w] += 1
                    losses[1][w] += F(1, branches[v])
                    losses[2][w] += 1
        for i, (birth, loss) in enumerate(zip(factors, losses)):
            b, c = sum(birth), sum(loss)
            # Two directed tick channels, expressed in the same units as b,c.
            delta = b*u[n] - c*u[n-1]
            assert delta >= 2, (links, i)
            stats[f"sharp_clock_{i}"] += delta == 2
            for v in range(n):
                difference = birth[v]-loss[v]
                stats["site_cases"] += 1
                if n >= 4:
                    assert difference >= 1, (links, i, v)
                elif difference < 1:
                    stats["exception"] += 1
                    assert difference == 0
            if n >= 4:
                assert b-c >= n and 3*c <= 2*b
            elif n == 3:
                assert b-c >= 2
        stats["graphs"] += 1
    print(n, dict(stats), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    u = increments(128)
    for n in range(2, 7):
        check(n, u)
    for n in range(4, 129):
        assert F(2, n) <= u[n] <= u[n-1]
        assert sum(u[1:n]) == 2*sum(F(1, j) for j in range(1,n))+F(1,3)-2*u[n-1]
    value = 0.
    prior = 1.
    for n in range(16384):
        if n == 2 or n == 3:
            value += 1
        elif n >= 4:
            prior = (2*prior+2/n)/3
            value += prior
    total = value
    for h in (65536, 262144, 1048576):
        for n in range(h//4, h):
            prior = (2*prior+2/n)/3
            total += prior
        print(h, "upper bound from 1", total, "last quadrupling", total-value)
        value = total
