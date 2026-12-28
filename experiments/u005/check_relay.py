"""Compare population-of-carriers predictions with direct exhaustive rewrites."""
from itertools import combinations, permutations

from check_signal import distances, merge, split
from check_rewrites import edge


def coefficients(nodes, edges, before, carriers, target):
    d = min(before[target][a] for a in carriers)
    paths = []
    first = set()
    for a in carriers:
        if before[target][a] != d:
            continue
        for mid in permutations(nodes-{a, target}, d-1):
            path = (a, *mid, target)
            links = {edge(u, v) for u, v in zip(path, path[1:])}
            if links <= edges:
                paths.append(links)
                first.add(edge(a, path[1]))
    union = set.union(*paths)
    internal = set.intersection(*paths)-first
    # At most 3 choices of second neighbor through n=5. Multiply all
    # split coefficients by 12 to count orientations and choices exactly.
    both = 12*len(internal)
    for link in internal:
        for v in link:
            eligible = sum(v in e for e in union-{link})
            other = sum(v in e for e in edges)-1
            if other:
                both -= (6//other)*eligible
    assert 0 <= both <= 12*len(internal) <= 12*(d-1)
    assert len(first) >= 1 and len(union) >= d
    return d, (len(union), 12*len(first), 12*len(internal), 12*len(first), both)


def check(n):
    nodes = set(range(n))
    pairs = list(combinations(range(n), 2))
    graphs = cases = rewrites = 0
    for m in range(n-1, len(pairs)+1):
        for chosen in combinations(pairs, m):
            edges = set(chosen)
            before = distances(nodes, edges)
            if before is None:
                continue
            graphs += 1
            contractions, splits = [], []
            for a, b in chosen:
                after = distances(nodes-{b}, merge(edges, a, b))
                contractions.append((a, b, after))
                for v, x in ((a, b), (b, a)):
                    rest = [y for y in nodes-{v, x} if edge(v, y) in edges]
                    for rule, options in [(1, [None]), (3, rest or [None])]:
                        for y in options:
                            spec = {x: "transfer"}
                            if y is not None:
                                spec[y] = "share"
                            after = distances(range(n+1), split(edges, v, n, spec))
                            splits.append((rule, v, x, 6//len(options), after))
            for bits in range(1, 2**n-1):
                carriers = {v for v in nodes if bits & (1 << v)}
                for target in nodes-carriers:
                    cases += 1
                    d, expected = coefficients(nodes, edges, before, carriers, target)
                    observed = [0]*5
                    for a, b, after in contractions:
                        row = after[a if target == b else target]
                        delta = min(row[a if u == b else u] for u in carriers)-d
                        assert delta in (-1, 0)
                        observed[0] -= delta
                    for rule, v, x, weight, after in splits:
                        row = after[target]
                        new = min(row[u] for u in carriers)
                        if v in carriers or x in carriers:
                            new = min(new, row[v], row[x], row[n])
                        delta = new-d
                        assert delta in (-1, 0, 1)
                        if delta:
                            observed[rule+(delta > 0)] += weight
                    assert tuple(observed) == expected, (edges, carriers, target, observed, expected)
                    rewrites += len(contractions)+len(splits)
    return graphs, cases, rewrites


if __name__ == "__main__":
    counts = [check(n) for n in range(2, 6)]
    print("graphs configurations rewrites")
    for row in counts:
        print(*row)
    print("total", *map(sum, zip(*counts)))
