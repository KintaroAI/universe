"""Directly inspect the marked graph after every split and legal quotient."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_inverse import recoveries
from check_inverse_drift import adjacency, graphs, splits
from check_rewrites import merge
from check_triangles import closed


def check(n, edges, corners, minima):
    adj = adjacency(n, edges)
    c = [max(1, len(row)-1) for row in adj]
    moving = Counter()
    broken = Counter()
    survivors = set()
    for v in range(n):
        for _, _, after in splits(edges, v, n):
            if closed(after, corners):
                continue
            changed = tuple(n if i == v else i for i in corners)
            if closed(after, changed):
                moving[v] += 1
            else:
                broken[v] += 1
    # Directly reconstruct every candidate. Do not infer a failure from
    # the chosen orientation without testing the marked quotient.
    losses = set()
    for v in range(n):
        for w in adj[v]:
            if not recoveries(edges, v, w):
                continue
            carried = tuple(v if i == w else i for i in corners)
            if len(set(carried)) == 3 and closed(merge(edges, v, w), carried):
                survivors.add((v, w))
            else:
                losses.add((v, w))
    assert moving == Counter({v: 2 for v in corners})
    assert broken == Counter({v: 2*(c[v]-1) for v in corners if c[v] > 1})
    predicted = {(v, w) for w in corners for v in corners if v != w
                 and len(adj[w]) == 3 and len(adj[w] & adj[v]) == 1}
    assert losses == predicted
    for arm in ("original", "matched", "uniform"):
        inc = {v: Fraction(moving[v], 1 if arm == "uniform" else c[v]) for v in corners}
        death = sum(Fraction(broken[v], 1 if arm == "uniform" else c[v]) for v in corners)
        death += sum(Fraction(1, c[v] if arm == "matched" else 1) for v, w in losses)
        assert max(inc.values()) <= 2
        if n == 3:
            assert death == 0
            continue
        floor = Fraction(4) if arm == "uniform" else Fraction(4, 3)
        assert floor <= death
        if death == floor:
            minima[arm] += 1
    return survivors


def main():
    counts, minima = Counter(), Counter()
    for n in range(3, 6):
        for edges in graphs(n):
            for tri in combinations(range(n), 3):
                if closed(edges, tri):
                    check(n, edges, tri, minima)
                    counts[n] += 1
    assert len(minima) == 3
    print("marked triangles", counts, "sharp losses", minima)
    diamond = set(combinations(range(4), 2))-{(2, 3)}
    assert (3, 0) in check(4, diamond, (0, 1, 2), Counter())
    print("surviving 4 to 3 verified")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    main()
