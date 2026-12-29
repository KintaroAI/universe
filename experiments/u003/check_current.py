"""U-003b.02. Exact bond-by-bond evolution versus a scalar recurrence."""

import argparse
from fractions import Fraction as F
from itertools import product


def check(ok, msg):
    if not ok:
        raise AssertionError(msg)


def delta(x, y):
    return tuple(a-b for a, b in zip(x, y))


def field(graph, steps, tau, c2, gamma, drive, loop=False):
    """Treat index n as a zero-shortage reservoir, if it appears."""
    n, edges = graph
    m = 1+gamma*tau/2
    keep = (2-m)/m
    d = [F(0)] * (n+1)                  # d at -1/2
    f = [F(1 if loop else 0)] * len(edges)
    if loop:
        check([i for i, j, w in edges] == list(range(n))
              and all(j == (i+1) % n for i, j, w in edges), "loop")
    cycle = f.copy()
    lag = [F(0)] * (n+1)
    phi = lag.copy()
    initial = F(0)
    budget = F(0)
    counts = 0
    energy_checks = 0
    # Independent adjacency table for the scalar update.
    conductance = [[F(0)] * (n+1) for _ in range(n)]
    for i, j, a in edges:
        conductance[i][j] += a
        if j < n:
            conductance[j][i] += a
    for t in range(steps+1):
        s = drive(t, n)
        for e, (i, j, a) in enumerate(edges):
            check(f[e] == a*(phi[j]-phi[i]) + keep**t * cycle[e], "reconstruct")
        out = [F(0)] * (n+1)
        for h, (i, j, a) in zip(f, edges):
            out[i] += h
            out[j] -= h

        # A direct update sees signed current and no scalar.
        plus = [d[i] + tau*(out[i]+s[i]) for i in range(n)] + [F(0)]
        new = [(h*(1-tau*gamma/2)+tau*c2*a*(plus[j]-plus[i]))/m
               for h, (i, j, a) in zip(f, edges)]
        change = delta(plus, d)
        # Sum crossing bonds directly for each cut instead of summing divergences.
        for subset in range(1, 1 << n):
            selected = [i for i in range(n) if subset & (1 << i)]
            across = sum(h*((i in selected)-(j in selected))
                         for h, (i, j, a) in zip(f, edges))
            check(sum(change[i] for i in selected)
                  == tau*(across + sum(s[i] for i in selected)), "cut balance")
            counts += 1

        # Energy at t, including signed staggered shortage product.
        energy = (sum(h*h/a for h, (_, _, a) in zip(f, edges))
                  + c2*sum(d[i]*plus[i] for i in range(n)))/2
        if not t:
            initial = energy
        check(energy == initial+budget, (t, energy, initial, budget))
        energy_checks += 1
        s1 = drive(t+1, n)
        dissipation = gamma * sum((h+b)**2/(4*a)
                                  for h, b, (_, _, a) in zip(f, new, edges))
        work = c2*sum(plus[i]*(s1[i]+s[i])/2 for i in range(n))
        budget += tau*(work - dissipation)
        if t == steps:
            break

        next_phi = []
        for i, row in enumerate(conductance):
            lap = sum(x*(y-phi[i]) for x, y in zip(row, phi))
            x = (2*phi[i]-(2-m)*lag[i]+c2*tau**2*(lap+s[i]))/m
            check(m*x-(2-m)*phi[i] == c2*tau*plus[i], "memory")
            next_phi.append(x)
        lag, phi = phi, next_phi + [F(0)]
        f, d = new, plus
    if loop:
        check(any(f) and not any(phi) and not any(d), "circulation")
    return counts, energy_checks, sum(d), budget


def pulse(t, n):
    return [F(1, 64) if t < 3 and i == 0 else F(0) for i in range(n)]


def two(t, n):
    return [F(1, 128) if i == 0 else F(3, 128) if i == n-1 else F(0)
            for i in range(n)]


def none(t, n):
    return [F(0)] * n


def controls():
    # Two sites, d=(1,0). The instantaneous positive diffusion decreases contrast.
    for w in (F(1), F(0), F(-1)):
        a, b = F(1)-w/4, w/4
        check(a+b == 1 and abs(a-b) == 1-w/2, "contrast")
        # Direct first-order current response, from rest, one kick then drift.
        f01 = -w/4
        check((1+f01/4)-(-f01/4) == 1-w/8, "directed response")
    # With a time step too large even positive diffusion can reverse contrast.
    check(abs(1-2*F(5, 4)) > 1, "instability")


def main(group):
    path = 5, [(i, i+1, F(1)) for i in range(4)]
    ring = 5, path[1]+[(4, 0, F(1))]
    cube = 8, [(i, i ^ a, F(1)) for i in range(8) for a in (1, 2, 4) if not i & a]
    asymmetric = [(0, 1, F(1, 2)), (1, 2, F(5, 9)), (2, 3, F(7, 3)),
                  (3, 0, F(1, 8)), (1, 3, F(2, 3))]
    closed = 4, asymmetric
    reservoir = 4, asymmetric + [(0, 4, F(3, 2)), (2, 4, F(5, 4))]
    cases = 0
    cuts = 0
    energies = 0
    controls()
    if group == "small":
        tests = [(g, 14, F(1, 2), F(1), damp, pulse, False)
                 for g, damp in product((path, ring, cube), (F(0), F(1, 2)))]
    else:
        tests = [(g, 32, F(2, 7), F(3, 2), damp, two, False)
                 for g, damp in product((closed, reservoir), (F(0), F(5, 7), F(7, 3)))]
        tests.extend((ring, 17, F(1, 3), F(4, 3), damp, none, True)
                     for damp in (F(0), F(3, 4)))
    for g, steps, tau, c2, damp, source, loop in tests:
        cut, energies_here, missing, energy = field(g, steps, tau, c2, damp, source, loop)
        if g == closed:
            check(missing == steps*tau/32, "secular growth")
        if g == reservoir:
            check(missing < steps*tau/32, "external inflow")
        if loop:
            check(energy < 0 if damp else energy == 0, "damping")
        cuts += cut
        energies += energies_here
        cases += 1
    print("networks", cases, "cuts", cuts, "energy", energies)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=("small", "reserve"))
    main(parser.parse_args().group)
