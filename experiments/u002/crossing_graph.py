"""U-002c.03b. Encode the directed words and terminal collisions by slides."""

import argparse
from collections import Counter, deque
from itertools import combinations, permutations
from pathlib import Path
import sys

from crossings import X, Y, Z, ZERO, ONE, cycle, neg

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"u001"))
from check_rewrites import edge, split
from stress_reachability import target as verify_preparation


class SupplyDepleted(BufferError):
    pass


FIRST = (X, Y, Z, neg(X), neg(Y), neg(Z))
SECOND = (ZERO,)+FIRST
SQUARE = ((X, Y, neg(X), neg(Y)), (ZERO,)*4)
DRIFT = ((X, neg(X), neg(X), neg(X)), (X, X, ZERO, ZERO))
FOLDED = (FIRST, (ZERO, neg(Y), X, ZERO, Y, neg(X)))


def one(values):
    result, = values
    return result


def verify(smaller, larger, new, row):
    """Replay the larger graph by trying every role of the changed neighbors."""
    for v, x, *extra in permutations(row):
        if edge(v, x) not in smaller:
            continue
        roles = {x: "transfer"}
        if extra:
            y, = extra
            if edge(v, y) not in smaller:
                continue
            roles[y] = "share"
        elif sum(v in pair for pair in smaller) != 1:
            continue
        if split(smaller, v, new, roles) == larger:
            return
    raise AssertionError(("illegal change", new, row))


class World:
    def __init__(self, pair, supply, reverse=False):
        a, b = pair
        n = len(a)
        edges = {edge(i, (i+1) % (3*n)) for i in range(3*n)}
        k = 3*n

        def attach(v):
            nonlocal k
            edges.add(edge(v, k))
            k += 1
            return k-1

        for i in range(n):
            attach(3*i+2)
            for leaves in [2+FIRST.index(a[i]), 8+SECOND.index(b[i]), 15]:
                root = attach(3*i)
                for _ in range(leaves):
                    attach(root)
            arm = 3*i
            for _ in range(supply):
                arm = attach(arm)
        if reverse:
            edges = {edge(k-1-x, k-1-y) for x, y in edges}
        self.edges = edges
        self.adj = {i: set() for i in range(k)}
        for v, w in edges:
            self.adj[v].add(w)
            self.adj[w].add(v)
        # Diagnostic order for comparison with the independently given words.
        self.sites = [k-1-3*i if reverse else 3*i for i in range(n)]
        self.fresh = k
        self.counts = Counter()

    def add(self, x, y):
        if x == y or y in self.adj[x]:
            raise AssertionError("not a simple new link")
        self.edges.add(edge(x, y))
        self.adj[x].add(y)
        self.adj[y].add(x)

    def remove(self, x, y):
        self.edges.remove(edge(x, y))
        self.adj[x].remove(y)
        self.adj[y].remove(x)

    def slide(self, x, v, y):
        before = self.edges.copy()
        w = self.fresh
        self.adj[w] = set()
        self.remove(x, v)
        for t in (v, x, y):
            self.add(t, w)
        verify(before, self.edges, w, self.adj[w])
        middle = self.edges.copy()
        for t in (v, x, y):
            self.remove(t, w)
        del self.adj[w]
        self.add(x, y)
        verify(self.edges, middle, w, (v, x, y))
        self.counts["birth"] += 1
        self.counts["erase"] += 1

    def terminate(self, prev, t, leaf):
        before = self.edges.copy()
        self.remove(prev, t)
        self.remove(t, leaf)
        if self.adj[t]:
            raise AssertionError("busy absorption site")
        del self.adj[t]
        self.add(prev, leaf)
        verify(self.edges, before, t, (prev, leaf))
        self.counts["erase"] += 1
        self.counts["terminal"] += 1

    def leaves(self, u):
        return sum(len(self.adj[v]) == 1 for v in self.adj[u])

    def roots(self, u, lo, hi):
        for v in self.adj[u]:
            k = len(self.adj[v])-1
            if lo <= k <= hi and self.leaves(v) == k and len(self.adj[u]) > 1:
                yield v, k

    def station(self, u):
        return any(self.roots(u, 2, 7))

    def moving(self, u):
        return next(self.roots(u, 8, 14), None)

    def route(self, u):
        if self.station(u):
            return one(v for v in self.adj[u]
                       if len(self.adj[v]) >= 3 and self.leaves(v) == 1)
        if self.leaves(u) == 1:
            return one(v for v in self.adj[u] if len(self.adj[v]) >= 2
                       and not self.station(v) and self.leaves(v) == 0)
        return one(v for v in self.adj[u] if self.station(v))

    def arm(self, u):
        # The unmarked guide goes on to a marked guide of degree at
        # least three. The stationary path has no such branching.
        v = one(y for y in self.adj[u] if len(self.adj[y]) == 2 and
                len(self.adj[one(self.adj[y]-{u})]) < 3)
        out = [u, v]
        while len(self.adj[v]) != 1:
            v = one(self.adj[v]-{out[-2]})
            out.append(v)
        return out

    def pulse(self, u, loss):
        path = self.arm(u)
        if len(path) < 4:
            raise SupplyDepleted(self.counts["flights"])
        x, _ = one(self.roots(u, 15, 15))
        hops = list(zip(path[:-2], path[1:-1]))
        for v, y in hops:
            self.slide(x, v, y)
        for v, y in reversed(hops):
            self.slide(x, y, v)
            if loss and y == path[-2]:
                self.terminate(v, y, path[-1])
        self.counts["flights"] += 1

    def options(self):
        choices = []
        for u in self.adj:
            tag = self.moving(u)
            if not tag:
                continue
            root, size = tag
            dest = self.route(u)
            if self.moving(dest):
                continue
            marks = 0
            if self.station(u):
                _, leaves = one(self.roots(u, 2, 7))
                ia, ib = leaves-2, size-8
                marks = 1
                if ib and (ib-1) % 3 == ia % 3:
                    marks = 0 if ib-1 == ia else 2
            choices.append((u, dest, root, marks))
        return choices

    def shape(self):
        arms = set()
        for site in self.sites:
            arms.update(self.arm(site)[1:])
        return {e for e in self.edges if arms.isdisjoint(e)}


def sync(pair, turns, supply, loss, reverse=False):
    world = World(pair, supply, reverse)
    reference, logs = cycle(*pair, keep=True)
    initial = len(world.adj)
    shape = world.shape()
    n = len(pair[0])
    trace = []
    for _ in range(turns):
        for _, wanted in logs:
            for hop in range(3):
                plan = world.options()
                if len(plan) != n:
                    raise AssertionError("incomplete round")
                if hop == 0:
                    by_site = {s: k for s, dest, x, k in plan}
                    observed = [ONE*by_site[s] for s in world.sites]
                    if observed != wanted:
                        raise AssertionError((observed, wanted))
                    trace.append(tuple(observed))
                for u, dest, root, count in plan:
                    for _ in range(count):
                        world.pulse(u, loss)
                    world.slide(root, u, dest)
        if world.shape() != shape:
            raise AssertionError("core did not return")
    counts = world.counts
    nloss = initial-len(world.adj)
    if (counts["flights"]*ONE != reference["marks"]*turns or
            counts["terminal"] != loss*counts["flights"] or
            nloss != counts["terminal"] or nloss != counts["erase"]-counts["birth"]):
        raise AssertionError(counts)
    return initial, counts, trace


def occupancy(n):
    size = 3*n
    initial = frozenset(range(0, size, 3))
    todo, seen = deque([initial]), {initial}
    arcs = 0
    while todo:
        state = todo.popleft()
        steps = 0
        for u in state:
            v = (u+1) % size
            if v in state:
                continue
            steps += 1
            nxt = (state-{u}) | {v}
            if nxt not in seen:
                todo.append(nxt)
                seen.add(nxt)
        if not steps:
            raise AssertionError("deadlock")
        arcs += steps
    if len(seen) != sum(1 for _ in combinations(range(size), n)):
        raise AssertionError("missing states")
    print("occupancy", n, len(seen), arcs)


def asynchronous(high):
    n = len(FOLDED[0])
    goal = cycle(*FOLDED)[0]["marks"]//ONE
    world = World(FOLDED, 4*n+3)
    travel = Counter({root: 0 for u, dest, root, count in world.options()})
    marks, largest = 0, 0
    for tick in range(1, 5001):
        choices = world.options()
        u, dest, root, visits = (max if high else min)(choices)
        world.slide(root, u, dest)
        marks += visits
        travel[root] += 1
        spread = max(travel.values())-min(travel.values())
        largest = max(largest, spread)
        if spread > 2*n or abs(marks*3*n*n-tick*goal) > 6*n**4:
            raise AssertionError((spread, marks))
    print("async", high, marks, "max hop spread", largest)


def run(extra):
    pairs = [SQUARE]
    if extra:
        pairs += [DRIFT, FOLDED]
    for j, pair in enumerate(pairs):
        for loss in (False, True):
            out = sync(pair, 2, 4*len(pair[0])+3, loss)
            print("pair", j, "loss", loss, out[0], dict(out[1]), flush=True)
            if extra and out != sync(pair, 2, 4*len(pair[0])+3, loss, True):
                raise AssertionError("relabeling")
    if extra:
        if sync(SQUARE, 1, 6, True)[1]["terminal"] != 16:
            raise AssertionError("supply")
        try:
            sync(SQUARE, 1, 3, True)
        except SupplyDepleted as e:
            if e.args != (4,):
                raise AssertionError("depletion at wrong round") from e
            print("depleted on second round")
        else:
            raise AssertionError("finite supply not depleted")
        for n in [2, 3, 4]:
            occupancy(n)
        for order in (False, True):
            asynchronous(order)
        print("word graphs and terminal controls passed")


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("checks require Python without -O")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve", "prepare"])
    mode = parser.parse_args().mode
    if mode == "prepare":
        world = World(SQUARE, 19)
        verify_preparation("square", len(world.adj), world.edges)
    else:
        run(mode == "reserve")
