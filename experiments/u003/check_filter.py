"""U-003b.06. Positive delay kernels and direct histories on clamped graphs."""

import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import math
from pathlib import Path
import sys

import z3

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"u004"))
from wave_cases import ZERO, add, links, require

UNIT = {0: F(1)}


def add_to(a, b, gain=1):
    for k, w in b.items():
        a[k] = a.get(k, 0) + gain*w


def convolve(a, b):
    result = defaultdict(F)
    for i, p in a.items():
        for j, q in b.items():
            result[i+j] += p*q
    return {i: p for i, p in result.items() if p}


def chain(kernels):
    dist = UNIT
    for x in kernels:
        dist = convolve(dist, x)
    return dist


def check(dist):
    require(min(dist) >= 0 and min(dist.values()) > 0 and sum(dist.values()) == 1, dist)


def mean(dist, power=1):
    return sum(t**power*w for t, w in dist.items())


def wait(z, d):
    return convolve(d, {-1: 1/z, 0: 1-2/z, 1: 1/z})


def width(z, n):
    f = [z3.Real(f"p{j}") for j in range(n)]
    solver = z3.SolverFor("QF_LRA")
    solver.add(sum(f) == 1, *[p >= 0 for p in f])
    x = [0, *f, 0]
    for j in range(n):
        solver.add(x[j] + x[j+2] >= z3.RealVal(str(2-z))*x[j+1])
    result = solver.check()
    require(result != z3.unknown, "solver")
    if result == z3.unsat:
        return None
    model = solver.model()
    return {j+2: model.eval(q).as_fraction() for j, q in enumerate(f)
            if model.eval(q).as_fraction()}


def widths():
    count = 0
    for z in map(F, ("1/7", "1/4", "1/3", "1/2", "2/3", "1", "3/2", "2", "5/2")):
        n = 1
        while 2*math.cos(math.pi/(n+1))+1e-13 < 2-z:
            n += 1
        for m in range(1, n):
            require(width(z, m) is None, (z, n, m))
            count += 1
        d = width(z, n)
        w = wait(z, d)
        check(d)
        check(w)
        require(mean(d) == mean(w) and mean(w, 2)-mean(d, 2) == 2/z, "moments")
        print("z", z, "minimum", n, "one hop witness", *[str(d.get(i+2, 0)) for i in range(n)])
    print("widths", 9, "shorter profiles excluded", count)


def grid(stencil, wall):
    bonds = links(stencil)
    return {x: {add(x, e): w for e, w in bonds}
            for x in product(range(-wall+1, wall), repeat=3)}


def cycle(wall):
    graph = {i: {} for i in range(wall)}
    for i, j in ([(i, (i+1) % 7) for i in range(7)] +
                 [(0, 3), (2, 5), (1, 7)] + [(i, i+1) for i in range(7, wall)]):
        w = F(2 if (i, j) == (0, 3) else 1)
        graph[i][j] = w
        if j in graph:
            graph[j][i] = w
    return graph


def recipe(graph, h):
    local = {}
    for row in graph.values():
        z = h*sum(row.values())
        if z in local:
            continue
        require(z >= 1, "different recipe needed")
        d = {2: F(1)} if z >= 2 else {2: F(1, 2), 3: F(1, 2)}
        local[z] = d, wait(z, d)
    common = chain(w for _, w in local.values())
    check(common)
    moves = {}
    for z, (d, _) in local.items():
        moves[z] = chain([d]+[w for y, (_, w) in local.items() if z != y])
        check(moves[z])
        require(wait(z, moves[z]) == common, "simultaneous profile")
    return moves, common


def schedules(graph, h, origin, mode):
    """Accumulate nonnegative terminal rate and an independent prediction of P difference."""
    moves, w = recipe(graph, h)
    at = {origin: UNIT}
    loss, predicted = defaultdict(dict), defaultdict(dict)
    count = 3
    for j in range(count):
        new = defaultdict(dict)
        for site, incoming in at.items():
            row = graph[site]
            a = sum(row.values())
            d = moves[h*a]
            if isinstance(site, tuple):
                stop = (j == 1 and site[0] > 0) or (j == 2 and site[1] < 0)
            else:
                stop = (j == 1 and site == 3) or (j == 2 and site in (2, 6))
            if stop:
                k = 0 if mode == "immediate" else count-j
                add_to(loss[site], chain([incoming]+[w]*k))
                continue
            leaving = convolve(incoming, d)
            add_to(predicted[site], chain([leaving]+[w]*(count-j-1)), 1/a)
            for p, weight in row.items():
                require(p in graph, "loss at wall")
                if mode == "preview" and not j and p == max(row):
                    add_to(loss[site], chain([incoming]+[w]*count), weight/a)
                elif mode == "bias" and not j:
                    add_to(new[p], leaving, (weight + (p == max(row)))/(a+1))
                else:
                    add_to(new[p], leaving, weight/a)
        at = new
    for site, incoming in at.items():
        add_to(loss[site], incoming)
    combined = {}
    for rates in loss.values():
        add_to(combined, rates)
    check(combined)
    ref = chain([w]*count)
    if mode == "matched":
        require(mean(combined) == mean(ref), "mean time")
    return loss, {origin: ref}, predicted


def evolve(graph, h, schedule, steps):
    """Integer-rescaled direct field update. Unlisted vertices are clamped at zero."""
    fields = []
    nodes = list(graph)
    index = {x: i for i, x in enumerate(nodes)}
    den = math.lcm(*[(h*a).denominator for row in graph.values() for a in row.values()])
    base = math.lcm(*[(h*r).denominator for rates in schedule.values() for r in rates.values()])
    operator = []
    for i, row in graph.items():
        require(all(i == j or graph[j][i] == w for j, w in row.items() if j in graph),
                "symmetric graph")
        coeff = [(index[j], int(h*w*den)) for j, w in row.items() if j in graph]
        coeff.append((index[i], int(den*(2-h*sum(row.values())))))
        operator.append(coeff)
    rows = defaultdict(list)
    for i, rates in schedule.items():
        for k, r in rates.items():
            rows[k].append((index[i], int(h*r*base)))
    prev, now = [0]*len(nodes), [0]*len(nodes)
    scale = 1
    for t in range(steps+1):
        fields.append((dict(zip(nodes, now)), scale*base))
        nxt = [sum(u*now[j] for j, u in row)-den*den*prev[k]
               for k, row in enumerate(operator)]
        scale *= den
        for j, r in rows[t]:
            nxt[j] += scale*r
        prev, now = now, nxt
    return fields


def differences(left, right, inner, expected=None):
    out = interior = checks = 0
    for t, ((p, dp), (q, dq)) in enumerate(zip(left, right)):
        for site in p:
            value = p[site]*dq - q[site]*dp
            checks += 1
            if expected is not None:
                target = expected.get(site, {}).get(t, F(0))
                require(value*target.denominator == target.numerator*dp*dq, (t, site))
            if value:
                if site in inner:
                    interior += 1
                else:
                    out += 1
    return checks, out, interior


def run(stencil):
    if stencil:
        g, big = grid(stencil, 4), grid(stencil, 6)
        h, x = F(1, 4), ZERO
    else:
        g, big = cycle(10), cycle(14)
        h, x = F(1, 2), 0
    steps = 48
    loss, reference, expected = schedules(g, h, x, "matched")
    require(0 < len(expected) < len(g), "interior")
    p = evolve(g, h, reference, steps)
    actual = evolve(g, h, loss, steps)
    n, out, inside = differences(p, actual, expected, expected)
    require(not out and inside, "localization")
    hit = differences(p, evolve(big, h, reference, steps), expected)[1]
    require(hit, "reflected signal")
    bad = []
    for mode in ("immediate", "bias", "preview"):
        altered, _, _ = schedules(g, h, x, mode)
        bad.append(differences(p, evolve(g, h, altered, steps), expected)[1])
    require(all(bad), "broken control")
    ref = reference[x]
    print("graph", stencil or "ring", "points", len(g), "steps", steps, "checks", n,
          "departure sites", len(expected), "inner", inside, "outer", out, "wall", hit,
          "changed", *bad, "mean", mean(ref), "variance", mean(ref, 2)-mean(ref)**2)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    args = parser.parse_args()
    widths()
    run(0)
    run(7)
    if args.mode == "reserve":
        run(19)
