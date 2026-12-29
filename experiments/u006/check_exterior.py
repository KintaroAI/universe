"""U-006a.02. Static metric coefficients, circular motion and bending."""

import sympy as sp

w, x, g = sp.symbols("w x g", real=True)


def check(expr, name):
    diff = sp.factor(sp.simplify(expr))
    if diff != 0:
        raise AssertionError((name, diff))


def series(f, z, order=4):
    return sp.series(f, z, 0, order).removeO().expand()


def common():
    lam = (g-1)/2
    U = sp.log(1+lam*w)/lam
    check(sp.diff(U, w, 2)+lam*sp.diff(U, w)**2, "exterior")
    u = series(U, w)
    check(u-w+lam*w*w/2-lam*lam*w**3/3, "potential")
    a2, b2, n2 = (series(sp.exp(j*u), w, 3) for j in (-2, 2*g, 2*g+2))
    beta = sp.cancel(a2.coeff(w, 2)/2)
    gamma = sp.cancel(b2.coeff(w, 1)/2)
    check(beta-(g+3)/4, "beta")
    check(gamma-g, "gamma")
    check((n2-b2).coeff(w, 2)-2*(2+2*gamma-beta), "advance")
    for slope, light, precession in [(-1, 0, -sp.Rational(1, 6)),
                                     (0, sp.Rational(1, 2), sp.Rational(5, 12)),
                                     (1, 1, 1)]:
        check((1+gamma.subs(g, slope))/2-light, "signal ratio")
        check(((2+2*gamma-beta)/3).subs(g, slope)-precession, "orbit ratio")
    print("potential, static coefficients and three slope controls")


def bending(index, target):
    # Solve y = x*n(y) recursively. Expand the transformed integrand
    # using the derivative of this solution in x.
    y = x
    for _ in range(3):
        y = x*series(index.subs(w, y), x, 4)
    angle = series(sp.diff(y, x)/(y/x)-1, x, 4)
    trig = (0, 1, sp.pi/4, sp.Rational(2, 3))
    coeffs = [2*trig[j]*angle.coeff(x, j) for j in (1, 2, 3)]
    for n, value in enumerate(coeffs):
        check(value-target[n], "bending")
    print("light angle", coeffs)


def circular(A, B, inv_radius, frequency, advance):
    # In units r_g = m = c = 1. Use H squared for radial curvature.
    j, p = sp.symbols("j p", real=True)
    H2 = A**2*(1+(p**2+j*w**2)/B**2)
    atrest = H2.subs(p, 0)
    j2, = sp.solve(sp.diff(atrest, w), j)
    azimuthal2 = (sp.diff(atrest, j)**2*j/atrest).subs(j, j2)
    radial2 = (w**4*sp.diff(H2, w, 2)*sp.diff(H2, p, 2) /
               (4*H2)).subs({p: 0, j: j2})
    check(azimuthal2-frequency**3, "time frequency")
    check(radial2/azimuthal2-advance, "radial over azimuthal")
    check(series(frequency.subs(w, inv_radius), x)-x, "frequency inversion")
    return series(advance.subs(w, inv_radius)**(-sp.Rational(1, 2)), x)


def main():
    common()
    A, B = sp.exp(-w), sp.exp(w)
    sA, sB = (1-w/2)/(1+w/2), (1+w/2)**2
    bending(B/A, [4, 4*sp.pi, 48])
    bending(sB/sA, [4, 15*sp.pi/4, sp.Rational(128, 3)])
    for index, where, critical in ((B/A, sp.Rational(1, 2), 2*sp.E),
                                    (sB/sA, 4-2*sp.sqrt(3), 3*sp.sqrt(3))):
        check(sp.diff(index/w, w).subs(w, where), "light sphere")
        check((index/w).subs(w, where)-critical, "critical impact")
    reciprocal = circular(A, B, x+x*x+4*x**3/3,
                          w*sp.exp(-4*w/3)/(1-w)**sp.Rational(1, 3), 1-6*w+4*w**2)
    schwarzschild = circular(sA, sB, x+x*x+5*x**3/4, w/sB, 1-6*w/sB)
    check(reciprocal-schwarzschild-x*x-9*x**3, "precession difference")
    print("circular rotations", reciprocal, schwarzschild)


if __name__ == "__main__":
    main()
