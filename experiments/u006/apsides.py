"""Massive geodesics at fixed weak strength or observed frequency."""

import argparse
from functools import lru_cache
import math

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp

from metrics import BRANCHES, LIGHT, SOLAR, factors, slopes


@lru_cache(maxsize=None)
def nodes(n, dps):
    z, w = mp.gauss_quadrature(n, "legendre")
    return [(mp.pi*(1+x)/2, mp.pi*y/2) for x, y in zip(z, w)]


def squares(branch, w):
    a, b = factors(branch, w)
    return a*a, (b/a)**2


def turning(branch, wa, wp):
    a, n = squares(branch, wa)
    b, m = squares(branch, wp)
    ll = (b-a)/(wa**2/n-wp**2/m)
    return ll, a+ll*wa**2/n


def periods(branch, wa, wp, ll, ee, order=64):
    center, half = (wp+wa)/2, (wp-wa)/2
    angle, duration = 0, 0
    for theta, weight in nodes(order, mp.mp.dps):
        w = center+half*mp.cos(theta)
        if branch == "newton":
            f = 2*(ee+w)-ll*w*w
            time = 1
        else:
            a, n = squares(branch, w)
            f = (ee-a)*n-ll*w*w
            time = mp.sqrt(ee)*n
        assert f > 0
        factor = weight*half*mp.sin(theta)/mp.sqrt(f)
        angle += factor*mp.sqrt(ll)
        duration += factor*time/(w*w)
    return angle/mp.pi, 2*duration


def weak(e):
    au = mp.mpf("149597870700")
    axis = mp.mpf("0.38709927")*au
    gm = mp.mpf(str(SOLAR))
    mean = gm/(axis*LIGHT**2)
    periods_per_century = 36525*86400*mp.sqrt(gm/axis**3)/(2*mp.pi)
    wa, wp = mean/(1+e), mean/(1-e)
    ll0 = (1-e*e)/mean
    r, t = periods("newton", wa, wp, ll0, -mean/2)
    assert abs(r-1) < 1e-42 and abs(t*mean**mp.mpf(1.5)/(2*mp.pi)-1) < 1e-42
    print("e", e, "periods/century", float(periods_per_century))
    for name, coefficient in zip(BRANCHES, [-.5, 1.25, 3, 3]):
        ll, ee = turning(name, wa, wp)
        r, t = periods(name, wa, wp, ll, ee)
        err = (r-1)*ll0/coefficient-1
        print(name, "arcsec/century %.10f rel %.4g" %
              ((r-1)*360*3600*periods_per_century, err))
        assert abs(err) < 5e-6


def circle(branch, x):
    if branch == "reciprocal":
        w = mp.findroot(lambda w: w**3*mp.exp(-4*w)/(1-w)-x**3, (x, x+2*x*x))
        return w, mp.exp(2*w)/(w*(1-2*w)), 1-6*w+4*w*w
    w = 2*x/(1-x+mp.sqrt(1-2*x))
    return w, 1/(x*(1-3*x)), 1-6*x


def perturb(branch, x, e):
    wc, ll, nu2 = circle(branch, x)
    wp = wc*(1+e)

    def potential(w):
        a, n = squares(branch, w)
        return a+ll*w*w/n

    ee = potential(wp)
    wa = mp.findroot(lambda y: potential(y)-ee, (wc*(1-e), wc*(1-2*e)))
    assert 0 < wa < wc < wp
    r, t = periods(branch, wa, wp, ll, ee)
    return r, t, wp, ll, 1/mp.sqrt(nu2)


def derivatives(branch, ll):
    def rhs(t, z):
        w, p, _ = z
        a, b = factors(branch, w, math)
        da, db = slopes(branch, w)
        nn = (b/a)**2
        f = (p*p+ll*w*w)/nn
        pref = w*w/math.sqrt(a*a+f)
        return [-pref*p/nn, pref*(a*a*da+(da-db)*f+ll*w/nn),
                pref*math.sqrt(ll)/nn]
    return rhs


def evolve(branch, x):
    # Use finite amplitude. Avoid subtracting almost identical radii in doubles.
    r, t, wp, ll, _ = perturb(branch, x, mp.mpf(".025"))
    rhs = derivatives(branch, float(ll))

    def crossing(t, z):
        return z[1]

    crossing.direction = 1
    for tol in [1e-9, 2e-12]:
        out = solve_ivp(rhs, (0., float(t)*1.25), [float(wp), 0., 0.],
                        events=crossing, method="DOP853", rtol=tol, atol=tol/10000)
        assert out.success and len(out.t_events[0]) == 2
        errs = [float(out.t_events[0][-1]/t-1),
                float(out.y_events[0][-1, 2]/(2*mp.pi*r)-1)]
        print(branch, float(x), tol, len(out.t), np.array(errs))
        assert max(map(abs, errs)) < 1e-7


def threshold(branch):
    if branch == "reciprocal":
        w0 = (3-mp.sqrt(5))/4
        x0 = w0*(mp.exp(-4*w0)/(1-w0))**(mp.mpf(1)/3)
    else:
        x0 = 1/mp.mpf(6)
    print("threshold", branch, float(x0))
    for side in [-1, 1]:
        x = x0*(1+side*mp.mpf("1e-4"))
        w, ll, nu2 = circle(branch, x)
        rhs = derivatives(branch, float(ll))
        kick = 1e-6
        out = solve_ivp(rhs, (0., 2*math.pi/float(x)**1.5),
                        [float(w)*(1+kick), 0., 0.], method="DOP853",
                        rtol=1e-12, atol=1e-16, max_step=1.)
        assert out.success and side*nu2 < 0
        departure = (out.y[0, -1]-out.y[0, 0])/(kick*float(w))
        print("  relative departure", departure)
        assert side*departure > 1e-4


def frequency(xs):
    for x in xs:
        matched = []
        for name in BRANCHES[-2:]:
            r1, _, _, _, target = perturb(name, x, mp.mpf("1e-4"))
            r2, t2, _, _, _ = perturb(name, x, mp.mpf("5e-5"))
            estimate = (4*r2-r1)/3
            print(name, float(x), "rotations %.12f err %.4g %.4g %.4g" %
                  (estimate, r1/target-1, r2/target-1, estimate/target-1))
            assert abs(estimate/target-1) < 1e-7
            assert abs((2*mp.pi*r2/t2)**(mp.mpf(2)/3)/x-1) < 1e-7
            matched.append(estimate)
        assert matched[0] > matched[1]
        print("excess/X^2", float((matched[0]-matched[1])/x**2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("set", choices=["primary", "reserve", "time"])
    args = parser.parse_args()
    mp.mp.dps = 60
    if args.set == "time":
        for label in BRANCHES[-2:]:
            for value in [".01", ".10"]:
                evolve(label, mp.mpf(value))
            threshold(label)
    else:
        primary = args.set == "primary"
        weak(mp.mpf(".20563593" if primary else ".6"))
        frequency(map(mp.mpf, [".001", ".01", ".05"] if primary else [".1", ".14"]))
