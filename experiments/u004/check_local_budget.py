"""U-004b.03. Compare the scalar action, energy and local inventories."""

import argparse

import sympy as sp


def check(expr, name):
    residue = sp.simplify(sp.expand(expr))
    if residue != 0:
        raise AssertionError((name, residue))


def particle():
    u, g = sp.symbols("u g", real=True)
    k, m, c = sp.symbols("k m c", positive=True)
    a, b = sp.exp(-u), sp.exp(g*u)
    h = a*sp.sqrt(m*m*c**4+(c*k/b)**2)
    v = sp.diff(h, k)
    w2 = (b*v/(a*c))**2
    j = -sp.diff(h, u)
    check(j-h*(1+g*w2), "matter source")
    check(h*h*(1-w2)-a*a*m*m*c**4, "rest")
    check(j-h*(1-w2)-(g+1)*h*w2, "counts per proper time")
    check(j.subs(m, 0)-(g+1)*a*c*k/b, "light")
    vel = sp.symbols("vel")
    z = (b*vel/(a*c))**2
    lag = -a*m*c*c*sp.sqrt(1-z)
    check(sp.diff(lag, u)*sp.sqrt(1-z)-a*m*c*c*(1+g*z),
          "independent fixed-velocity derivative")
    print("checked matter Hamiltonian, Lagrangian and massless limit")


def field(extra):
    # U, time derivative, two independent gradient components
    u, p, x, y = sp.symbols("u p x y", real=True)
    tt, tx, ty, xx, xy, yy = sp.symbols("tt tx ty xx xy yy")
    g, b, j = sp.symbols("g b j")
    t, s = sp.exp((3*g+1)*u), sp.exp((g-1)*u)
    w = x*x+y*y

    def derivative(column):
        return lambda expr: sum(sp.diff(expr, v)*h
                                for v, h in zip((u, p, x, y), column))

    dt = derivative((p, tt, tx, ty))
    dx = derivative((x, tx, xx, xy))
    dy = derivative((y, ty, xy, yy))

    lag = (t*p*p-s*w)/2
    eq = (dt(sp.diff(lag, p))+dx(sp.diff(lag, x))
          +dy(sp.diff(lag, y))-sp.diff(lag, u))
    check(eq-t*tt+s*(xx+yy)-sp.diff(lag, u), "Euler equation")
    energy = sp.diff(lag, p)*p-lag
    check(dt(energy)-dx(s*p*x)-dy(s*p*y)-p*eq, "energy")
    # First-order candidate. Compute using spacetime derivatives, then
    # compare to the expression using the field equation.
    multiplier = sp.exp(b*u)
    count = dt(multiplier*t*p)-dx(multiplier*s*x)-dy(multiplier*s*y)
    bulk = ((3*g+1)/2+b)*t*p*p-((g-1)/2+b)*s*w
    check(count-multiplier*(eq+bulk), "bulk balance")
    check((count-multiplier*eq).subs({b: 1, g: -1}), "conformal inventory")
    check((count-multiplier*eq).subs({b: 0, g: 1})-2*sp.exp(4*u)*p*p,
          "reciprocal bulk")
    # Test signs for independent instantaneous data, satisfying the PDE.
    trial = [(1, 1, 0)]  # t*p² = s*|gradient|² at U=0
    if extra:
        trial += [(1, 0, 0), (0, 3, 4), (5, -4, -3), (0, 0, 0)]
    checks = 0
    for z in [-3, -2, -1, sp.Rational(-3, 7), 0, 1]:
        results = []
        for a, h, k in trial:
            values = {g: 1, p: a, x: h, y: k, u: 0, b: z, j: 0,
                      xx: 3, yy: -5, tx: 7, ty: 6, xy: -2}
            values[tt], = sp.solve((eq-j).subs(values), tt)
            observed = count.subs(values)
            check(observed-(2+z)*a*a+z*(h*h+k*k), "test data")
            results.append(observed)
            checks += 1
        if extra and (min(results) >= 0) != (-2 <= z <= 0):
            raise AssertionError(("sign", z, results))
    print("energy and Euler residuals zero, bulk data", checks)


def classify(extra):
    # Search the space of all local polynomials with independent U-slopes
    # at zero. Keep the mixed derivative and trace-free Hessian separate.
    p, w, tr, along, mixed = sp.symbols("p w tr along mixed")
    terms = [p**i*w**j for i in range(5 if extra else 3)
             for j in range(3 if extra else 2)]

    def poly(tag):
        cs = sp.symbols(tag+"0:"+str(len(terms)))
        return sum(c*z for c, z in zip(cs, terms)), cs

    d, dc = poly("d")
    du, duc = poly("a")
    f, fc = poly("f")
    fu, fuc = poly("b")
    unknown = dc+duc+fc+fuc
    slopes = [-1, 1] if not extra else [-2, -1, -sp.Rational(1, 3), 0, 1, 2]
    for g in slopes:
        acc = tr+((g-1)*w-(3*g+1)*p*p)/2
        change = du*p+sp.diff(d, p)*acc+2*sp.diff(d, w)*mixed
        div = fu*w+sp.diff(f, p)*mixed+2*sp.diff(f, w)*along+f*tr
        conditions = sp.Poly(change-div, p, w, tr, along, mixed).coeffs()
        # The coefficient of the Laplacian must also match in a
        # neighborhood. Independent slopes at just one point can spoof
        # this identity with D_p = F but (D_p)' != (K_t F/K_s)'.
        shifted = (sp.diff(du, p)-fu-(2*g+2)*f)*tr
        shifted += (2*sp.diff(du, w)-sp.diff(fu, p))*mixed-2*sp.diff(fu, w)*along
        conditions += sp.Poly(shifted, p, w, tr, along, mixed).coeffs()
        result = sp.linsolve(conditions, unknown)
        sol, = result
        # At the evaluation point the density/current have only an
        # additive constant, the energy and (if possible) static flux.
        sub = dict(zip(unknown, sol))
        fs = sp.expand(f.subs(sub))
        ds = sp.expand(d.subs(sub))
        f0 = fs.subs({p: 0, w: 0})
        slope = sp.diff(fs, p).subs({p: 0, w: 0})
        if (f0 == 0) != (g != -1) or slope == 0:
            raise AssertionError((g, fs, ds))
        check(fs-f0-slope*p, "all current polynomials")
        check(ds-ds.subs({p: 0, w: 0})-f0*p-slope*(p*p+w)/2,
              "all inventory polynomials")
    print("local polynomial searches", len(slopes), "coefficients", len(unknown))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    extra = parser.parse_args().mode == "reserve"
    particle()
    field(extra)
    classify(extra)
