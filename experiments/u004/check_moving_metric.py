"""First post-Newtonian matching. Preferred coordinates before and after a boost."""

from itertools import product
import sys

import sympy as sp


g, s, h = sp.symbols("g s h", real=True)  # ruler, c²/c_s², bookkeeping
gamma, beta, xi, a1, a2, a3, z1, z2, z3, z4 = sp.symbols(
    "gamma beta xi alpha1 alpha2 alpha3 zeta1 zeta2 zeta3 zeta4")
params = (gamma, beta, xi, a1, a2, a3, z1, z2, z3, z4)
U, v2, Pi, p = sp.symbols("U v2 Pi p")  # p = pressure / rho


def order(expr, n):
    return sp.series(expr, h, 0, n+1).removeO().expand()


def derived():
    # Use rho as proper mass density. Check Lorentz transformation of fluid stress.
    time = sp.exp(-h*U)
    space = sp.exp(h*g*U)
    speed2 = h*v2*(space/time)**2
    lab = (1+h*Pi+h*p)/(1-speed2)
    energy = lab-h*p
    trace = lab*speed2+3*h*p
    source = time*space**3*(energy+g*trace)/sp.sqrt(time*space)
    first = order(source, 1).coeff(h)
    assert sp.expand(first-((1+g)*v2+Pi+3*g*p+(5*g-1)*U/2)) == 0
    # Invert W(U_scalar) before evaluating the metric.
    lam = (g-1)/2
    field = sp.log(1+lam*h*U)/lam
    lapse = order(-sp.exp(-2*field), 2)
    ruler = order(sp.exp(2*g*field), 1)
    ray = sp.cancel(ruler.coeff(h*U)/2)
    orbit = sp.cancel(lapse.coeff(h**2*U**2))
    assert ray.subs(g, 1) == 1 and orbit.subs(g, 1) == -2
    return [ray, orbit, 0,
            *[2*first.coeff(var) for var in [v2, U, Pi, p]],
            0, s/2, -s/2]


def match():
    ppn = [gamma, -2*beta, -2*xi, 2*gamma+2+a3+z1-2*xi,
           2*(3*gamma-2*beta+1+z2+xi), 2*(1+z3), 2*(3*gamma+3*z4-2*xi),
           -z1+2*xi, -(4*gamma+3+a1-a2+z1-2*xi)/2, -(1+a2-z1+2*xi)/2]
    matrix = sp.Matrix(ppn)-sp.Matrix(derived())
    solutions = sp.solve(list(matrix), params, dict=True)
    assert len(solutions) == 1 and len(solutions[0]) == len(params)
    sol = solutions[0]
    assert all(term.subs(sol).expand() == 0 for term in matrix)
    print("unique preferred-frame solution", sol)
    eta = 4*beta-gamma-3-10*xi/3-a1+2*a2/3-2*z1/3-z2/3
    assert sp.simplify(eta.subs(sol)-4*(1+g)-2*(s-1)/3) == 0
    assert sp.simplify((1+gamma+a1/4).subs(sol)) == 0
    return sol


def boost(sol):
    # Form coefficients before and after the final PPN gauge transformation.
    w2, ww, wv, wr = sp.symbols("w2U wwUij wV wW")
    wi, wj = sp.symbols("wiU wjUij")
    change_u = -w2/2+ww/2-wv+wr
    change_phi1 = 2*wv+w2
    change_t = 2*change_u+2*(g+1)*change_phi1+2*(g+1)*w2+s*(wv-wr+w2-ww)
    change_i = 2*(g+1)*wi+s*(wi-wj)/2
    target_t = (-(a1-a2-a3)*w2-a2*ww+(2*a3-a1)*wv).subs(sol)
    target_i = (-(a1-2*a2)*wi/2-a2*wj).subs(sol)
    q = sp.symbols("q")
    equations = [change_t-2*q*(wv-wr)-target_t, change_i+q*(wi-wj)-target_i]
    shift = sp.solve(sp.expand(equations[0]).coeff(wr), q)
    assert shift == [(s-2)/2]
    assert all(sp.expand(eq.subs(q, shift[0])) == 0 for eq in equations)
    print("boost time-gauge coefficient", shift[0])


def point():
    # Retarded Green function at uniform velocity vs the near-zone series.
    nv2 = sp.symbols("nv2")
    strength = (1+g*h*v2)/sp.sqrt(1-h*v2)
    exact = strength/sp.sqrt(1-s*h*(v2-nv2))
    # proper density of a single reference mass contributes 1 / Gamma.
    near = sp.sqrt(1-h*v2)*(1+h*(1+g)*v2)+s*h*(v2-nv2)/2
    assert order(exact-near, 1) == 0
    assert order(exact-near, 2) != 0
    print("point and tilt checks passed")


def reserve(sol):
    tests = 0
    for slope, scale in product([-1, -sp.Rational(1, 4), 0, 1, sp.Rational(9, 4)],
                                [sp.Rational(1, 9), 1, sp.Rational(49, 25)]):
        sub = {g: slope, s: scale}
        v = {name: val.subs(sub) for name, val in sol.items()}
        # Do not use just the two static parameters.
        eta = 4*v[beta]-v[gamma]-3-v[a1]+2*v[a2]/3
        excess = 4*(1+slope)+2*(scale-1)/3
        assert sp.simplify(eta-excess) == 0
        if slope == 1:
            assert eta > 7
        assert v[a2]+1 == scale
        tests += 1
    assert sp.solve(4*(1+g)+2*(s-1)/3, s) == [-6*g-5]
    print("independent slope and speed checks", tests)


if __name__ == "__main__":
    result = match()
    if sys.argv[1:] == ["reserve"]:
        boost(result)
        point()
        reserve(result)
    elif sys.argv[1:] != ["primary"]:
        raise SystemExit("choose primary or reserve")
