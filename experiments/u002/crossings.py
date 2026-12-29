"""U-002c.03. Counterpropagating words with an integer crossing yield.

A vector is a triple of integers in units 1/25. Space coordinates
are in half-step units times the same factor. Yields use units 1/625.
"""

import argparse
from collections import Counter, defaultdict
from itertools import accumulate, product
from math import isqrt

U = 25
ONE = U**2
ZERO = (0, 0, 0)
X, Y, Z = (U, 0, 0), (0, U, 0), (0, 0, U)


def add(a, b):
    return a[0]+b[0], a[1]+b[1], a[2]+b[2]


def neg(a):
    return -a[0], -a[1], -a[2]


def dot(a, b):
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]


def scale(q, a, d=1):
    if any(q*i % d for i in a):
        raise ArithmeticError("direction outside rational test set")
    return tuple(q*i//d for i in a)


def total(word):
    return tuple(map(sum, zip(*word)))


def phase(b):
    z = isqrt(ONE-dot(b, b))
    if dot(b, b)+z*z != ONE:
        raise ArithmeticError("nonrational test phase")
    return z


def make(a, b):
    """Local construction with edge sum a[i]+b[i]."""
    if not len(a) == len(b) > 0 or total(a) != neg(total(b)):
        raise ValueError("closure")
    if any(dot(p, p) != ONE for p in a):
        raise ValueError("first speed")
    edges = [add(u, v) for u, v in zip(a, b)]
    return list(accumulate(edges[:-1], add, initial=ZERO))


def step(positions, a, b):
    marks = [ONE-dot(u, v) for u, v in zip(a, b)]
    future = [add(x, v) for x, v in zip(positions, b)]
    return future, b[1:]+b[:1], marks


def cycle(a, b, *, keep=False):
    """Reference paths are used only for checks after a local update."""
    n = len(a)
    points = make(a, b)
    original = points.copy()
    A = list(accumulate(a, add, initial=ZERO))
    B = list(accumulate(b+b, add, initial=ZERO))
    shots, total_y, singular = 0, 0, False
    second = b
    logs = []
    for j in range(n):
        moved, shifted, marks = step(points, a, second)
        if min(marks) < 0:
            raise AssertionError("negative yield")
        singular |= max(marks) == 2*ONE
        if keep:
            logs.append((points, marks))
        for i, p in enumerate(moved):
            if p != add(A[i], B[i+j+1]):
                raise AssertionError("cumulative solution")
            if add(p, neg(points[(i+1) % n])) != neg(a[i]):
                raise AssertionError("neighbor message")
            if second[i] != b[(i+j) % n]:
                raise AssertionError("word")
        shots += len(marks)
        total_y += sum(marks)
        points, second = moved, shifted
    momentum = total(b)
    if shots != n*n or second != b or points != [add(x, momentum) for x in original]:
        raise AssertionError("closure or encounters")
    pp = dot(momentum, momentum)
    if total_y != n*n*ONE+pp:
        raise AssertionError("moving target")
    if pp and (total_y == n*n*ONE or total_y == n*n*ONE-pp):
        raise AssertionError("negative controls")
    rest2 = n*n*ONE-pp
    winding = sum(map(phase, b))
    if rest2 < winding**2 or (rest2 == winding**2) != (len(set(b)) == 1):
        raise AssertionError("mass bound")
    details = dict(moving=pp > 0, singular=singular, null=rest2 == 0,
                   minimum=rest2 == winding**2, marks=total_y, winding=winding)
    return details, logs


def subdivide(word, m):
    return tuple(p for p in word for _ in range(m))


def check_case(a, b):
    data, log = cycle(a, b)
    for m in (2, 3):
        changed, _ = cycle(subdivide(a, m), subdivide(b, m))
        if (changed["marks"] != m*m*data["marks"] or
                changed["winding"] != m*data["winding"]):
            raise AssertionError("subdivision")
    return data


def enumerate_words(dims, maximum):
    alphabet = (X, Y, Z)[:dims]
    alphabet += tuple(map(neg, alphabet))
    counts = Counter()
    for n in range(1, maximum+1):
        bank = defaultdict(list)
        for b in product(alphabet+(ZERO,), repeat=n):
            bank[total(b)].append(b)
        for a in product(alphabet, repeat=n):
            for b in bank[neg(total(a))]:
                data = check_case(a, b)
                counts.update({k: int(data[k]) for k in
                               ("moving", "singular", "null", "minimum")})
                counts["cases"] += 1
                counts["crossings"] += n*n
    print(dims, "dimensions", dict(counts))
    return counts


def boost():
    # A rest polygon aligned with a rotated basis, then boost along i.
    i, j, k = (15, 20, 0), (-20, 15, 0), Z
    axes = (i, j, k, neg(i), neg(j), neg(k))
    a = subdivide(axes, 8)
    rest = check_case(a, (ZERO,)*len(a))
    other = (scale(3, i, 5), scale(4, j, 5), scale(3, k, 5))
    tilted = check_case(axes, other+tuple(map(neg, other)))
    if tilted["moving"] or tilted["singular"] or tilted["minimum"]:
        raise AssertionError("regular warped loop")

    b0 = scale(3, i, 5)
    moving, ends = [], [0]
    for u in axes:
        if u == i:
            v, length = i, 4
        elif u == neg(i):
            v, length = neg(i), 16
        else:
            v, length = add(scale(4, u, 5), neg(b0)), 10
        moving.extend([v]*length)
        ends.append(len(moving))
    b = (b0,)*len(moving)
    data = check_case(tuple(moving), b)
    if (not data["minimum"] or data["singular"] or
            data["winding"] != rest["winding"] or 4*len(b) != 5*len(a)):
        raise AssertionError("saturated boost")
    points = make(tuple(moving), b)+[ZERO]
    for u, start, end in zip(axes, ends, ends[1:]):
        edge = add(points[end], neg(points[start]))
        target = scale(32, u, 5) if dot(u, i) else scale(8, u)
        if edge != target:
            raise AssertionError("length contraction")
    ctrl = check_case(tuple(moving), (scale(4, i, 5), ZERO,
                                     scale(4, i, 5), scale(4, i, 5))*15)
    if ctrl["minimum"] or ctrl["marks"] != data["marks"] or ctrl["singular"]:
        raise AssertionError("different excitation")
    print("rest, boost, uneven", [(len(w), d["marks"]//ONE, d["winding"]//U)
                                  for w, d in [(a, rest), (b, data), (b, ctrl)]])
    print("regular boost and length checks passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    extra = parser.parse_args().mode == "reserve"
    enumerate_words(1, 5)
    if extra:
        enumerate_words(2, 4)
        boost()
