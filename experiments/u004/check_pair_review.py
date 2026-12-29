"""U-004a.02. Exact algebra for the two-source test. No trajectory fitting."""

import argparse

import sympy as sp
import z3


def require(condition, name):
    if not condition:
        raise ValueError(name)


def newton_tide(centers):
    """Directly differentiate a sum of accelerations, then evaluate at the origin."""
    r = sp.Matrix(sp.symbols("x y z", real=True))
    g = sp.zeros(3, 1)
    for strength, position in centers:
        offset = sp.Matrix(position) - r
        g += strength * offset / (offset.dot(offset))**sp.Rational(3, 2)
    origin = dict.fromkeys(r, 0)
    require(g.subs(origin) == sp.zeros(3, 1), "balance")
    return g.jacobian(r).subs(origin)


def query(name, hypotheses, extra, expected=z3.unsat):
    """Require a model for the hypotheses before testing the extra constraints."""
    solver = z3.SolverFor("QF_NRA")
    solver.set(timeout=10000)
    solver.add(*hypotheses)
    require(solver.check() == z3.sat, f"{name}: premise check failed")
    solver.add(*extra)
    result = solver.check()
    require(result == expected, f"{name}: {result} instead of {expected}")
    print(name, result)


def squares(A, tide):
    """Redundant commutation follows from A(A²-T) - (A²-T)A = TA - AT."""
    T = list(tide.diagonal())
    require(tide == sp.diag(*T), "expected a diagonal target")
    commutes = [A[i, j] == 0 for i in range(3) for j in range(3) if T[i] != T[j]]
    equations = [
        sum(A[i, k] * A[k, j] for k in range(3)) == z3.RealVal(str(tide[i, j]))
        for i in range(3) for j in range(3)
    ]
    return commutes + equations


PAIR = [(sp.Rational(1, 2), (x, 0, 0)) for x in (-1, 1)]
TARGET = sp.diag(2, -1, -1)


def local():
    tide = newton_tide(PAIR)
    require(tide == TARGET, "midpoint Jacobian")
    print("normalized tide", tuple(tide.diagonal()))
    # General real matrix, no symmetry assumed.
    A = sp.Matrix(3, 3, sp.symbols("a:9"))
    residual = A**2 - tide
    require((A * residual - residual * A - tide * A + A * tide).expand() == sp.zeros(3),
            "redundant constraints")
    a = {(i, j): z3.Real(f"A{i}{j}") for i in range(3) for j in range(3)}
    eq = squares(a, tide)
    trace = sum(a[i, i] for i in range(3))
    det = sum(a[0, i] * (a[1, (i+1) % 3] * a[2, (i+2) % 3]
                         - a[1, (i+2) % 3] * a[2, (i+1) % 3]) for i in range(3))
    query("symmetric", eq, [a[i, j] == a[j, i] for i in range(3) for j in range(i)])
    query("one mirror", eq, [a[2, j] == 0 for j in range(2)]
          + [a[j, 2] == 0 for j in range(2)])
    query("insufficient axial curl", eq, [(a[2, 1] - a[1, 2])**2 < 4])
    query("positive axial derivative with a sink", eq + [a[0, 0] > 0], [trace <= 0])
    query("nonnegative determinant with a sink", eq + [det >= 0], [trace <= 0])
    query("negative determinant with a sink", eq + [det < 0], [trace < 0], z3.sat)
    query("neither production nor loss", eq, [trace == 0])
    for sign in (-1, 1):
        root = sp.diag(sign * sp.sqrt(2), sp.Matrix([[0, -1], [1, 0]]))
        require(root**2 == tide and root.trace() == root.det() == sign * sp.sqrt(2),
                "spinning root")
    print("both signs of the axial gradient checked")


def reserve():
    # Add two equal radial currents, each with unitless strength 1/2.
    # At radius 1/2 about either center its own radial component dominates
    # the other current, which travels a distance of at least 3/2.
    D = newton_tide(PAIR)
    require(1 / sp.Rational(1, 2)**2 > 1 / sp.Rational(3, 2)**2
            and D.trace() == 0 and D.det() > 0
            and D**2 == sp.diag(4, 1, 1), "two ordinary sinks")
    pair = [(1, (-1, 0, 0)), (9, (3, 0, 0))]
    require(newton_tide(pair) == TARGET * sp.Rational(4, 3), "unequal pair")
    split = newton_tide(PAIR + [(sp.Rational(1, 128), (0, y, 0)) for y in (-1, 1)])
    require(split == TARGET + sp.diag(-1, 2, -1) / 64, "transverse splitting")
    a = {(i, j): z3.Real(f"B{i}{j}") for i in range(3) for j in range(3)}
    query("split transverse tide", [], squares(a, split))

    # A time-dependent compression reproducing the linear tide before a caustic.
    t = sp.Symbol("t", real=True)
    h = sp.sqrt(2)
    axial = sp.cosh(h*t) + sp.sinh(h*t)/h
    side = sp.cos(t) - sp.sin(t)
    f = sp.diag(axial, side, side)
    require(f.subs(t, 0) == sp.eye(3) and f.diff(t).subs(t, 0) == sp.diag(1, -1, -1),
            "initial data")
    require((f.diff(t, 2) - TARGET * f).expand() == sp.zeros(3), "varying velocity")
    require(side.subs(t, sp.pi/4) == 0, "singular time")
    # General initial gradient. Its sign and spin are unrestricted.
    A = sp.Matrix(3, 3, sp.symbols("b:9"))
    Y = (sp.diag(sp.cosh(h*t), sp.cos(t), sp.cos(t))
         + sp.diag(sp.sinh(h*t)/h, sp.sin(t), sp.sin(t)) * A)
    require(Y.subs(t, 0) == sp.eye(3) and Y.diff(t).subs(t, 0) == A,
            "variation initial data")
    require((Y.diff(t, 2) - TARGET * Y).expand() == sp.zeros(3), "variation equation")
    require(Y.subs(t, sp.pi).det() == sp.cosh(h*sp.pi) + A[0, 0]*sp.sinh(h*sp.pi)/h,
            "volume factor")
    print("ordinary sinks, unequal pair and temporal controls checked")

    # Earlier scalar checks alone miss a possible negative axial root.
    s, u, d = sp.symbols("s u d", real=True)
    require(sp.expand((s**2-u**2+d)**2 + 4*s**2*u**2
                      - (s**2+u**2-d)**2 - 4*d*s**2) == 0, "complex bound")
    e, c = z3.Reals("epsilon c")
    query("balanced sign bound", [e >= 0, 2*e < 1, 2*c == 1], [(1-e)*c <= e*e])
    query("general sign bound", [e >= 0, 3*e < 1, 2*c >= 1-2*e], [(1-e)*c <= e*e])
    query("general bound scalar endpoint", [3*e == 1, 2*c == 1-2*e],
          [(1-e)*c == e*e], z3.sat)
    spin = sp.Matrix([[-1, -sp.sqrt(3)], [sp.sqrt(3), -1]]) / 2
    edge = sp.diag(1, spin)
    error = edge**2 - TARGET
    require(edge.trace() == 0 and edge.det() == 1 and error.T * error == sp.eye(3),
            "midpoint threshold")
    print("balanced sharpness checked at 1/2 of maximum tide")


def robust():
    """Check the algebra after isolating the one-dimensional eigenspace."""
    q, x, r2, s, t, b = z3.Reals("q x r2 s t b")
    half = z3.RealVal("1/2")
    angle = [x > half, q <= 1, r2 >= q*(1-q)]
    query("axis overlap", angle + [(x-q)**2 + r2 < half**2], [q <= half])
    query("positive axial root", angle + [q > half], [r2 + q*x < half])
    transverse = [q > half, q <= 1, s+t == -q, s > -half, t > -half]
    query("transverse diagonal signs", transverse, [z3.Or(s >= 0, t >= 0)])
    spectrum = [r2 >= 0, q*q + 2*r2 + s*s + t*t + 2*b*b >= 3*half]
    query("negative axial root", transverse + spectrum, [r2 + s*s + t*t + b*b < half])

    # A general real block D, including defective or singular entries.
    d, p, h, w, q, s, b = sp.symbols("d p h w q s b", real=True)
    D = sp.Matrix([[d+p, h-w], [h+w, d-p]])
    S = sp.Matrix([[s, b], [b, -q-s]])
    m = p*p + h*h
    residual = (2*(d*d-m+w*w-q/2)**2 + 8*d*d*m
                + 2*(2*d*p-s-q/2)**2 + 2*(2*d*h-b)**2)
    require(sp.expand(sum(entry**2 for entry in D**2-S) - 4*q*d*d - residual) == 0,
            "transverse block squares")
    # This A is singular with a nonnormal lower block. Its square is a
    # nonzero projector, and the trace-free bound is sharp at the midpoint.
    A = sp.Matrix([[-1, 0, 0], [0, 0, 1], [0, 0, 0]])
    require(A.trace() < 0 and A.det() == 0 and A.T*A != A*A.T
            and A**2 == sp.diag(1, 0, 0), "traceful control")
    error = A**2 - TARGET
    require(error.T*error == sp.eye(3), "negative axial root threshold")
    print("general transverse block and traceful exception checked")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("local", "reserve", "all"))
    stage = parser.parse_args().stage
    local()
    if stage != "local":
        reserve()
    if stage == "all":
        robust()
