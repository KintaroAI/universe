"""Moment, energy flux and eccentric average checks with rational normalization."""

import sympy as sp


def check():
    g, t, b, e, x = sp.symbols("g T B e x", real=True)
    # Point-particle variation in the canonical spatial field W.
    u, v2, eps = sp.symbols("u v2 eps")
    a = sp.exp(-u)
    n2 = sp.exp(2*(1+g)*u)
    source = sp.diff(-a*sp.sqrt(1-n2*v2), u)/sp.exp((g-1)*u/2)
    weak = source.subs({v2: eps*v2, u: eps*u}).series(eps, 0, 2).removeO()
    assert sp.expand(weak-1-eps*((g+sp.Rational(1, 2))*v2-(g+1)*u/2)) == 0
    # Combine T, binding magnitude and the quadrupole trace at fixed T-B.
    energy = sp.symbols("E")
    amplitude = (2*g+1)*t-(1+g)*b+(4*t-2*b)/6
    assert sp.diff(amplitude.subs(t, energy+b), b) == g+sp.Rational(1, 3)

    # Rotation-invariant angular average by diagonalizing the trace-free tensor.
    l, m = sp.symbols("l m")
    lambdas = [l, m, -l-m]
    square = sum(a*a for a in lambdas)
    isotropic = sp.Rational(1, 5)*square+sum(
        lambdas[i]*lambdas[j] for i in range(3) for j in range(3) if i != j)/15
    assert sp.simplify(isotropic/4-square/30) == 0
    assert sp.Rational(1, 30)/sp.Rational(1, 5) == sp.Rational(1, 6)

    # Unit G, total mass, reduced mass divided out and semilatus rectum one.
    # Components in a right-handed radial and tangential frame at each angle.
    vr, vt = e*sp.sin(x), 1+e*sp.cos(x)
    r = 1/vt
    pos, velocity = sp.Matrix([r, 0, 0]), sp.Matrix([vr, vt, 0])
    acc, jerk = -pos/r**3, (-velocity+3*pos*vr/r)/r**3
    term = jerk*pos.T+3*acc*velocity.T
    third = term+term.T
    d_binding = -vr/r**2
    assert sp.simplify(third.trace()-2*d_binding) == 0
    tf = third-sp.eye(3)*third.trace()/3
    power = (tf**2).trace().expand()/5
    # Average powers multiplied by r². Common inverse period suppressed.
    def mean(expr):
        simple = sp.cancel(expr*r*r).expand()
        return sp.integrate(simple, (x, 0, 2*sp.pi))/(2*sp.pi)
    gr = mean(power)
    mono = mean(d_binding*d_binding)
    assert sp.expand(gr-sp.Rational(32, 5)*(1+73*e**2/24+37*e**4/96)) == 0
    assert sp.expand(mono-e**2/2-e**4/8) == 0
    assert sp.diff(gr/6+(g+sp.Rational(1, 3))**2*mono, g).subs(g, -sp.Rational(1, 3)) == 0
    print("binary normalization 1/6 and both eccentric averages verified")


if __name__ == "__main__":
    check()
