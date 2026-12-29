"""Infinite-lattice Fourier benchmark. Never called by the time-stepper."""

import argparse
import functools
import itertools
import math

import numpy as np

R = np.longdouble
PI = np.arccos(R(-1))
ORIGIN = (0, 0, 0)


def require(ok, msg):
    if not ok:
        raise AssertionError(msg)


def legendre_unit(n):
    """Gauss-Legendre nodes on (0,1), polishing all nodes in extended precision."""
    z = np.cos(PI*(np.arange(n, dtype=R)+R("0.75"))/(n+R("0.5")))
    for _ in range(16):
        p, q = np.ones_like(z), z
        for k in range(2, n+1):
            p, q = q, ((2*k-1)*z*q-(k-1)*p)/k
        deriv = n*(p-z*q)/(1-z*z)
        step = q/deriv
        if np.max(np.abs(step)) < 4*np.finfo(R).eps:
            break
        z -= step
    else:
        raise ArithmeticError("Legendre roots")
    x = (z+1)/2
    w = 1/((1-z*z)*deriv*deriv)
    for p in (0, 1, 8, 20, 2*n-1):
        require(abs((p+1)*np.sum(w*x**p)-1) < 2048*np.finfo(R).eps, "moment")
    return x, w


def edges(stencil):
    require(stencil in (7, 19), "stencil")
    for e in itertools.product((-1, 0, 1), repeat=3):
        n = sum(abs(v) for v in e)
        if n == 1:
            yield e, (R(1) if stencil == 7 else R(1)/3)
        if n == 2 and stencil == 19:
            yield e, R(1)/6


def plus(p, q):
    return tuple(x+y for x, y in zip(p, q))


class Reference:
    def __init__(self, stencil, order):
        self.edges = list(edges(stencil))
        t, w = legendre_unit(order)
        # Reduce a triangle in a square to tensor Gauss quadrature. The other
        # triangle is included by swapping the two cosines in the evaluation.
        self.x = (PI*t)[:, None]
        self.y = self.x*t[None, :]
        a, b = 4*np.sin(self.x/2)**2, 4*np.sin(self.y/2)**2
        corner = R(0) if stencil == 7 else R(1)/6
        A = a+b-corner*a*b
        B = 2*(1-corner*(a+b))
        root = np.sqrt(A*(A+2*B))
        self.kernel = w[None, :]*(w*t)[:, None]/root
        self.factor = B/(A+B+root)
        self.eval_sorted = functools.lru_cache(None)(self._eval)
        self.cosines = functools.lru_cache(40)(self._cosines)
        self.powers = functools.lru_cache(10)(self._powers)

    def _cosines(self, n):
        if not n:
            return R(1), R(1)
        return np.cos(self.x*n), np.cos(self.y*n)

    def _powers(self, k):
        return self.kernel*self.factor**k

    def _eval(self, i, j, k):
        a, b = self.cosines(i)
        c, d = self.cosines(j)
        return np.sum((a*d+c*b)*self.powers(k))

    def potential(self, site):
        return self.eval_sorted(*sorted(map(abs, site)))

    def current(self, site):
        return np.array([sum(w*e[i]*self.potential(plus(site, e)) for e, w in self.edges
                             if e[i])/2 for i in range(3)], dtype=R)

    def errors(self, site):
        u = np.array(site, dtype=R)
        r = np.sqrt(np.dot(u, u))
        return np.array([4*PI*r*self.potential(site)-1,
                         -4*PI*r*np.dot(self.current(site), u)-1])


def local(ref, extra):
    weight = sum(w for e, w in ref.edges)
    checks = [ORIGIN, (1, 0, 0), (2, 1, 0), (2, 2, 2)]
    if extra:
        checks += [(5, 4, 3), (-7, 3, -11), (4, 0, -7)]
    worst = 0
    for point in checks:
        here = ref.potential(point)
        average = sum(w*ref.potential(plus(point, e)) for e, w in ref.edges)/weight
        worst = max(worst, abs((here-average)*weight - int(point == ORIGIN)))
        flipped = tuple(-x for x in reversed(point))
        worst = max(worst, abs(ref.potential(flipped)-here))
        worst = max(worst, max(abs(ref.current(point) + ref.current(flipped)[::-1])))
    if extra:
        # An asymmetric cloud. Stop on the first step if its dot with (2,3,6)
        # is positive, else take one more step with the same transition.
        vals = []
        for e, w in ref.edges:
            if sum(a*b for a, b in zip(e, (2, 3, 6))) > 0:
                vals.append((e, w/weight))
            else:
                vals.extend((plus(e, f), w*a/weight**2) for f, a in ref.edges)
        for p in ((11, 5, 8), (0, 3, 0), (16, -7, 1)):
            measured = sum(w*ref.potential(plus(p, e)) for e, w in vals)
            worst = max(worst, abs(measured - ref.potential(p)))
    require(worst < 1e-11, ("lattice identity", worst))
    return worst


def evaluate(stencil, rlist, order, extra):
    ref = Reference(stencil, order)
    worst = local(ref, extra)
    raw, errors = [], []
    for r in rlist:
        pos = (r, 0, 0)
        raw.append([ref.potential(pos), ref.current(pos)[0]])
        errors.append(ref.errors(pos))
    if extra:
        for pos in ((2, 2, 1), (8, 8, 4), (32, 32, 16)):
            raw.append([ref.potential(pos), *ref.current(pos)[:1]])
    return np.array(raw), np.array(errors), worst


def symbolic():
    import sympy as s
    x, y, z = xyz = s.symbols("x y z", real=True)
    r = s.sqrt(x*x+y*y+z*z)
    one = {x: 1, y: 0, z: 0}

    def power(f, n):
        return sum(s.diff(f, a, n) for a in xyz)

    for stencil, target in ((7, (s.Rational(1, 4), s.Rational(7, 4))),
                            (19, (-s.Rational(1, 12), -s.Rational(3, 2)))):
        if stencil == 7:
            correction = -power(r, 4)/24
            instrument = s.diff(1/r, x, 3)/6
        else:
            correction = power(r, 6)/180 - power(1/r, 4)/72
            instrument = s.diff(1/r, x, 5)/120
            for a in (y, z):
                instrument += s.diff(1/r, x, 3, a, 2)/36 + s.diff(1/r, x, a, 4)/72
        actual = (correction.subs(one), -(s.diff(correction, x)+instrument).subs(one))
        require(actual == target, (actual, target))
        print("formal expansion", stencil, actual)


def compare(stencil, extra):
    rlist = (64, 128) if extra else (8, 16, 32)
    low, high = (144, 224) if extra else (72, 112)
    raw0, estimates, worst0 = evaluate(stencil, rlist, low, extra)
    raw, result, worst = evaluate(stencil, rlist, high, extra)
    delta = np.max(np.abs(raw0-raw))
    require(delta < 1e-12, ("quadratures", delta))
    print(f"rule {stencil} identities {max(worst,worst0):.3g} quadrature {delta:.3g}")
    power = 2 if stencil == 7 else 4
    target = np.array([.25, 1.75] if stencil == 7 else [-1/12, -1.5])
    for r, row, alt in zip(rlist, result, estimates):
        print("r", r, "relative", *(f"{v:.9g}" for v in row),
              "scaled", *(f"{v*r**power:.9g}" for v in row))
        if extra:
            for compare_row in (row, alt):
                require(max(abs(compare_row*r**power/target-1)) < .05, "coefficient")
    slopes = np.log2(abs(result[-2]/result[-1]))
    print("orders", *(f"{s:.7g}" for s in slopes))
    if extra:
        require(max(abs(slopes-power)) < .15, "slope")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=("small", "reserve"))
    option = parser.parse_args().group
    require(np.finfo(R).nmant >= 63, "requires extended precision")
    if option == "small":
        symbolic()
    for s in (7, 19):
        compare(s, option == "reserve")
