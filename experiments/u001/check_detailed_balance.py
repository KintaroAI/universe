"""Exact unlabelled state probabilities for three measures on inverse graph moves."""
from array import array
from collections import Counter, deque
from fractions import Fraction as F
from itertools import combinations, permutations
from math import factorial, prod
import sys

from check_inverse import recoveries
from check_inverse_drift import adjacency, edge, splits
from check_rewrites import merge


class Orbits:
    """Cache each class once, including its stabilizer under all n! permutations."""

    def __init__(self, n):
        self.n = n
        self.pairs = list(combinations(range(n), 2))
        self.index = {e: i for i, e in enumerate(self.pairs)}
        self.images = [[1 << self.index[edge(p[u], p[v])] for u, v in self.pairs]
                       for p in permutations(range(n))]
        self.representative = array("i", [-1]) * (1 << len(self.pairs))
        self.classes = {}

    def identify(self, edges):
        positions = [self.index[e] for e in edges]
        mask = sum(1 << i for i in positions)
        result = self.representative[mask]
        if result < 0:
            orbit = set()
            for image in self.images:
                bits = 0
                for i in positions:
                    bits |= image[i]
                orbit.add(bits)
            result = min(orbit)
            for bits in orbit:
                self.representative[bits] = result
            canonical = {e for i, e in enumerate(self.pairs) if result & (1 << i)}
            self.classes[result] = canonical, factorial(self.n)//len(orbit)
        return self.n, result


def connected(cap):
    # Delete a leaf of a spanning tree to see that some such extension exists.
    layers = {i: Orbits(i) for i in range(1, cap+1)}
    layers[1].identify(set())
    for i in range(1, cap):
        for links, _ in layers[i].classes.values():
            for mask in range(1, 1 << i):
                layers[i+1].identify(links | {(j, i) for j in range(i) if mask & (1 << j)})
    return layers


def transitions(layers, n, edges):
    """Sum all channels to each target, retaining rejected and capped mass."""
    adj = adjacency(n, edges)
    D = max(1, 2*len(edges))
    forward, back, matched = Counter(), Counter(), Counter()
    births = 0
    for v in range(n):
        choices = max(1, len(adj[v])-1)
        for _, _, child in splits(edges, v, n):
            births += 1
            if n < len(layers):
                forward[layers[n+1].identify(child)] += 1
        for w in adj[v]:
            count = recoveries(edges, v, w)
            assert count in (0, 1)
            if not count:
                continue
            reduced = {edge(a-(a>w), b-(b>w)) for a, b in merge(edges, v, w)}
            state = layers[n-1].identify(reduced)
            back[state] += 1
            matched[state] += F(1, choices)
    Z = births + sum(back.values())
    assert births == (sum(len(row)*max(1, len(row)-1) for row in adj) if n > 1 else 1)
    if n > 2:
        assert 2*sum(matched.values()) <= D
        assert 2*sum(back.values()) <= births

    raw, corrected, uniform = Counter(), Counter(), Counter()
    for v in range(n):
        if n == len(layers):
            break
        for _, _, child in splits(edges, v, n):
            other = layers[n+1].identify(child)
            raw[other] += F(1, 2*D*max(1, len(adj[v])-1))
    corrected.update(raw)
    for other, amount in forward.items():
        uniform[other] = F(amount, Z)
    for other, amount in back.items():
        raw[other] = F(amount, 2*D)
        corrected[other] = matched[other]/(2*D)
        uniform[other] = F(amount, Z)
    node = layers[n].identify(edges)
    ceiling = n == len(layers)
    raw[node] = F(D-sum(back.values()), 2*D) + F(ceiling, 2)
    corrected[node] = (D-sum(matched.values(), F(0)))/(2*D) + F(ceiling, 2)
    uniform[node] = F(births if ceiling else 0, Z)
    for law in (raw, corrected, uniform):
        assert min(law.values()) >= 0 and sum(law.values()) == 1
    assert set(raw) == set(corrected) == set(uniform)
    gain = (F(1, 2)-sum(matched.values(), F(0))/(2*D), F(2*births-Z, Z))
    return D, Z, (raw, corrected, uniform), gain


def cycle(parent, a, b):
    def path(x):
        result = [x]
        while parent[x] is not None:
            x = parent[x]
            result.append(x)
        return result

    left, right = path(a), path(b)
    while len(left) > 1 and len(right) > 1 and left[-2] == right[-2]:
        left.pop()
        right.pop()
    return left[::-1]+right


def run(cap):
    layers = connected(cap)
    graph, mass = {}, {}
    totals = [0, 1, 1, 4, 38, 728, 26704]
    for n, layer in layers.items():
        count = sum(factorial(n)//aut for _, aut in layer.classes.values())
        if n < len(totals):
            assert count == totals[n]
        minimum = [F(1), F(1)]
        for mask, (edges, aut) in sorted(layer.classes.items()):
            key = (n, mask)
            D, Z, graph[key], gain = transitions(layers, n, edges)
            minimum = [min(a, b) for a, b in zip(minimum, gain)]
            mass[key] = None, F(D, aut), F(Z, aut)
        if n == 3:
            assert minimum == [F(1, 4), F(1, 3)]
        print(n, "classes", len(layer.classes), "labeled", count, "min gains uncapped", *minimum)

    links = 0
    for g, laws in graph.items():
        for h in laws[0]:
            if g == h:
                continue
            links += 1
            for i in range(3):
                assert graph[h][i][g] > 0
                if i:
                    assert mass[g][i]*laws[i][h] == mass[h][i]*graph[h][i][g], (g, h, i)
    print("states", len(graph), "pairs", links//2, "both balanced measures verified")

    # Test whether *any* positive weights exist for the original probabilities.
    origin = (1, 0)
    parent, weight = {origin: None}, {origin: F(1)}
    queue = deque([origin])
    witness = None
    while queue:
        g = queue.popleft()
        for h in sorted(graph[g][0]):
            if g == h:
                continue
            implied = weight[g]*graph[g][0][h]/graph[h][0][g]
            if h not in parent:
                parent[h] = g
                weight[h] = implied
                queue.append(h)
            elif implied != weight[h]:
                path = cycle(parent, g, h)
                if witness is None or len(path) < len(witness):
                    witness = path
    print("singleton component", len(parent), "balanced original", witness is None)
    if witness:
        for g, h in zip(witness, witness[1:]):
            n, mask = g
            edges = layers[n].classes[mask][0]
            print(g, sorted(edges), "forward", graph[g][0][h], "reverse", graph[h][0][g])
        for i, name in enumerate(("original", "matched", "uniform")):
            f = prod(graph[g][i][h] for g, h in zip(witness, witness[1:]))
            b = prod(graph[h][i][g] for g, h in zip(witness, witness[1:]))
            print(name, "products", f, b, "ratio", f/b)
            assert (f == b) == (i != 0)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2 or not 2 <= int(sys.argv[1]) <= 7:
        raise SystemExit("Usage: python3 check_detailed_balance.py MAX_SITES (2..7)")
    run(int(sys.argv[1]))
