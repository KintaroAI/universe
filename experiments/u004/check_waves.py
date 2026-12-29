"""Compare the local solver with an independent direct update on directed bonds."""

import argparse
from itertools import product
import math

from wave_cases import Run, ZERO, require


def simulate(run):
    # No Laplacian or scalar wave recurrence used here. Build all individual
    # bonds from coordinate distances. Clamp the outermost layer to quiet.
    w = run.wall
    sites = list(product(range(1-w, w), repeat=3))
    d = {x: 0. for x in sites}
    mem = d.copy()
    bonds = []
    for x in sites:
        for step in product((-1, 0, 1), repeat=3):
            square = sum(t*t for t in step)
            if square == 0 or square > 2 or (square == 2 and run.stencil == 7):
                continue
            y = tuple(i+j for i, j in zip(x, step))
            if y not in d or x < y:
                coeff = 1 if run.stencil == 7 else (2 if square == 1 else 1)/6
                bonds.append([x, y, coeff, 0.])
    result = {(0, x): 0. for x in sites}
    budget = 0.
    dt = run.dt
    scale = run.speed**2
    m = run.gamma*dt/2
    for t in range(run.steps):
        before = math.fsum(d.values())
        added = 0.
        for x in sites:
            k = dt*run.source.get((t, x), 0.)
            d[x] += k
            added += k
        out = 0.
        for x, y, _, f in bonds:
            d[x] += dt*f
            if y in d:
                d[y] -= dt*f
            else:
                out += dt*f
        budget = max(budget, abs(math.fsum(d.values())-before-added-out))
        for edge in bonds:
            x, y, a, f = edge
            edge[3] = ((1-m)*f+scale*dt*a*(d.get(y, 0.)-d[x]))/(1+m)
        for x in sites:
            mem[x] = ((1-m)*mem[x]+scale*dt*d[x])/(1+m)
            result[t+1, x] = mem[x]
    return result, budget


def fixture(stencil, damp, wall):
    r = Run(wall, 20, stencil, gamma=damp)
    for t in range(14):
        r.source[t, (1, -1, 0)] += (1+t%3)/512
        r.source[t, (0, 0, 1)] += 1/256
    r.source[6, (1, -1, 0)] += 3/512
    r.source[8, (2, 1, 0)] += 1/16
    r.reads.update(product(range(21), product(range(1-wall, wall), repeat=3)))
    return r


def check(exe):
    gap = budget = 0.
    seen = 0
    for stencil, damp in product((7, 19), (0., .25)):
        snapshots = []
        for wall in (3, 4):
            r = fixture(stencil, damp, wall)
            need_boundary = r.margin() < 0
            require(need_boundary, "negative control too small")
            values = r.run(exe, isolated=False)
            true, error = simulate(r)
            require(true.keys() == values.keys(), "missing cell")
            seen += len(values)
            gap = max(gap, max(abs(x-true[k]) for k, x in values.items()))
            budget = max(budget, error)
            snapshots.append(values)
        both = snapshots[0].keys() & snapshots[1].keys()
        require(max(abs(snapshots[0][x]-snapshots[1][x]) for x in both) > 1e-6,
                "untested reflection")
    quiet = Run(9, 12, 19)
    for t in range(13):
        quiet.sense(t, ZERO)
    require(not any(quiet.run(exe).values()), "spontaneous field")
    require(max(gap, budget) < 5e-13, (gap, budget))
    require(seen == 39312, seen)
    print("direct comparisons", seen, "max", gap, "budget", budget)


def timing(exe, path):
    r = Run(96, 144, 19)
    r.emit("walk", pos=(1, -1, 0), rise=16., switch=25.)
    for t in range(145):
        for site in ((8, 1, -2), (0, -16, 2), (7, 3, 32)):
            r.sense(t, site)
    values = r.run(exe, out=path)
    require(any(values.values()), "timing case silent")
    print("timing", len(values), "wall margin", r.margin())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary")
    parser.add_argument("--timing", help="save timing samples as binary doubles")
    args = parser.parse_args()
    if args.timing:
        timing(args.binary, args.timing)
    else:
        check(args.binary)
