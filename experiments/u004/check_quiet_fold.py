"""U-004c.03. Exact tests of equal-mark source footprints."""

from collections import Counter
from itertools import product

ZERO = (0, 0, 0)
UP = (0, 0, 1)
SITES = (ZERO,)+tuple(x for x in product(range(-1, 2), repeat=3)
                      if sum(map(abs, x)) == 1)
FILTER = {x: 1+(x == ZERO) for x in SITES}


def convolve(left, right):
    out = Counter()
    for a, m in left.items():
        for b, n in right.items():
            out[tuple(x+y for x, y in zip(a, b))] += m*n
    return dict(out)


def values():
    # Phases are powers of i, exponents in {1,2,3}. Use pairs of integers.
    powers = ((1, 0), (0, 1), (-1, 0), (0, -1))
    for phase in product((1, 2, 3), repeat=3):
        if phase.count(2) == 1:
            yield [powers[sum(a*b for a, b in zip(p, phase)) % 4] for p in SITES]


def patterns(size, n=7):
    if n == 1:
        yield (size,)
    else:
        for x in range(size+1):
            for rest in patterns(size-x, n-1):
                yield (x,)+rest


def run():
    rows = [v for row in values() for v in zip(*row)]
    surviving, num = [], 0
    for size in range(9):
        for coeffs in patterns(size):
            num += 1
            if all(sum(m*b for m, b in zip(coeffs, row)) == 0 for row in rows):
                surviving.append(coeffs)
    if surviving != [(0,)*7, (2,)+(1,)*6] or len(rows) != 24:
        raise AssertionError(surviving)
    print("footprints", num, "surviving", len(surviving))
    trials = 0
    sites = [ZERO, UP, (4, -2, 8), (-1, 1, 0)]
    for vals in product(range(-2, 3), repeat=len(sites)):
        h = dict(zip(sites, vals))
        g = convolve(FILTER, h)
        for v in [lambda p: 1, *(lambda p, k=i: p[k] for i in range(3))]:
            result = sum(v(p)*m for p, m in g.items())
            if result != 8*sum(v(p)*m for p, m in h.items()):
                raise AssertionError("moments")
        trials += 1
    # Two stations can move oppositely and leave each occupied site unchanged.
    initial = Counter([ZERO, UP])
    if Counter([UP, ZERO]) != initial or sum(initial.values()) % 8 == 0:
        raise AssertionError("exchange")
    print("signed products", trials)


if __name__ == "__main__":
    run()
