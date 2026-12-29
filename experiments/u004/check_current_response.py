"""Boost, stress, near-zone sign and instantaneous tide tests."""

import sys

import mpmath as mp
import sympy as sp


def coefficients():
    a, b, s, p, q = sp.symbols("a b s p q", real=True)
    sol = sp.solve([s-a-b+7+p-q, 1+q-(s+a-b)], (p, q), dict=True)[0]
    assert sol == {p: 2*a-8, q: s+a-b-1}
    # Time shift from the scalar calculation now uses t instead of s.
    t = s+a-b
    w2, ww, wv, wr, wi, wj = sp.symbols("w2U wwUij wV wW wiU wjUij")
    tilt = -w2/2+ww/2-wv+wr
    dv = 2*wv+w2
    raw = 2*tilt+4*dv+4*w2+t*(wv-wr+w2-ww)-2*a*(wv+w2)
    shift = (t-2)/2
    boosted = raw-2*shift*(wv-wr)
    cross = (4-a)*wi+t*(wi-wj)/2+shift*(wi-wj)
    assert (boosted-(-(p-q)*w2-q*ww-p*wv).subs(sol)).expand() == 0
    assert (cross-(-(p-2*q)*wi/2-q*wj).subs(sol)).expand() == 0
    eta = 8+2*(s-1)/3-2*(2*a+b)/3
    assert sp.expand(eta-(-p+2*q/3).subs(sol)) == 0
    assert sp.solve([sol[p], sol[q]], (a, b)) == {a: 4, b: s+3}
    f, proj = sp.symbols("f proj")
    general = (8-2*a)*f+2*(s-1+a-b)*proj
    assert general.subs({a: 4, b: s+3}).expand() == 0
    print("boost and inertia", sol)


def action():
    j, k, x, c = sp.symbols("j k x c", positive=True)
    lag = k**2*x**2/(8*sp.pi*c)-j*x
    root = sp.solve(sp.diff(lag, x), x)[0]
    assert root == 4*sp.pi*c*j/k**2
    assert sp.simplify(lag.subs(x, root)+j*root/2) == 0
    # Pure longitudinal and transverse separated modes.
    v = sp.Matrix([1, 2, -2])
    pl = v*v.T/(v.dot(v))
    pt = sp.eye(3)-pl
    w = sp.Matrix([2, -1, 0])
    a, b = sp.symbols("a b", nonzero=True)
    propagator = a*pt+b*pl
    assert propagator*v == b*v and propagator*w == a*w
    assert sp.simplify(propagator*(pt/a+pl/b)) == sp.eye(3)
    print("action, circulation and compression OK")


def tide():
    x, y, z, t = sp.symbols("x y z t", real=True)
    q = [x, y, z]
    profile = sp.Function("p")(x, y, z)
    strength = sp.Function("b")(t)

    def curl(f):
        return sp.Matrix([sp.diff(f, y), -sp.diff(f, x), 0])

    k = curl(profile)
    ez = sp.Matrix([0, 0, 1])
    j = k.diff(z)*sp.diff(strength, t)
    stress = -(ez*k.T+k*ez.T)*sp.diff(strength, t, 2)
    assert sum(sp.diff(j[i], q[i]) for i in range(3)) == 0
    assert stress.trace() == 0 and stress.T == stress
    for i in range(3):
        assert j[i].diff(t)+sum(stress[i, d].diff(q[d]) for d in range(3)) == 0
    potential = curl(1/sp.sqrt(x*x+y*y+z*z)).diff(z)
    signal = -(potential[1].diff(z)+potential[2].diff(y))/2
    assert sp.simplify(signal.subs({y: 0, z: 0})-3*x/(2*abs(x)**5)) == 0
    print("conserved compact perturbation has instantaneous tide")


def spatial(ratio):
    # Gaussian with standard deviations (1,1,ratio) at two independent sites.
    # Direct pair energy integral E[1/r] with their difference distributed
    # as sqrt(2)*diag(1,1,ratio) times a standard normal vector.
    def distance(z):
        return mp.sqrt(1+(ratio*ratio-1)*z*z)

    pair = mp.quad(lambda z: 1/distance(z), [0, 1])/mp.sqrt(mp.pi)
    along = mp.quad(lambda z: (1-(ratio*z/distance(z))**2)/(2*distance(z)),
                    [0, 1])/mp.sqrt(mp.pi)
    # Independent gradient calculation in Fourier coordinates. Integrate
    # the squared Gaussian transform with 1/k² = integral exp(-t k²) dt. For
    # weight k_z²/k⁴, use t*k_z² exp(-t k²).
    a = mp.mpf(ratio)**2
    def weight(t):
        return 1/(2*mp.sqrt(mp.pi)*(1+t)*mp.sqrt(a+t))
    energy = mp.quad(weight, [0, 1, mp.inf])
    proj = mp.quad(lambda t: t*weight(t)/(2*(a+t)), [0, 1, mp.inf])
    assert abs(energy-pair) < 1e-18 and abs(proj-along) < 1e-18
    if ratio == 1:
        assert abs(proj/energy-mp.mpf(1)/3) < 1e-18
    for s in [mp.mpf(".5"), 1, 3]:
        old = 4*energy+(s-1)*proj
        change = -4*pair-(s-1)*along
        assert abs(old+change) < 1e-17
    print("shape %.4g longitudinal %.9g" % (ratio, proj/energy))


if __name__ == "__main__":
    mp.mp.dps = 44
    coefficients()
    action()
    if sys.argv[1:] == ["primary"]:
        spatial(1)
    elif sys.argv[1:] == ["reserve"]:
        tide()
        for r in [mp.mpf(".25"), 1, 2, 5]:
            spatial(r)
    else:
        raise SystemExit("choose primary or reserve")
