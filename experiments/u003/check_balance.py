"""Exact checks of event sources and membership flux through hop balls."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_rewrites import distances, edge, split, merge


def check_graph(n, edges, before, counts):
    roots = range(n)
    # Work in half-sites. Keys are the center and hop radius.
    balls = {(s, r): [2*int(before[s][j] <= r) for j in roots]
             for s in roots for r in range(max(before[s].values())+1)}
    counts["balls"] += len(balls)
    # Each accumulator is [predicted unsigned mass, measured split, measured merge].
    totals = {key: [[0, 0, 0] for _ in range(2)] for key in balls}
    for a, b in edges:
        common = sum(edge(a, j) in edges and edge(b, j) in edges for j in roots)
        # Exact probabilities up to a common normalization, which cancels.
        weights = [Fraction(1), Fraction(1, 1+common)]
        contracted = distances(set(roots)-{b}, merge(edges, a, b))
        expanded = []
        for v, x in ((a, b), (b, a)):
            choices = [j for j in roots if j != x and edge(v, j) in edges] or [None]
            for y in choices:
                actions = {x: "transfer"}
                if y is not None:
                    actions[y] = "share"
                after = distances(range(n+1), split(edges, v, n, actions))
                expanded.append((v, Fraction(1, 2*len(choices)), after))
        for (s, r), old in balls.items():
            # Compute source independently as the difference in inherited mass.
            carry = {i: old[i] for i in roots if i != b}
            carry[a] = (old[a]+old[b])//2
            dm = flux(old, carry, contracted[a if s == b else s], r, False, counts)
            ds = 0
            for v, prob, after in expanded:
                inherited = dict(enumerate(old))
                inherited[n] = old[v]
                source = flux(old, inherited, after[s], r, True, counts)
                ds += prob * source
            for acc, weight in zip(totals[s, r], weights):
                acc[0] += weight*((old[a]+old[b])//2)
                acc[1] += weight*ds
                acc[2] += weight*dm
    for key, stats in totals.items():
        for forecast, births, deaths in stats:
            if forecast != births or forecast != -deaths:
                raise AssertionError((edges, key, stats))


def flux(old, carry, after, r, birth, counts):
    actual = {j: 2*int(d <= r) for j, d in after.items()}
    source = sum(carry.values()) - sum(old)
    delta = sum(actual.values()) - sum(old)
    entering = sum(2-carry[j] for j in actual if actual[j])
    leaving = sum(carry[j] for j in actual if not actual[j])
    if delta != source + entering - leaving or (entering if birth else leaving):
        raise AssertionError((old, carry, after, r, birth))
    counts["split" if birth else "merge"] += 1
    if birth and delta < 0 and source > 0:
        counts["shrank_with_birth"] += 1
    if not birth and delta > 0 and source < 0:
        counts["grew_with_merge"] += 1
    return source


def main():
    counts = Counter()
    for n in range(2, 6):
        possible = list(combinations(range(n), 2))
        for m in range(n-1, len(possible)+1):
            for links in combinations(possible, m):
                edges = set(links)
                before = distances(range(n), edges)
                if before:
                    counts["graphs"] += 1
                    check_graph(n, edges, before, counts)
    print(dict(counts))


if __name__ == "__main__":
    main()
