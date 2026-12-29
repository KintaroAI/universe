"""Enumerate small cubic emission rules with exact spatial and angular moments."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
import argparse
import math


def insist(condition, msg):
    if not condition:
        raise AssertionError(msg)


def orbit(v):
    return sorted({tuple(x*y for x, y in zip(p, s))
                   for s in product((-1, 1), repeat=3) for p in permutations(v)})


def mixture(parts):
    sites = {}
    for v, weight in parts:
        points = orbit(v)
        for at in points:
            sites[at] = F(weight)/len(points)
    insist(sum(sites.values()) == 1 and min(sites.values()) > 0, "weights")
    return sites


def moment(cloud, powers):
    i, j, k = powers
    return sum(w*x**i*y**j*z**k for (x, y, z), w in cloud.items())


def double_factorial(n):
    return math.prod(range(n, 0, -2))


def mismatches(cloud, degree):
    # Continuous sphere average, with the same distribution of radii.
    radial = sum(w*(x*x+y*y+z*z)**(degree//2) for (x, y, z), w in cloud.items())
    bad = []
    for i in range(degree+1):
        for j in range(degree-i+1):
            powers = i, j, degree-i-j
            target = 0
            if all(p % 2 == 0 for p in powers):
                target = radial*math.prod(double_factorial(p-1) for p in powers)
                target /= double_factorial(degree+1)
            actual = moment(cloud, powers)
            if actual != target:
                bad.append((powers, actual-target))
    return bad


def cost(cloud):
    return math.lcm(*(w.denominator for w in cloud.values()))


def quartic(v):
    a, b, c = v
    return 5*(a**4+b**4+c**4)-3*(a*a+b*b+c*c)**2


def candidates(upper):
    # A single linear equation on normalized orbit weights.
    # A feasible point has a vertex with one or two active orbits.
    for r2 in range(1, upper+1):
        shapes = [(i, j, k) for i in range(1, math.isqrt(r2)+1)
                  for j in range(i+1) for k in range(j+1) if i*i+j*j+k*k == r2]
        for v in shapes:
            if quartic(v) == 0:
                yield r2, [(v, F(1))]
        for a, b in combinations(shapes, 2):
            u, v = quartic(a), quartic(b)
            if u*v < 0:
                w = F(v, v-u)
                yield r2, [(a, w), (b, 1-w)]


def check_orbits(reserve):
    count = 0
    for r2, support in candidates(36 if reserve else 9):
        cloud = mixture(support)
        for deg in range(1, 5):
            insist(not mismatches(cloud, deg), (r2, support, deg))
        if not count:
            insist(r2 == 9 and dict(support)[(3, 0, 0)] == F(13, 40), "first")
            insist(cost(cloud) == 960 and len(cloud) == 30, "minimal count at 3")
        count += 1
        print("squared radius", r2, "poses", len(cloud), "cycle", cost(cloud),
              "sixth", "-" if not reserve else not mismatches(cloud, 6))
    insist(count, "no orbit")
    axes = (1, 0, 0)
    alternatives = [((1, 1, 0), F(1, 2), 24)]
    if reserve:
        alternatives.append(((1, 1, 1), F(6, 7), 56))
    for other, w, n in alternatives:
        cloud = mixture([(axes, w), (other, 1-w)])
        insist(not mismatches(cloud, 4) and cost(cloud) == n, "mixed lengths")
        insist(mismatches(cloud, 6), "sixth order failure")
        insist(mismatches(mixture([(axes, w/2), (other, 1-w/2)]), 4), "broken")
        # Scale by a common factor so the coefficient of the Laplacian is one.
        scale = 2/moment(cloud, (2, 0, 0))
        axis_weight, diagonal = scale*cloud[axes], scale*cloud[other]
        insist(2*axis_weight+sum((1 for a in orbit(other) if a[0]))*diagonal == 2,
                "normalization")
        print("neighbors", len(cloud), "cycle", n, "link weights", axis_weight, diagonal)
        if other == (1, 1, 0):
            insist(axis_weight == F(1, 3) and diagonal == F(1, 6), "face stencil")


def error(cloud, direction, r):
    """Relative radial discrepancy of discrete emitters in an isotropic continuum."""
    n = tuple(x/math.hypot(*direction) for x in direction)
    radial = []
    for origin, w in cloud.items():
        d = tuple(x*r-y for x, y in zip(n, origin))
        part = sum(x*y for x, y in zip(n, d))/math.hypot(*d)**3
        radial.append(float(w)*r*r*part)
    return abs(math.fsum(radial)-1)


def field(reserve):
    axes = mixture([((3, 0, 0), 1)])
    mixed = mixture([((3, 0, 0), F(13, 40)), ((2, 2, 1), F(27, 40))])
    dirs = [(1, 0, 0), (1, 1, 0), (1, 1, 1)]
    if reserve:
        dirs.append((2, 3, 6))
    for r in ([48, 96] if reserve else [12, 24]):
        errors = [[error(cloud, d, r) for d in dirs] for cloud in (axes, mixed)]
        print("radius", r, "max radial", *(f"{max(row):.10g}" for row in errors),
              "ratio", f"{max(errors[0])/max(errors[1]):.6g}")
        if not reserve:
            insist(max(errors[0]) > 10*max(errors[1]), "tenfold")
    if reserve:
        for cloud, expected in ((axes, 4), (mixed, 6)):
            power = math.log2(error(cloud, dirs[0], 48)/error(cloud, dirs[0], 96))
            print("axial power", f"{power:.6f}", "expected", expected)
            insist(abs(power-expected) <= 0.2, "power")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=("small", "reserve"))
    reserved = parser.parse_args().group == "reserve"
    check_orbits(reserved)
    field(reserved)
