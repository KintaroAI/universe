"""U-005c.01. Response to a constant offset from a spherical layer."""

import argparse
from fractions import Fraction as F
import math

import mpmath as mp
import sympy as sp
import z3


def require(ok, msg):
    if not ok:
        raise AssertionError(msg)


def shells(extra):
    mp.mp.dps = 30
    cases = [(1, 1), (3, 7)]
    if extra:
        cases += [(2, 9), (5, 1)]
    maxerr, checks = 0, 0
    for r, mass in cases:
        kernel = lambda x: mp.quad(lambda t: mass/(2*mp.sqrt(x*x+r*r-2*x*r*t)), [-1, 1])
        for x in (mp.mpf(0), mp.mpf(r)/3, mp.mpf(r)*.75):
            maxerr = max(maxerr, abs(kernel(x)-mp.mpf(mass)/r),
                         abs(mp.diff(kernel, x)))
            checks += 1
    require(maxerr < 1e-23, "interior potential")
    print("uniform shell sites", checks, "max error", float(maxerr))


def transformations(extra):
    U, W, g = sp.symbols("U W g", real=True)
    m, v, c, cs = sp.symbols("m v c cs", positive=True)
    A, B = sp.exp(-U), sp.exp(g*U)
    Ks, Kt = A*B, B**3/A
    same = lambda a, b: sp.simplify(a-b) == 0
    shifted = lambda expr: expr.subs(U, U+W)
    a, b = A.subs(U, W), B.subs(U, W)
    jac = sp.diag(a, b, b, b)
    require(same(shifted(Ks)*b*b/jac.det(), Ks), "space Jacobian")
    require(same(shifted(Kt)*a*a/jac.det(), Kt), "time Jacobian")
    require(same(shifted(A)/a, A) and same(shifted(B)/b, B), "composition")
    speed2 = cs**2*Ks/Kt
    require(same(speed2*(B/A)**2, cs**2), "clock and ruler speed")
    require(not same((1-U-W), (1-U)*(1-W)), "linear control")
    for f in ([lambda z: 1-z/2, lambda z: 1-z/2+z*z/7-z**3/6] if extra
              else [lambda z: 1-z/2]):
        L = -m*c*c*A*f(B**2*v*v/(c**2*A**2))
        inertia = sp.diff(L, v, 2).subs(v, 0)
        force = sp.diff(L, U).subs(v, 0)
        require(same(inertia, m*B**2/A), "inertia")
        require(same(force/inertia, c**2*A**2/B**2), "supported release")
        require(same(shifted(L).subs(v, a*v/b)/a, L), "moving matter")
    require(same(Ks.subs(g, 1), 1) and same(Kt.subs(g, 1), sp.exp(4*U)), "linear branch")
    require(same(speed2.subs(g, -1), cs**2), "unchanged speed")
    require(not same(speed2.subs(g, 0), cs**2), "fixed ruler")
    print("composition, gradients and two Jacobians checked")


def controls(extra):
    # Independent slope constraints by a linear solver.
    a, b, s, t = z3.Reals("a b s t")
    solver = z3.SolverFor("QF_LRA")
    solver.add(a == -1, s == a+b, t+a == 3*b)
    for conditions, feasible in [
            ((s == 0, t == 0), False), ((s == 0, b != 1), False),
            ((t == s, b != -1), False), ((t == s, b == -1), True),
            ((s == 0, b == 1), True), ((b == 0, s == 0), False),
            ((t == 0, 3*b == -1), True), ((a == 0,), False)]:
        require(solver.check(*conditions) == (z3.sat if feasible else z3.unsat), conditions)
    ratios = [(F(3, 4), F(4, 3)), (F(5, 6), F(5, 6))]
    if extra:
        ratios += [(F(7, 9), F(4, 5)), (F(8, 11), F(15, 7))]
    for x, y in ratios:
        spatial, temporal = x*y, y**3/x
        require(spatial*y*y == temporal*x*x == x*y**3, "normalization")
        require((temporal == spatial) == (x == y), "speed")
        require((spatial == 1) == (x*y == 1), "linear")
    print("slope controls 8 scale changes", len(ratios))
    print("near-Earth example per mm", format(math.expm1(9.8e-3/299792458**2), ".8g"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    extra = parser.parse_args().mode == "reserve"
    shells(extra)
    transformations(extra)
    controls(extra)
