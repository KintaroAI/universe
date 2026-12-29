"""U-002c.02. Rational enclosure of the out-of-plane half-period map.

No floating-point arithmetic in decisions. Time variable is tan(eta/2)
on the first quadrant and 1-tan((pi-eta)/2) on the second quadrant.
All tuple endpoints denote integers times 2**-72.
"""

import argparse
from fractions import Fraction as F


UNIT = 1 << 72


def down(x):
    return (x.numerator*UNIT)//x.denominator


def up(x):
    return -down(-x)


def enclose(x, y):
    return down(min(x, y)), up(max(x, y))


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def product(x, y, divisor=1):
    values = [a*b for a in x for b in y]
    scale = divisor*UNIT
    return min(values)//scale, -(-max(values)//scale)


def absolute(x):
    return max(-x[0], x[1])


def enlarge(x, width):
    return x[0]-width, x[1]+width


def ceiling(n, d):
    if d <= 0:
        raise ArithmeticError("step too large")
    return -(-n//d)


def advance(x, v, a, b):
    # A,B bound step length times absolute coefficient in x'=a*v,
    # v'=b*x. Use integrated absolute inequalities on the whole step.
    A, B = absolute(a), absolute(b)
    X, V = absolute(x), absolute(v)
    xmax = ceiling((UNIT*X+A*V)*UNIT, UNIT*UNIT-A*B)
    vmax = V+ceiling(B*xmax, UNIT)
    during_x = enlarge(x, ceiling(A*vmax, UNIT))
    during_v = enlarge(v, ceiling(B*xmax, UNIT))
    return add(x, product(a, during_v)), add(v, product(b, during_x))


def trace_interval(s, subdivisions, mode=2, chi=F(0)):
    one, zero = (UNIT, UNIT), (0, 0)
    columns = [(one, zero), (zero, one)]
    for quadrant in [0, 1]:
        rho = (1-s)/(1+s)
        if quadrant:
            rho = 1/rho
        step = F(1, subdivisions)
        for j in range(subdivisions):
            t0, t1 = j*step, (j+1)*step
            if quadrant:
                t0, t1 = 1-t1, 1-t0
            # Each coefficient factor is monotone or constant here.
            jac = lambda t: step*2/(1+t*t)
            d = lambda t: rho*(1+t*t)/(1+rho*rho*t*t)
            negq = lambda t: F(mode**2, 4)*((1-chi*chi)*d(t)**2-1)
            a = enclose(jac(t0), jac(t1))
            b = product(a, enclose(negq(t0), negq(t1)))
            columns = [advance(x, v, a, b) for x, v in columns]
    cross = product(columns[0][1], columns[1][0])
    return tuple(F(2*UNIT+4*x, UNIT) for x in cross)


def certify(s, verbose=True):
    for power in range(6, 15):
        count = 2**power
        lo, hi = trace_interval(s, count)
        if hi < -2 or lo > 2:
            verdict = "growth"
        elif -2 < lo and hi < 2:
            verdict = "bounded"
        else:
            verdict = "undecided"
        if verbose:
            print("s", s, "N", count, "trace", float(lo), float(hi), verdict)
        if verdict != "undecided":
            break
    return verdict, lo, hi


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    extra = parser.parse_args().mode == "reserve"
    found = set()
    cases = [F(1, 5)]
    if extra:
        cases += [F(1, 10), F(2, 5), F(13, 20)]
    for s in cases:
        verdict, lo, hi = certify(s)
        found.add(verdict)
        if {"bounded", "growth"} <= found:
            break
    print("certified", *sorted(found))
