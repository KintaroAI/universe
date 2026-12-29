"""Exact centered grid divergence, with translation-periodic local crossing words."""

from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"u002"))
from observer_marks import DRIFT, FOLDED, SQUARE, U, X, Y, Z, ZERO, corners, neg, total


def unit(v):
    assert all(x % U == 0 for x in v)
    return tuple(x//U for x in v)


AXES = tuple(map(unit, [X, Y, Z, neg(X), neg(Y), neg(Z)]))
REGULAR = ((X, neg(X), X, neg(X)), (Y, Z, neg(Y), neg(Z)))


@lru_cache(maxsize=None)
def mask(p, q, collapsed):
    choices = list(AXES)*(2 if collapsed else 1)+[ZERO]
    choices.remove(p)
    choices.remove(q)
    nodes = Counter({(0, ZERO): 1})
    for step in choices:
        moves = Counter()
        for (t, v), w in nodes.items():
            x = tuple(i-j for i, j in zip(v, step))
            moves[t+1, x] += w
        nodes.update(moves)
    assert sum(nodes.values()) == 2**len(choices)
    assert all(sum(map(abs, x)) <= t and z > 0 for (t, x), z in nodes.items())
    return nodes


def test(words, collapsed, mode):
    n = len(words[0])
    drift = unit(total(words[1]))
    field = Counter()
    net, seen = 0, 0
    for t, pos, first, second in corners(words):
        p, q = unit(first), unit(second)
        y = 1+sum(x*z for x, z in zip(p, q))
        net += y
        if mode == "drop" and y == 0:
            continue
        if mode == "point":
            weights = {(0, ZERO): 1}
        elif mode == "common":
            weights = mask(AXES[0], ZERO, collapsed)
        else:
            weights = mask(p, q, collapsed)
        u, v = (1, *p), (1, *q)
        assert 2*y == sum(2*x*z for x, z in zip(u, v))
        matrix = [(i, j, u[i]*v[j]+v[i]*u[j]) for i, j in product(range(4), repeat=2)]
        for (delay, loc), w in weights.items():
            seen += y*w
            address = (t+2+delay, *(x+z for x, z in zip(unit(pos), loc)))
            for i, j, value in matrix:
                if value:
                    field[address, i, j] += w*value
    norm = 1 if mode == "point" else 2**(11 if collapsed else 5)
    assert seen == norm*net
    assert net == n*n+sum(x*x for x in drift)
    residual = Counter()
    for (address, i, j), value in field.items():
        for sign in [-1, 1]:
            x = list(address)
            x[i] += sign
            m, t = divmod(x[0], n)
            place = tuple(a-m*b for a, b in zip(x[1:], drift))
            residual[t, place, j] += sign*value
    bad = sum(x != 0 for x in residual.values())
    if mode == "local":
        assert bad == 0
    return bad


if __name__ == "__main__":
    cases = [(SQUARE, False)]
    if sys.argv[1:] == ["reserve"]:
        cases.extend([(REGULAR, False), (DRIFT, True), (FOLDED, True)])
    for words, collapsed in cases:
        print("point common local drop",
              [test(words, collapsed, kind) for kind in ["point", "common", "local", "drop"]])
    print("exact grid checks", len(cases))
