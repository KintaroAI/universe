"""Exact path counts, meter rank, failure controls and independent directional tests."""

import argparse
from collections import defaultdict
from itertools import combinations, product
import math


def require(condition, name):
    if not condition:
        raise AssertionError(name)


def offsets(rule):
    if rule == "oblique":
        return [(-2, -1, 0), (2, 1, 0), (0, 1, 2), (0, -1, -2),
                (1, 0, 1), (-1, 0, -1)]
    if rule == "plane":
        return [(0, 1), (0, -1), (2, -1), (-2, 1), (3, 0), (-3, 0)]
    return [e for e in product((-1, 0, 1), repeat=3)
            if 0 < sum(map(abs, e)) <= (2 if rule == 19 else 1)]


def weights(rule):
    if rule in (7, 19):
        return {e: 2//sum(map(abs, e)) for e in offsets(rule)}
    return {e: 1+sum((i+1)*v*v for i, v in enumerate(e)) for e in offsets(rule)}


def move(x, step):
    return tuple(a+b for a, b in zip(x, step))


def iterate(w, state, broken=False):
    counts = defaultdict(int)
    vectors = {}
    for x, n in state.items():
        for link, conductance in w.items():
            y = move(x, link)
            a = conductance
            if broken and set((x, y)) == {(0, 0, 0), (1, 0, 0)}:
                a += 1  # reversible but no longer translation invariant
            counts[y] += n*a
            vec = vectors.setdefault(y, [0]*len(x))
            for i, e in enumerate(link):
                vec[i] -= e*n*a
    return dict(counts), vectors


def transverse(x, j):
    return any(x[k]*j[l] != x[l]*j[k] for k, l in combinations(range(len(x)), 2))


def exact(rule, lo, hi):
    w = weights(rule)
    source = {tuple(0 for _ in next(iter(w))): 1}
    counts = source
    sites = 0
    unequal = 0
    example = None
    for n in range(1, hi+1):
        counts, vector = iterate(w, counts)
        if n < lo:
            continue
        require(sum(counts.values()) == sum(w.values())**n, "walk mass")
        seen = {}
        for x, total in counts.items():
            require(all(n*m == -v*total for m, v in zip(vector[x], x)), (n, x, rule))
            sites += 1
            r = sum(a*a for a in x)
            if seen.setdefault(r, total) != total:
                unequal += 1
        if rule == 19 and n == 3:
            example = [counts[x] for x in ((3, 0, 0), (2, 2, 1))]
            require(example[0] != example[1], "cubic angular comparison")
    print("exact", rule, lo, hi, "sites", sites, "unequal readings", unequal,
          "example", example)
    if rule != 7:
        require(unequal, "anisotropy")


def controls():
    w = weights(7)
    zero = (0, 0, 0)
    state, _ = iterate(w, {zero: 1})
    target = (1, 1, 0)
    _, bad = iterate(weights("unequal"), state)
    require(transverse(target, bad[target]), "sensor change")
    # At the target the variable link is absent, so the meter there is unchanged.
    state, _ = iterate(w, {zero: 1}, True)
    _, mutated = iterate(w, state, True)
    require(transverse(target, mutated[target]), "link change")
    print("changed sensor", bad[target], "changed graph", mutated[target])


def rank(rule):
    """All one-link difference meters after imposing collinearity on an impulse."""
    import sympy as sp
    w = weights(rule)
    counts = {(0, 0, 0): 1}
    rows = []
    for n in range(5):
        advanced, _ = iterate(w, counts)
        for x in sorted(set(counts) | set(advanced)):
            for i, j in combinations(range(3), 2):
                row = tuple((x[i]*e[j]-x[j]*e[i])*(counts.get(move(x, e), 0)-counts.get(x, 0))
                            for e in w)
                if any(row):
                    rows.append(row)
        counts = advanced
    matrix = sp.Matrix(rows)
    require(matrix*sp.Matrix(list(w.values())) == sp.zeros(len(rows), 1), "wrong weights")
    null = matrix.nullspace()
    print("rank", rule, "rows", len(rows), "free", len(null),
          "additional", null[1:])
    return len(null)


def sensors():
    import numpy as np
    from lattice_reference import Reference, PI
    coords = ((7.5, 3, 1), (5, 5.5, 4), (2, 7.25, 9))
    for stencil in (7, 19):
        ref = Reference(stencil, 112)
        errors = []
        for x in coords:
            base = np.floor(x).astype(int)
            dx = x-base
            j = sum(np.prod(np.where(choice, dx, 1-dx))*ref.current(base+choice)
                    for choice in product((0, 1), repeat=3))
            u = np.array(x)/math.hypot(*x)
            a = j-np.dot(u, j)*u
            errors.append(float(math.sqrt(a@a)*4*PI*np.dot(x, x)))
        print("interpolated", stencil, errors)
        require(max(errors) > .0001, "trilinear control")


def observed(folder):
    from run_waves import GROUPS, add, load, positions
    from wave_cases import Q
    for key, g in GROUPS.items():
        for stencil in (7, 19):
            r, data = load(folder, f"{key}-{stencil}-point")
            errors = []
            for d, h in positions(g):
                if 0 in h:
                    continue
                u = tuple(a/d for a in h)
                j = r.current(data, r.steps, add(g.center, h))
                along = sum(a*b for a, b in zip(u, j))
                perp = math.hypot(*(b-along*a for a, b in zip(u, j)))
                errors.append(4*math.pi*d*d*perp/(Q*g.strength))
            print("point", key, stencil, len(errors), max(errors))
            require(len(errors) == (96 if key == "A" else 120), "coverage")
            require(max(errors) < 1e-10, "point direction")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=("small", "reserve", "interpolate", "point"))
    parser.add_argument("folder", nargs="?")
    args = parser.parse_args()
    if args.group == "small":
        for r in (7, 19, "unequal"):
            exact(r, 1, 4)
        controls()
    if args.group == "reserve":
        for r in (7, 19, "unequal", "oblique", "plane"):
            exact(r, 5, 8)
        dims = rank(7), rank(19)
        require(dims == (1, 1), dims)
    if args.group == "interpolate":
        sensors()
    if args.group == "point":
        observed(args.folder)
