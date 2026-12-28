"""Check both coefficients of the U-001d.02 conditional drift by enumeration."""

from fractions import Fraction
from itertools import combinations, permutations

from check_rewrites import distances, edge, split, merge


def predict(nodes, edges, a, b, distance):
    """Enumerate simple geodesics directly, without running the dynamics."""
    geodesics = []
    for interior in permutations(set(nodes) - {a, b}, distance - 1):
        path = (a, *interior, b)
        links = {edge(u, v) for u, v in zip(path, path[1:])}
        if links <= edges:
            geodesics.append(links)
    union = set.union(*geodesics)
    common = set.intersection(*geodesics)
    both = Fraction(len(common))
    for link in common:
        for v in link:
            degree = sum(v in e for e in edges)
            continuations = sum(v in e for e in union - {link})
            if degree > 1:
                both -= Fraction(continuations, 2 * (degree - 1))
    return dict(merge=-len(union), transfer=len(common), both=both, share=0, leaf=0)


def measure(nodes, edges, before):
    """Sum actual distance changes with weights giving m times the mean."""
    sums = {pair: dict.fromkeys(("merge", "transfer", "both", "share", "leaf"), 0)
            for pair in combinations(nodes, 2)}
    child = len(nodes)
    for a, b in sorted(edges):
        after = distances(set(nodes) - {b}, merge(edges, a, b))
        for (u, v), row in sums.items():
            row["merge"] += after[a if u == b else u][a if v == b else v] - before[u][v]
        for v, x in [(a, b), (b, a)]:
            others = [y for y in nodes if y != x and edge(v, y) in edges]
            choices = dict(leaf=[{}], share=[{x: "share"}],
                           transfer=[{x: "transfer"}],
                           both=[{x: "transfer", y: "share"} for y in others]
                           or [{x: "transfer"}])
            for rule, cases in choices.items():
                for case in cases:
                    after = distances(range(child + 1), split(edges, v, child, case))
                    for (s, t), row in sums.items():
                        row[rule] += Fraction(after[s][t] - before[s][t], 2 * len(cases))
    return sums


def main():
    print("n  graphs  pairs  S_both_zero  S_both_one  S_both_gt_one")
    for n in range(2, 6):
        nodes = range(n)
        possible = list(combinations(nodes, 2))
        graphs = pairs = zero = one = more = 0
        for m in range(n - 1, len(possible) + 1):
            for chosen in combinations(possible, m):
                edges = set(chosen)
                before = distances(nodes, edges)
                if before is None:
                    continue
                graphs += 1
                for (a, b), row in measure(nodes, edges, before).items():
                    theory = predict(nodes, edges, a, b, before[a][b])
                    if row != theory:
                        raise AssertionError((edges, a, b, row, theory))
                    pairs += 1
                    zero += row["both"] == 0
                    one += row["both"] == 1
                    more += row["both"] > 1
        print(n, graphs, pairs, zero, one, more)


if __name__ == "__main__":
    main()
