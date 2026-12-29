"""Static scalar binding with supplied shell elasticity. No physical constants."""

import sys

import mpmath as mp
import sympy as sp


def exact():
    # At fixed log coordinate radius x and shell value u.
    x, u, g, k = sp.symbols("x u g k", real=True)
    w = sp.Function("W")(u)
    h = sp.Function("h")
    material = sp.exp(-u)*h(x+g*u)
    field = sp.exp(x)*w*w/(2*k)
    trace = -sp.diff(material, x)
    derivative = {sp.diff(w, u): 1+(g-1)*w/2}
    check = sp.diff(material+field, u).subs(derivative)
    assert sp.simplify(check+material+g*trace-(g-1)*field-sp.exp(x)*w/k) == 0
    assert sp.simplify(sp.diff(material+field, x)+trace-field) == 0
    # Leading relaxed energy. A first-order stretch has no linear bare cost.
    b, ell = sp.symbols("b ell")
    e2 = (1-k)*(1+b*k*k) + (1+ell*k)*k/2
    assert sp.series(e2, k, 0, 2).removeO().expand() == 1-k/2
    print("symbolic shell variations and leading energy OK")


def offset(u, g):
    a = mp.mpf(g-1)/2
    return mp.expm1(a*u)/a if g != 1 else u


def law(y, mode):
    # y = log of ratio of proper radius to natural radius.
    if mode == "log":
        return 1+y*y
    if mode == "area":
        return 1+mp.mpf(".375")*(mp.cosh(2*y)-1)
    raise ValueError(mode)


def energies(x, u, g, k, mode):
    energy = mp.exp(-u)*law(x+g*u, mode)
    field = mp.exp(x)*offset(u, g)**2/(2*k)
    return energy, field


def relax(g, k, mode):
    def cost(x, u):
        return sum(energies(x, u, g, k, mode))

    def gradients(x, u):
        return mp.diff(cost, (x, u), (1, 0)), mp.diff(cost, (x, u), (0, 1))

    x, u = mp.findroot(gradients, (-g*k-k/4, k), tol=mp.mpf("1e-45"))
    xx, xu, uu = [mp.diff(cost, (x, u), orders) for orders in [(2, 0), (1, 1), (0, 2)]]
    assert xx > 0 and xx*uu > xu*xu
    return x, u


def check(g, k, mode):
    x, u = relax(g, k, mode)
    m, f = energies(x, u, g, k, mode)
    p = -mp.exp(-u)*mp.diff(lambda y: law(y, mode), x+g*u)
    w = offset(u, g)
    r = mp.exp(x)
    y = r*w/k
    errors = [y/(m+f)-1, p/f-1, (m+g*p)/(y+(g-1)*f)-1,
              (2-w)*p/(w*m)-1]
    # In W the gradient part of the field energy is canonical.
    gradient = mp.quad(lambda s: (r*w/s)**2, [r, mp.inf])/(2*k)
    errors.append(gradient/f-1)
    # Without the matter pressure term, the inferred mass changes.
    assert abs((m-(g-1)*f-y)/f+g) < 1e-30
    assert f > 0 and max(map(abs, errors)) < 1e-30
    if k < 1e-6:
        assert abs((m+f-1)/k+mp.mpf(".5")) < 2*k
    # Force an unstretched coordinate shell. Solve only for the field.
    def cost(t):
        return sum(energies(0, t, g, k, mode))

    held = mp.findroot(lambda t: mp.diff(cost, t), k)
    m0, f0 = energies(0, held, g, k, mode)
    p0 = -mp.exp(-held)*mp.diff(lambda z: law(z, mode), g*held)
    gap = offset(held, g)/k-(m0+f0)
    assert abs(gap-g*(p0-f0)) < 1e-30
    if g:
        assert abs(gap) > k/20
    print(mode, g, float(k), "radius %.10f u %.10f mass %.12f f %.10f held %.6g" %
          (r, u, y, f, gap))


if __name__ == "__main__":
    mp.mp.dps = 60
    if sys.argv[1:] == ["simple"]:
        exact()
        cases = [("log", 1, k) for k in ["1e-8", ".02", ".1"]]
    elif sys.argv[1:] == ["reserve"]:
        cases = [(mode, g, k) for mode in ["log", "area"]
                 for g in [-1, 0, 1] for k in ["1e-9", ".001", ".04", ".12"]]
    else:
        raise SystemExit("choose simple or reserve")
    for mode, g, k in cases:
        check(g, mp.mpf(k), mode)
    print("stationary binding checks", len(cases))
