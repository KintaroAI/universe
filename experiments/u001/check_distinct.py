"""U-001g.14. Exact labeled changes first, unmarked transition counts second."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
import sys

from check_detailed_balance import Orbits
from check_inverse_drift import adjacency, graphs, splits
from check_rewrites import merge


def births(state, child):
    """One entry per (live identities, full links), retaining all parents."""
    live, links = state
    assert child not in live
    larger = live | {child}
    result = defaultdict(list)
    for parent in live:
        for _, _, output in splits(links, parent, child):
            result[larger, frozenset(output)].append(parent)
    return result


def deaths(state, target=None):
    """Try every contraction, accepting only by actually splitting the survivor."""
    live, links = state
    result = defaultdict(list)
    for a, b in links:
        for survivor, child in ((a, b), (b, a)):
            if target is not None and child in target[0]:
                continue
            reduced = live - {child}, frozenset(merge(links, survivor, child))
            if target is not None and reduced != target:
                continue
            hits = sum(output == links for _, _, output in splits(reduced[1], survivor, child))
            assert hits <= 1
            if hits:
                result[reduced].append(survivor)
    return result


def check_changes(state):
    """Test reverse multiplicities, local counts and probabilities without a cap."""
    live, links = state
    n, m = len(live), len(links)
    up, down = births(state, n), deaths(state)
    for output, parents in up.items():
        assert 1 <= len(parents) <= 2 and len(set(parents)) == len(parents)
        assert sorted(deaths(output, state)[state]) == sorted(parents), (output, parents)
    erased = Counter()
    for output, parents in down.items():
        (child,) = live - output[0]
        erased[child] += 1
        assert 1 <= len(parents) <= 2 and len(set(parents)) == len(parents)
        assert sorted(births(output, child)[state]) == sorted(parents), (output, parents)

    B, C = sum(map(len, up.values())), sum(map(len, down.values()))
    b, c = len(up), len(down)
    counts = B, C, b, c
    if n == 1:
        assert counts == (1, 0, 1, 0)
    elif n == 2:
        assert counts == (2, 2, 1, 2)
    else:
        adj = adjacency(n, links)
        # Sum of incident triangles, counting each triangle three times.
        t = [sum((u, v) in links for u, v in combinations(sorted(row), 2)) for row in adj]
        assert B == sum(len(row)*max(1, len(row)-1) for row in adj)
        assert b == B - sum(t)
        transfers = Counter()
        for _, after in up:
            (removed,) = links - after
            transfers[removed] += 1
        for u, v in links:
            complete = max(1, len(adj[u])-1) + max(1, len(adj[v])-1)
            assert transfers[u, v] == complete - len(adj[u] & adj[v])

        path = n == 3 and m == 2
        doubled = sum(len(row) == 3 and t[i] == 2 for i, row in enumerate(adj))
        assert c == C - doubled - path
        for i, row in enumerate(adj):
            if len(row) == 2:
                expected = int(any(len(adj[v]) == 1 for v in row))
            elif len(row) == 3:
                expected = (0, 2, 1, 0)[t[i]]
            else:
                expected = 0
            assert erased[i] == expected, i
        if path:
            assert counts == (4, 2, 4, 1)
        assert B + 28*(2*n-m) >= 10*C
        assert b + 14*(2*n-m) >= 6*c
        assert 2*b >= 5*c
    return counts, up, down


def shape(layers, state):
    """Compact holes in the labels only after grouping distinct changes."""
    live, links = state
    index = {v: i for i, v in enumerate(sorted(live))}
    return layers[len(live)].identify((index[u], index[v]) for u, v in links)


def balance(layers, rows):
    mass, prob = {}, {}
    for g, row in rows.items():
        n, mask = g
        _, aut = layers[n].classes[mask]
        z = sum(row.values())
        mass[g] = F(z, aut)
        prob[g] = {h: F(amount, z) for h, amount in row.items()}
        assert sum(prob[g].values()) == 1
    pairs = 0
    for g, row in prob.items():
        for h, p in row.items():
            assert mass[g]*p == mass[h]*prob[h][g], (g, h)
            pairs += g < h
    unseen = set(rows)
    sizes = []
    while unseen:
        # Visit the singleton component first.
        pending = [min(unseen)]
        before = len(unseen)
        unseen.remove(pending[0])
        while pending:
            neighbors = unseen.intersection(rows[pending.pop()])
            unseen.difference_update(neighbors)
            pending.extend(neighbors)
        sizes.append(before - len(unseen))
    print("shapes", len(rows), "pairs", pairs, "components", len(sizes),
          "singleton component", sizes[0], "independent cycles (excluding stays)",
          pairs-len(rows)+len(sizes))


def run(cap):
    layers = {n: Orbits(n) for n in range(1, cap+1)}
    rows = {}
    first_failure = {}
    print("n graphs B C distinct_B distinct_C lower equal higher min_p dense min_dense_p",
          "old_corrected_fail old_dense_fail stronger_tested stronger_fail")
    for n in layers:
        totals = Counter()
        signs = Counter()
        pmin = dense_min = None
        for edges in graphs(n):
            state = frozenset(range(n)), frozenset(edges)
            try:
                (B, C, b, c), up, down = check_changes(state)
            except AssertionError as exc:
                raise AssertionError((n, sorted(edges))) from exc
            p = F(b, b+c)
            delta = b*C - B*c
            signs[(delta > 0) - (delta < 0)] += 1
            pmin = min(p, pmin) if pmin is not None else p
            totals.update(graphs=1, B=B, C=C, b=b, c=c)
            deficit = 2*n-len(edges)
            if n >= 3 and b + 28*deficit < 10*c:
                totals["old"] += 1
                first_failure.setdefault("corrected", (n, sorted(edges), b, c))
            if n >= 3 and c > 0:
                totals["tested"] += 1
                if 74*b + 1072*deficit < 453*c:
                    totals["stronger"] += 1
                    first_failure.setdefault("stronger", (n, sorted(edges), b, c))
            if deficit <= 0:
                totals["dense"] += 1
                dense_min = min(p, dense_min) if dense_min is not None else p
                if p < F(10, 11):
                    totals["below"] += 1
                    first_failure.setdefault("dense", (n, sorted(edges), b, c))
                assert p >= F(6, 7)

            g = shape(layers, state)
            row = Counter(shape(layers, h) for h in down)
            if n == cap:
                row[g] += b
            else:
                row.update(shape(layers, h) for h in up)
            assert sum(row.values()) == b+c
            assert rows.setdefault(g, row) == row, (state, g)
        assert totals["graphs"] == [0, 1, 1, 4, 38, 728, 26704][n]
        print(n, *(totals[k] for k in ("graphs", "B", "C", "b", "c")),
              signs[-1], signs[0], signs[1], pmin, totals["dense"], dense_min or "-",
              totals["old"], totals["below"], totals["tested"], totals["stronger"])
    balance(layers, rows)
    for test, witness in first_failure.items():
        print("first", test, "failure n edges distinct_B distinct_C", *witness)


def hub_control():
    links = set(combinations(range(5), 2))
    for i in range(5):
        triangle = range(5+3*i, 8+3*i)
        links.update(combinations(triangle, 2))
        links.update(((i+j) % 5, v) for j, v in enumerate(triangle))
    counts, _, _ = check_changes((frozenset(range(20)), frozenset(links)))
    assert len(links) == 40 and counts == (300, 30, 255, 30)
    B, C, b, c = counts
    print("five hubs n=20 m=40", *counts, F(B, B+C), F(b, b+c))
    assert F(b, b+c) < F(10, 11)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2 or sys.argv[1] not in ("5", "6"):
        raise SystemExit("Usage: python3 check_distinct.py MAX_SITES (5 or 6), without -O")
    run(int(sys.argv[1]))
    hub_control()
