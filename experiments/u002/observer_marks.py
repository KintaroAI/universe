"""Directional readings and exact cancellation on polygonal world sheets."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
import sys

from crossing_graph import DRIFT, FIRST, FOLDED, SECOND, SQUARE
from crossings import ONE, U, ZERO, X, Y, Z, add, cycle, dot, neg, scale, total


def frame(a):
    return (U, *a)


def observers():
    yield (1, 0, 0, 0), 1
    for a in FIRST:
        yield (5, *(3*x//U for x in a)), 4
    for a, b in [(X, Y), (Y, Z), (Z, X)]:
        yield (11, *(6*x//U for x in add(a, b))), 7


def pair(a, b):
    p, q = frame(neg(a)), frame(b)
    tr = -ONE-dot(a, b)
    readings = []
    for (t, *v), norm in observers():
        assert t*t-dot(v, v) == norm**2
        f = t*p[0]-dot(v, p[1:])
        g = t*q[0]-dot(v, q[1:])
        value = Q(2*f*g, norm**2)+tr
        assert value >= 0
        readings.append(value)
    assert readings[0] == ONE-dot(a, b)
    return readings


def corners(words):
    a, b = words
    _, history = cycle(a, b, keep=True)
    for t, (pos, _) in enumerate(history):
        for i, (x, first) in enumerate(zip(pos, a)):
            yield t-1, add(x, first), neg(first), b[(i+t) % len(b)]


def check(words):
    a, b = words
    n = len(a)
    drift = total(b)
    edges = Counter()
    stress = Counter()

    def edge(t, x, direction, sign):
        periods, tick = divmod(t, n)
        position = add(x, scale(-periods, drift))
        edges[tick, position, direction] += sign

    for t, x, p, q in corners(words):
        for u, v in [(p, q), (q, p)]:
            edge(t, x, u, -1)
            edge(t+1, add(x, v), u, 1)
            for i, j in product(range(4), repeat=2):
                stress[i, j] += frame(u)[i]*frame(v)[j]
    assert all(z == 0 for z in edges.values())
    expected = (U*n, *drift)
    assert all(stress[i, j] == 2*expected[i]*expected[j]
               for i, j in product(range(4), repeat=2))
    print("diamonds", n*n, "edges", len(edges), "drift", drift)


if __name__ == "__main__":
    check(SQUARE)
    if sys.argv[1:] == ["reserve"]:
        check(DRIFT)
        check(FOLDED)
        axes = ((15, 20, 0), (-20, 15, 0), Z)
        other = tuple(scale(k, a, 5) for k, a in zip([3, 4, 3], axes))
        warped = tuple(w+tuple(map(neg, w)) for w in [axes, other])
        check(warped)
        pairs = list(product(FIRST, SECOND))+list(product(*warped))
        data = [pair(*row) for row in pairs]
        assert pair(X, Y)[0] == pair(X, neg(Y))[0]
        assert pair(X, Y) != pair(X, neg(Y))
        assert pair(X, X)[0] == 0 and max(pair(X, X)) > 0
        print("crossing projections", len(data)*10)
