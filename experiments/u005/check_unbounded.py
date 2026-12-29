"""U-005a.19. Independent exact change sums for the degree potential."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import factorial
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_distinct import births, deaths
from check_inverse_drift import graphs, adjacency

SAMPLERS = ("distinct", "complete")


@lru_cache(maxsize=None)
def table(L):
    # A common integer denominator, including L = 1.
    unit = factorial(L)
    h = [0]
    for d in range(1, L+1):
        h.append(h[-1]+unit//d)
    values = [d*(unit+h[-1]-h[d]) for d in range(L+1)]
    for d in range(1, L):
        assert values[d+1]-values[d] == h[-1]-h[d]
    return unit, unit+h[-1], values


def scores(n, links, values):
    deg = [0]*(n+1)
    for a, b in links:
        deg[a] += 1
        deg[b] += 1
    return (sum(d*d for d in deg),
            sum(values[min(deg[a], deg[b])] for a, b in links), deg)


def cases(n, edges, L):
    unit, D, values = table(L)
    live = frozenset(range(n))
    state = live, frozenset(edges)
    S, P, k = scores(n, edges, values)
    adj = adjacency(n, edges)
    totals = {key: Counter() for key in SAMPLERS}
    for group, up in ((births(state, n), True), (deaths(state), False)):
        for (after, links), labels in group.items():
            s, p, newk = scores(n, links, values)
            if up and n > 1:
                cut, = edges - links
                raised = [v for v in range(n) if newk[v] > k[v]]
                assert len(raised) <= 1
                assert s-S == (10+2*k[raised[0]] if raised else 4)
            if not up:
                assert s <= S
                gone, = live - after
                assert len(links - edges) <= 1
            for rule, row in totals.items():
                count = 1 if rule == "distinct" else len(labels)
                row["votes"] += count
                row["births" if up else "deaths"] += count
                row["dS"] += count*(s-S)
                row["born" if up else "died"] += count*(p-P)
                if up and n > 1:
                    row[cut] += count
                    if raised:
                        row[raised[0]] += count
                if not up:
                    row["erased", gone] += count
    for rule, row in totals.items():
        z = row["votes"]
        assert z > 0 and S <= 4*row["births"] and z <= 3*(1+S)
        assert all(row["erased", u] <= 2 for u in range(n))
        A = 0
        larger = Counter()
        for a, b in edges:
            rate = row[a, b]
            assert rate >= max(1, k[a]-1, k[b]-1)
            A += rate*min(k[a], k[b])
            if k[a] < k[b]:
                larger[a] += rate
            if k[b] < k[a]:
                larger[b] += rate
        for y, neighbors in enumerate(adj):
            high = sum(k[v] > k[y] for v in neighbors)
            assert row[y] <= sum(k[v]-1 for v in neighbors)
            assert high*row[y] <= k[y]*larger[y]
        # Each term independently tested against changes of the full graph.
        assert row["dS"] <= 10*z+8*A
        assert row["born"] <= 9*D*row["births"]-unit*A
        assert row["died"] <= 2*D*S
        delta = unit*row["dS"]+8*(row["born"]+row["died"])
        assert delta <= 150*D*z
        yield rule, z, Fraction(row["dS"], z), Fraction(delta, D*z)


def batch(label, n, inputs, L):
    graphs_seen = 0
    count = Counter()
    maxima = Counter()
    for edges in inputs:
        graphs_seen += 1
        for rule, z, ds, ratio in cases(n, edges, L):
            count[rule] += z
            maxima[rule, "S"] = max(maxima[rule, "S"], ds)
            maxima[rule, "ratio"] = max(maxima[rule, "ratio"], ratio)
    for rule in SAMPLERS:
        print(label, L, graphs_seen, rule, count[rule], maxima[rule, "S"],
              maxima[rule, "ratio"], flush=True)


def main(ceiling):
    assert 1 <= ceiling <= 6
    print("input L graphs rule changes max_dS max_dPhi_over_D")
    for n in range(1, ceiling+1):
        batch(n, n, graphs(n), n)
    if ceiling == 6:
        for n in (8, 12, 16):
            batch("clique", n, [set(combinations(range(n), 2))], n+7)
            batch("balanced", n, [{(a, b) for a in range(n//2)
                                   for b in range(n//2, n)}], n+7)
        batch("star", 32, [{(0, i) for i in range(1, 32)}], 64)
        batch("prism", 6, [set(combinations(range(3), 2)) |
                           set(combinations(range(3, 6), 2)) | {(i, i+3) for i in range(3)}], 13)
        batch("mixed", 20, [set(combinations(range(7), 2)) |
                            {(i, (i+1) % 20) if i < 19 else (0, 19) for i in range(6, 20)}
                            | {(i % 5, i) for i in range(8, 20, 2)}], 23)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main(int(sys.argv[1]))
