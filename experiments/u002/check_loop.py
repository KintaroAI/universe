"""U-002c.01. Algebra for a tension and phase on a closed line."""

import argparse
from fractions import Fraction as F

import mpmath as mp
import sympy as sp


def check(expr):
    if sp.trigsimp(sp.simplify(expr)) != 0:
        raise AssertionError(expr)


def formal():
    a, b, r, z, c, p, e = sp.symbols("a b r z c p e", positive=True)
    u, g, time, s = sp.symbols("u g time s", real=True)
    w = a*r+b/r
    check((w-2*a*z-a*(r-z)**2/r).subs(b, a*z*z))
    check((sp.diff(w, r, 2)-2*a/r).subs(b, a*r*r))
    A, B = sp.exp(-u), sp.exp(g*u)
    h = A*sp.sqrt((c*p/B)**2+w.subs(r, B*r)**2)
    j = -sp.diff(h, u)
    check(j-h-g*(p*sp.diff(h, p)-r*sp.diff(h, r)))
    check(((j*h-2*(c**2*p*p+w*b/r)).subs({g: 1, u: 0})))
    # y = e²/(4a²) * (...) and b determined by e and s
    omega = 2*a*c/e
    d = 1+s*s+2*s*sp.cos(omega*time)
    y = e**2*d/(4*a**2)
    q = e**2*(1-s*s)/(4*a)
    check(sp.diff(y, time)**2-4*c**2/e**2*(-a**2*y*y+(e**2-2*a*q)*y-q*q))
    check(sp.diff(y, time, 2)*e/(2*c**2)+e*s*sp.cos(omega*time))
    check(c*(a+q/y)/e-omega*(1+(1-s*s)/d)/2)
    # Static pieces with different scaling dimensions
    for dim in (-1, 1, 2, 3):
        component = A*(B*r)**dim
        check((-sp.diff(component, u)-(1-dim)*component).subs(g, 1))
    print("minimum, virial, rate, motion, phase and static components checked")


def profiles(extra):
    # Divide a turn into rational lengths. Minimize gradients at fixed
    # length. Compare equal-perimeter rectangles and perturbed increments.
    shapes = [[1]*4]
    if extra:
        shapes += [[1, 3, 1, 3], [15, 4, 15, 4], [1, 1, 1, 1, 2, 5]]
    controls = 0
    for shape in shapes:
        lengths = [F(z, sum(shape)) for z in shape]
        energy = lambda turns: sum(t*t/x for t, x in zip(turns, lengths))
        if energy(lengths) != 1:
            raise AssertionError("shape")
        for i in range(len(lengths)):
            turns = lengths.copy()
            turns[i] += F(1, 13)
            turns[i-1] -= F(1, 13)
            if sum(turns) != 1 or energy(turns) <= 1:
                raise AssertionError("minimum")
            controls += 1
    # Dropping either component removes the minimum.
    for x in [F(1, 10), F(1, 1), F(2), F(15)]:
        if not (x/2 < x and 1/(2*x) < 1/x):
            raise AssertionError("controls")
    print("fixed-length profiles", len(shapes), "uneven turns", controls)


def circuit(extra):
    mp.mp.dps = 35
    cases = ["0.5"]
    if extra:
        cases += ["0", "0.23", "0.99", "0.999"]
    for t in cases:
        s = mp.mpf(t)
        f = lambda x: (1+(1-s*s)/(1+s*s+2*s*mp.cos(x)))/2
        turns = mp.quad(f, [0, mp.pi, 2*mp.pi])/(2*mp.pi)
        if abs(turns-1) > mp.mpf("1e-25"):
            raise AssertionError((s, turns))
    print("optical integrals", len(cases))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    extra = parser.parse_args().mode == "reserve"
    formal()
    profiles(extra)
    circuit(extra)
