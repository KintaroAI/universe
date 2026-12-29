"""Check U-003b.04 using separate probability and Dirichlet solves, all exact."""

import argparse
from itertools import combinations, product

from sympy import Matrix, Rational as F, eye, zeros


def need(condition, msg):
    if not condition:
        raise AssertionError(msg)


class Network:
    """Number the non-reservoir sites 0 through n-1. Remaining sites are clamped."""

    def __init__(self, n, edges):
        self.n = n
        self.bonds = list(edges)
        self.c = zeros(n, 1)
        self.adj = [dict() for _ in range(n)]
        self.L = zeros(n, n)
        for i, j, a in self.bonds:
            for v, w in ((i, j), (j, i)):
                if v < n:
                    self.c[v] += a
                    self.adj[v][w] = a
                    self.L[v, v] += a
                    if w < n:
                        self.L[v, w] -= a
        self.G = self.L.inv()

    def point(self, i):
        return eye(self.n)[:, i]

    def tree(self, root, stop):
        # A finite history-dependent decision before every transition.
        b, d = zeros(self.n, 1), zeros(self.n, 1)
        stack = [((root,), F(1))]
        while stack:
            path, weight = stack.pop()
            i = path[-1]
            need(i < self.n, "path escaped")
            if stop(path):
                b[i] += weight
                continue
            d[i] += weight
            for k, a in self.adj[i].items():
                stack.append((path+(k,), weight*a/self.c[i]))
        return b, d

    def chain(self, start, halt):
        # Compute all expected arrival counts by inverting I - P_continue.
        trans = zeros(self.n, self.n)
        for i, row in enumerate(self.adj):
            need(0 <= halt[i] <= 1, "invalid probability")
            for j, a in row.items():
                if j < self.n:
                    trans[i, j] = (1-halt[i])*a/self.c[i]
        arrivals = (eye(self.n)-trans.T).inv()*start
        stopped = Matrix([x*p for x, p in zip(arrivals, halt)])
        return stopped, arrivals-stopped

    def infer(self, start, end):
        if min(start) < 0 or min(end) < 0 or sum(start) != 1 or sum(end) != 1:
            raise ValueError("need probabilities")
        diff = self.G * start - self.G * end
        if min(diff) < 0:
            return None
        departures = self.c.multiply_elementwise(diff)
        halt = [b/(b+d) if b+d else F(1) for b, d in zip(end, departures)]
        need(self.chain(start, halt) == (end, departures), "failed inverse")
        return halt

    def validate(self, start, pair):
        end, d = pair
        need(sum(start) == sum(end) == 1 and min(d) >= 0, "lost charge")
        p, q = self.G * start, self.G * end
        need(self.L*p == start and self.L*q == end, "static solve")
        exterior = {self.n}
        for i in range(self.n):
            need((p[i]-q[i])*self.c[i] == d[i], "departure equality")
            if d[i] == 0:
                need(p[i] == q[i], "outer potential")
                exterior.add(i)
        currents = 0
        for i, j, a in self.bonds:
            if i < self.n and j < self.n and i in exterior and j in exterior:
                need(a*(p[i]-p[j]) == a*(q[i]-q[j]), "outer current")
                currents += 1
        need(currents > 0, "no exterior bonds observed")
        need(self.infer(start, end) is not None, "cannot recover walk")
        return currents


def square(side):
    edges = []
    for i, j in product(range(side), repeat=2):
        v = i*side+j
        if j+1 < side:
            edges.append((v, v+1, F(1)))
        if i+1 < side:
            edges.append((v, v+side, F(1)))
        for _ in range((i == 0)+(i == side-1)+(j == 0)+(j == side-1)):
            edges.append((v, side**2+len(edges), F(1)))
    return Network(side**2, edges)


def fixed(weighted):
    path = [(i, i+1, F((i+2 if weighted else 1))) for i in range(10)]
    path.append((0, 11, F(1)))
    return Network(10, path)


def small():
    cases = bonds = 0
    for g, root in ((fixed(False), 4), (square(7), 24), (fixed(True), 4)):
        start = g.point(root)
        for steps in (0, 1, 2):
            pair = g.tree(root, lambda path: len(path) == steps+1)
            bonds += g.validate(start, pair)
            cases += 1
        # Return to a previously visited site, or stop at a hard deadline.
        pair = g.tree(root, lambda path: len(path) == 4 or path[-1] in path[:-1])
        bonds += g.validate(start, pair)
        cases += 1
        sites = {root-1, root, root+1, root+2}
        pair = g.chain(start, [F(i not in sites) for i in range(g.n)])
        bonds += g.validate(start, pair)
        cases += 1
    print("initial distributions", cases, "exterior bonds", bonds)


def smallest():
    # Distinct launch 0, terminal 1, nonzero observing site 2, wall 3.
    # Require all wall neighbors observed and a connected simple graph.
    # Fewer vertices cannot have all four roles.
    pairs = list(combinations(range(3), 2))
    eligible = equal = impossible = 0
    for flags in product((0, 1), repeat=3):
        if sum(flags) < 2:
            continue
        edges = [(i, j, 1) for (i, j), flag in zip(pairs, flags) if flag]
        g = Network(3, edges + [(2, 3, 1)])
        a, b = g.point(0), g.point(1)
        eligible += 1
        if (g.G*a)[2] == (g.G*b)[2] > 0:
            equal += 1
            impossible += g.infer(a, b) is None
        if flags == (1, 1, 0):
            need(g.G*(a-b) == Matrix([0, -1, 0]), "minimal path")
            need(g.infer(a, (a+b)/2) is None, "positive core")
    print("four roles", eligible, "exterior equality", equal, "impossible", impossible)
    need(impossible, "no counterexample")


def reserve():
    # Irregular cyclic graph and two simultaneous starting sites.
    g = Network(9, [(i, i+1, F(i+1, 3)) for i in range(9)]
                + [(0, 10, 5), (2, 5, 7), (1, 6, 3), (4, 6, 2)])
    cases = bonds = 0
    for start in (g.point(3), (g.point(3)+2*g.point(6))/3):
        for sites in ({1, 2, 3, 5, 6}, {2, 3, 4, 5, 6}):
            for rate in (F(0), F(2, 5), F(7, 8)):
                halt = [rate if i in sites else F(1) for i in range(g.n)]
                pair = g.chain(start, halt)
                bonds += g.validate(start, pair)
                cases += 1
    print("irregular distributions", cases, "exterior bonds", bonds)

    # A connected two-dimensional example without a dangling branch.
    g = square(7)
    core = 16
    center = 24
    ring = {center+i*7+j for i, j in product((-1, 0, 1), repeat=2)} - {center}
    start = g.point(core)
    for rate in (F(0), F(1, 2)):
        b, departures = g.chain(start, [rate if i in ring else F(1) for i in range(g.n)])
        bonds = g.validate(start, (b, departures))
    # Move a little terminal probability from every near neighbor to the center.
    eps = min(b[i] for i in g.adj[center])/2
    changed = b.copy()
    for i in g.adj[center]:
        changed[i] -= eps
        changed[center] += eps
    need(eps > 0 and min(changed) >= 0 and sum(changed) == 1, "target")
    need(g.G*(b-changed) == -eps*g.point(center), "invisible")
    need(g.infer(start, changed) is None, "impossible hole")
    print("square ring", "epsilon", eps, "exterior bonds", bonds)

    p = fixed(False)
    start = p.point(4)
    # Keep the mark at 4 if a future step would go left, otherwise send it right.
    biased = (p.point(4)+p.point(5))/2
    need((p.G*start)[2] != (p.G*biased)[2], "looking ahead matters")
    # Deposit after one motion on a graph with unequal link weights.
    other, d = fixed(True).tree(4, lambda path: len(path) == 2)
    need((p.G*start)[2] != (p.G*other)[2] and d == start, "mismatched weights")
    print("anticipation and conductance controls separated")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=("small", "reserve", "all"))
    group = parser.parse_args().group
    if group != "reserve":
        small()
    if group != "small":
        smallest()
        reserve()
