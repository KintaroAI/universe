"""Energy and inertia of a uniformly translated, initially static elastic shell."""

from functools import lru_cache
import sys

import mpmath as mp

from check_binding import energies, law, offset, relax


def factor(u, g):
    return mp.exp(2*(1+g)*u)


def profile(z, g):
    """U given W on the asymptotically flat branch."""
    a = mp.mpf(g-1)/2
    return mp.log1p(a*z)/a if g != 1 else z


def coefficients(x, u, g, k, mode):
    m, f = energies(x, u, g, k, mode)
    w = offset(u, g)
    trace = -mp.exp(-u)*mp.diff(lambda y: law(y, mode), x+g*u)
    # Integral of n² over W, uniformly weighted by static field energy.
    if g == -1:
        average = 1
    elif g == 1:
        average = mp.expm1(4*u)/(4*u)
    elif g == 0:
        average = 2*((1-w/2)**(-3)-1)/(3*w)
    else:
        raise ValueError(g)
    terms = factor(u, g)*m, factor(u, g)*trace/3, 2*f*average/3
    return m+f, f, terms


@lru_cache(maxsize=None)
def angles(dps):
    z, w = mp.gauss_quadrature(24, "legendre")
    return list(zip(z, w/2))


def action(x, u, g, k, mode, v, drift):
    """Evaluate lab Lagrangian before differentiating, c=1."""
    x += drift[0]*v*v
    u += drift[1]*v*v
    r = mp.exp(x)
    speed2 = factor(u, g)*v*v
    shell = 0
    for z, weight in angles(mp.mp.dps):
        # Material area via spatial projection in its local rest frame.
        area = mp.sqrt(1+(1-z*z)*speed2/(1-speed2))
        size = x+g*u+mp.log(area)/2
        shell -= weight*mp.exp(-u)*mp.sqrt(1-speed2)*law(size, mode)
    w = offset(u, g)
    # s is r' / R along an exterior ray. Use W as the canonical field.
    def energy(s):
        n2 = factor(profile(w/s, g), g)
        return (w/s)**2*mp.fsum(
            weight*(n2*v*v*z*z-1) for z, weight in angles(mp.mp.dps))
    return shell+r*mp.quad(energy, [1, mp.inf])/(2*k)


def experiment(g, k, mode, drift):
    x, u = relax(g, k, mode)
    rest, f, terms = coefficients(x, u, g, k, mode)
    kinetic = sum(terms)
    assert min(terms) > 0
    if g == -1:
        assert abs(kinetic-rest) < 1e-28
    else:
        assert kinetic > rest
    out = []
    for v in (mp.mpf(".0002"), mp.mpf(".0001")):
        out.append(2*(action(x, u, g, k, mode, v, drift)+rest)/(v*v))
    extrap = (4*out[1]-out[0])/3
    error = abs(extrap/kinetic-1)
    assert error < 1e-10
    print(mode, g, float(k), "grav/inert %.10f excess/f %.9f drop P %.6g drop field %.6g" %
          (rest/kinetic, (kinetic-rest)/f, terms[1]/kinetic, terms[2]/kinetic),
          "raw %.4g %.4g final %.4g" % (out[0]/kinetic-1, out[1]/kinetic-1, error))
    return error


def weak(g, k, mode):
    x, u = relax(g, k, mode)
    rest, f, terms = coefficients(x, u, g, k, mode)
    eta = (1-rest/sum(terms))*rest/f
    assert abs(eta-4*(g+1)) < k*40
    return float(eta)


if __name__ == "__main__":
    mp.mp.dps = 48
    if sys.argv[1:] == ["primary"]:
        cases = [("log", 1, k, (0, 0)) for k in [".001", ".04", ".12"]]
    elif sys.argv[1:] == ["reserve"]:
        cases = [(m, g, k, d) for m in ["log", "area"] for g in [-1, 0, 1]
                 for k in [".001", ".04", ".12"] for d in [(0, 0), (1, -1)]]
        for m in ["log", "area"]:
            for g in [-1, 0, 1]:
                print("weak", m, g, [weak(g, mp.mpf(k), m) for k in ["1e-4", "1e-6", "1e-8"]])
    else:
        raise SystemExit("choose primary or reserve")
    errors = [experiment(g, mp.mpf(k), mode, d) for mode, g, k, d in cases]
    print("translational tests", len(errors), "max error %.4g" % max(errors))
