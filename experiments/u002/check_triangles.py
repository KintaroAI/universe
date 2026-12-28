"""U-002a.01. Enumerate each actual event, then test triangle membership."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_rewrites import distances, edge, split, merge


def closed(edges, corners):
    return all(edge(x, y) in edges for x, y in combinations(corners, 2))


def check(nodes, edges, corners):
    m = len(edges)
    failures = 0
    for x, y in edges:
        merged = merge(edges, x, y)
        carried = [x if w == y else w for w in corners]
        failures += int(not closed(merged, carried))
    if failures != 3:
        raise AssertionError((edges, corners, failures))
    fixed = moving = 0
    changed = dict.fromkeys(corners, 0)
    child = len(nodes)
    for v in nodes:
        neighbors = {w for w in nodes if edge(v, w) in edges}
        for x in neighbors:
            options = neighbors - {x} or {None}
            mass = Fraction(1, 2*m*len(options))
            for y in options:
                assign = {x: "transfer"}
                if y is not None:
                    assign[y] = "share"
                after = split(edges, v, child, assign)
                if not closed(after, corners):
                    fixed += mass
                    substitute = [child if w == v else w for w in corners]
                    if closed(after, substitute):
                        changed[v] += mass
                    else:
                        moving += mass
    prediction = {i: Fraction(1, m*(sum(i in e for e in edges)-1)) for i in corners}
    if changed != prediction or fixed != Fraction(3, m) or moving != fixed-sum(prediction.values()):
        raise AssertionError((edges, corners, fixed, moving, changed, prediction))


def main():
    total = 0
    for n in range(3, 6):
        nodes = range(n)
        possible = list(combinations(nodes, 2))
        for m in range(n, len(possible)+1):
            for subset in combinations(possible, m):
                edges = set(subset)
                if distances(nodes, edges) is None:
                    continue
                for corners in combinations(nodes, 3):
                    if closed(edges, corners):
                        check(nodes, edges, corners)
                        total += 1
    print(total, "marked triangles passed")


if __name__ == "__main__":
    main()
