"""Enumerate actual tree relays. Solve the finite delivery equations exactly."""
from fractions import Fraction as F
from itertools import combinations
from math import exp
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_rewrites import distances, merge, split


def relay_check(n):
    vertices = set(range(n))
    trees = cases = rewrites = 0
    for links in combinations(combinations(range(n), 2), n-1):
        edges = set(links)
        before = distances(vertices, edges)
        if before is None:
            continue
        trees += 1
        changes = {}
        for a, b in links:
            changes[a, b] = distances(vertices-{b}, merge(edges, a, b))
            for v, x in ((a, b), (b, a)):
                changes[v, x, n] = distances(range(n+1), split(edges, v, n, {x: "transfer"}))
        for bits in range(1, 2**n-1):
            carriers = {i for i in vertices if bits & (1 << i)}
            inside = {e for e in edges if set(e) <= carriers}
            if len(inside) != len(carriers)-1:
                continue
            for target in vertices-carriers:
                cases += 1
                d = min(before[target][v] for v in carriers)
                up = down = shrink = 0
                for a, b in links:
                    mapped = {a if v == b else v for v in carriers}
                    row = changes[a, b][a if target == b else target]
                    delta = min(row[v] for v in mapped)-d
                    assert delta in (-1, 0)
                    shrink -= delta
                    spread = carriers | {a, b, n} if carriers & {a, b} else carriers
                    for v, x in ((a, b), (b, a)):
                        row = changes[v, x, n][target]
                        delta = min(row[w] for w in spread)-d
                        assert delta in (-1, 0, 1)
                        up += delta == 1
                        down += delta == -1
                    rewrites += 3
                assert (up, down, shrink) == (2*(d-1), 2, d)
    return trees, cases, rewrites


def weights(p, barrier):
    result = [F(1)]
    for j in range(1, barrier-1):
        result.append(result[-1]*(1+(1-p)*j)/(p*j))
    return result


def finite(p, barrier):
    w = weights(p, barrier)
    return [F(1)] + [sum(w[d-1:])/sum(w) for d in range(1, barrier+1)]


def eventual(p, d):
    if p <= F(1, 2) or d <= 1:
        return 1.
    q = 1-p
    factor = exp(-1) if not q else float(1-q/p)**float(1+1/q)
    return 1-factor*float(sum(weights(p, d)))


def solve(p, barrier):
    # Unknowns are the probabilities at distances 1 through L-1.
    rows = []
    for d in range(1, barrier):
        row = [F(0)]*barrier
        row[d-1] = F(d)
        if d == 1:
            row[-1] = F(1)
        else:
            row[d-2] = -(1+(1-p)*(d-1))
        if d+1 < barrier:
            row[d] = -p*(d-1)
        rows.append(row)
    for i, row in enumerate(rows):
        row[:] = [v/row[i] for v in row]
        for j, other in enumerate(rows):
            if j != i and other[i]:
                other[:] = [v-other[i]*w for v, w in zip(other, row)]
    return [F(1)] + [row[-1] for row in rows] + [F(0)]


if __name__ == "__main__":
    results = [relay_check(n) for n in range(2, 6)]
    print("trees states rewrites", *map(sum, zip(*results)))
    checks = 0
    for pct in [25, 50, 60, 80, 95, 100]:
        p = F(pct, 100)
        for barrier in [3, 4, 8, 12, 20, 48]:
            assert solve(p, barrier) == finite(p, barrier)
            checks += barrier-1
        print(pct, "eventual at d=1,2,3,4,6",
              *(f"{eventual(p, d):.8f}" for d in [1, 2, 3, 4, 6]))
    print(checks, "finite probabilities agree exactly")
