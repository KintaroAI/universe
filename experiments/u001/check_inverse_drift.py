"""Exact one-attempt distance and contact checks for U-001g.04a."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import factorial


def edge(u, v):
    return (u, v) if u < v else (v, u)


def adjacency(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj


def distances_from(adj, source):
    distances = {source: 0}
    queue = [source]
    for u in queue:
        for v in adj[u]:
            if v not in distances:
                distances[v] = distances[u] + 1
                queue.append(v)
    return distances


def graphs(n):
    possible = list(combinations(range(n), 2))
    for m in range(n - 1, len(possible) + 1):
        for edges in combinations(possible, m):
            if len(distances_from(adjacency(n, edges), 0)) == n:
                yield set(edges)


# Direct actions, including the reverse search. No eligibility shortcuts.
def splits(edges, parent, child):
    neighbors = {u for e in edges if parent in e for u in e if u != parent}
    base = edges | {edge(parent, child)}
    if not neighbors:
        yield None, None, base
    for x in neighbors:
        moved = (base - {edge(parent, x)}) | {edge(child, x)}
        if len(neighbors) == 1:
            yield x, None, moved
        for y in neighbors - {x}:
            yield x, y, moved | {edge(child, y)}


def measure(edges, markers, pairs):
    # Keep the old labels and one slot for a possible birth.
    adj = adjacency(len(markers) + 1, edges)
    rows = {u: distances_from(adj, u) for u in set(markers)}
    distances = {(i, j): rows[markers[i]][markers[j]] for i, j in pairs}
    return distances, adj


def observe(n, edges, unit):
    """Integer weights out of 4*m*unit. Each oriented proposal weighs unit."""
    original = list(range(n))
    pairs = list(combinations_with_replacement(original, 2))
    before, _ = measure(edges, original, pairs)
    gain, loss, ticks = Counter(), Counter(), Counter()
    free_loss, free_ticks = Counter(), Counter()
    totals = Counter()
    allowed = set()
    for v in original:
        actions = list(splits(edges, v, n))
        degree = sum(v in e for e in edges)
        choices = max(1, degree - 1)
        assert len(actions) == degree * choices and unit % choices == 0
        for x, y, result in actions:
            totals['splits'] += 1
            after, adj = measure(result, original, pairs)
            for pair, d in before.items():
                delta = after[pair] - d
                assert delta in (0, 1), (edges, v, x, y, pair)
                if delta:
                    gain[pair] += unit // choices
            for i, j in edges:
                if j not in adj[i]:
                    ticks[i, j] += unit // choices
                    free_ticks[i, j] += unit // choices

    for a, b in edges:
        outcomes = []
        for v, w in ((a, b), (b, a)):
            markers = original.copy()
            markers[w] = v
            quotient = {edge(markers[i], markers[j]) for i, j in edges
                        if markers[i] != markers[j]}
            count = sum(restored == edges for _, _, restored in splits(quotient, v, w))
            assert count <= 1, (edges, v, w)
            if count:
                allowed.add((v, w))
            totals['accepted' if count else 'rejected'] += 1
            # Unrestricted control always takes this quotient. A rejected
            # inverse proposal leaves all distances and contacts unchanged.
            after, adj = measure(quotient, markers, pairs)
            outcomes.append(after)
            for pair, d in before.items():
                delta = d - after[pair]
                assert delta in (0, 1), (edges, v, w, pair)
                if delta:
                    free_loss[pair] += unit
                    if count:
                        loss[pair] += unit
            for i, j in edges:
                if markers[j] not in adj[markers[i]]:
                    free_ticks[i, j] += unit
                    if count:
                        ticks[i, j] += unit
        assert outcomes[0] == outcomes[1], (edges, a, b)
    for u in original:
        assert gain[u, u] == loss[u, u] == free_loss[u, u] == 0
    return totals, allowed, gain, loss, ticks, free_loss, free_ticks


# Predictions from the old graph alone.
def eligible(adj, v, w):
    common = len(adj[v] & adj[w])
    return (len(adj) == 2 or
            (len(adj[w]) == 2 and len(adj[v]) == 1) or
            (len(adj[w]) == 3 and common == 1))


def routes(adj, source, target):
    paths = [(source,)]
    while paths:
        done = [p for p in paths if p[-1] == target]
        if done:
            return done
        paths = [p + (v,) for p in paths for v in adj[p[-1]] if v not in p]
    raise AssertionError("disconnected graph")


def coefficients(adj, pair, directions):
    paths = routes(adj, *pair)
    sets = [{edge(u, v) for u, v in zip(p, p[1:])} for p in paths]
    union, common = set.union(*sets), set.intersection(*sets)
    split = Fraction(len(common))
    for e in common:
        for u in e:
            if u in pair:
                continue
            continuations = sum(edge(u, v) in union for v in adj[u]) - 1
            split -= Fraction(continuations, 2 * (len(adj[u]) - 1))
    accepted = Fraction(sum(directions[e] for e in union), 2)
    unavoidable = Fraction(sum(directions[e] for e in common), 2)
    assert split >= unavoidable, (adj, pair, split, unavoidable)
    return split, accepted, len(union)


def check(n, edges, stats):
    m = len(edges)
    adj = adjacency(n, edges)
    # Divisible by every possible sharing denominator.
    unit = factorial(max(map(len, adj)) - 1)
    total = 4 * m * unit
    totals, allowed, gain, loss, ticks, free_loss, free_ticks = observe(n, edges, unit)
    directions = {}
    for a, b in edges:
        for v, w in ((a, b), (b, a)):
            assert ((v, w) in allowed) == eligible(adj, v, w), (edges, v, w)
        directions[a, b] = eligible(adj, a, b) + eligible(adj, b, a)
        assert ticks[a, b] == unit * (2 + directions[a, b]), (edges, a, b)
        assert free_ticks[a, b] == 4 * unit, (edges, a, b)
    stats.update(totals)
    stats['graphs'] += 1
    drifts = {}
    for pair in combinations(range(n), 2):
        split, accepted, size = coefficients(adj, pair, directions)
        assert gain[pair] == 2 * unit * split, (edges, pair, split)
        assert loss[pair] == 2 * unit * accepted, (edges, pair, accepted)
        assert free_loss[pair] == 2 * unit * size, (edges, pair, size)
        change = gain[pair] - loss[pair]
        stats['pairs'] += 1
        stats['fall' if change < 0 else 'rise' if change > 0 else 'flat'] += 1
        drifts[pair] = Fraction(change, total)
    stats['sum_falls'] += sum(drifts.values()) < 0
    growth = Fraction(2 * m - len(allowed), 4 * m)
    return growth, drifts, {e: Fraction(ticks[e], total) for e in edges}


def diamond_paths(edges):
    for length in range(1, 6):
        if length > 1:
            [(_, _, edges)] = splits(edges, 1, 3 + length)
        growth, drifts, _ = check(4 + length, edges, Counter())
        numerator = -3 if length == 1 else length**2 - 3 * length - 5
        prediction = Fraction(numerator, 4 * len(edges))
        print("diamond + path", length, growth, sum(drifts.values()))
        assert sum(drifts.values()) == prediction


def fixtures():
    # Start with one site, for which the two possible site changes are +1 and 0.
    [(x, y, edges)] = splits(set(), 0, 1)
    assert x is None and y is None and edges == {(0, 1)}
    for result in (edges, set()):
        distances, _ = measure(result, [0], [(0, 0)])
        assert distances[0, 0] == 0
    sequence = [(0, 1, None), (2, 1, 0), (2, 3, 0), (0, 3, 2), (5, 0, 3),
                (1, 3, None), (1, 7, None)]
    for child, (v, x, y) in enumerate(sequence, start=2):
        [edges] = [g for i, j, g in splits(edges, v, child) if (i, j) == (x, y)]
        if child == 4:
            diamond_paths(edges)
        if child == 6:
            growth, drifts, ticks = check(7, edges, Counter())
            watched = [ticks[edge(6, i)] for i in (0, 3, 5)]
            print("prism + leaf", growth, sum(drifts.values()), *watched)
            assert growth == Fraction(1, 4) and sum(drifts.values()) == Fraction(-2, 15)
            assert watched == [Fraction(i, 40) for i in (2, 3, 4)]
        if child == 8:
            growth, drifts, _ = check(9, edges, Counter())
            r = 1 - 2 * growth
            proxy = (1 - 3 * r) / (2 * len(edges))
            print("prism + path", drifts[1, 3], proxy)
            assert drifts[1, 3] == Fraction(1, 48) and proxy == Fraction(-1, 64)


def marker_count():
    edges = {(0, 1)}
    sequence = [(0, 1, None), (1, 2, None), (2, 0, 3), (4, 0, 2)]
    for child, (v, x, y) in enumerate(sequence, start=2):
        [edges] = [g for i, j, g in splits(edges, v, child) if (i, j) == (x, y)]
    assert edges == {(0, 5), (1, 3), (2, 3), (2, 4), (2, 5), (3, 4), (4, 5)}
    child = 6
    for leaf, length in enumerate((61, 62)):
        for _ in range(length - 1):
            [(_, _, edges)] = splits(edges, leaf, child)
            child += 1
    assert child == 127 and len(edges) == 128
    stats = Counter()
    growth, drifts, _ = check(child, edges, stats)
    print("127 sites", growth, sum(drifts.values()), stats)
    assert len(drifts) == 8001 and growth == Fraction(123, 256)
    assert sum(drifts.values()) == Fraction(-15877, 512)


def main():
    columns = 'graphs splits accepted rejected pairs fall flat rise sum_falls'.split()
    print('sites', *columns)
    aggregate = Counter()
    for n in range(2, 7):
        stats = Counter()
        for edges in graphs(n):
            check(n, edges, stats)
        print(n, *(stats[k] for k in columns), flush=True)
        aggregate.update(stats)
    print("total", *(aggregate[k] for k in columns))
    assert aggregate['graphs'] == 27475 and aggregate['accepted'] == 87200
    prism = {(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5),
             (0, 3), (1, 4), (2, 5)}
    growth, drifts, _ = check(6, prism, Counter())
    print("prism", growth, sum(drifts.values()))
    assert growth == Fraction(1, 6) and sum(drifts.values()) == Fraction(-1, 2)
    fixtures()
    marker_count()


if __name__ == '__main__':
    main()
