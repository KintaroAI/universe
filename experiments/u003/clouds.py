"""Free radial clocks in known spacetimes. Distinguish volume from shape."""

import argparse
import math

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp


def lapse(kind, k, u):
    root = math.sqrt(k)
    value, derivative = math.cos(root*u), -root*math.sin(root*u)
    if kind == "star":
        z = 3*math.sqrt(1-k)
        return (z-value)/(z-1), -derivative/(z-1)
    if kind in ("deSitter", "flat"):
        return value, derivative
    raise ValueError(kind)


def radius(kind, k, u0, times):
    """Hamiltonian a(chi) sqrt(1+p²) in units of central proper time."""
    def rhs(t, z):
        u, p = z
        a, da = lapse(kind, k, u)
        energy = math.hypot(1, p)
        return [a*p/energy, -da*energy]

    sol = solve_ivp(rhs, (0., times[-1]), [u0, 0.], t_eval=times,
                    method="DOP853", rtol=3e-13, atol=1e-15, max_step=.005)
    assert sol.success
    check = [lapse(kind, k, u)[0]*math.hypot(1, p) for u, p in sol.y.T]
    assert np.max(abs(np.array(check)-lapse(kind, k, u0)[0])) < 1e-12
    return sol.y[0]


def volume(k, u):
    # Integral of sin²(sqrt(k)*chi)/k, common solid angle suppressed.
    return u**3*sum((-k*u*u)**m*2**(2*m+1)/math.factorial(2*m+3) for m in range(9))


def extrapolate(series):
    # Values at increasing powers of two. Cancel leading even error terms.
    result = np.asarray(series)
    for i in range(1, len(series)):
        result = (4**i*result[:-1]-result[1:])/(4**i-1)
    return result[0]


def sweep(kind, k):
    times = np.array([.01, .02, .04, .08])
    sizes = np.array([.02, .04, .08, .16])
    measured = []
    for u0 in sizes:
        u = radius(kind, k, u0, times)
        measured.append(2*(1-volume(k, u)/volume(k, u0))/times**2)
    data = np.array(measured)
    at_release = np.array([extrapolate(row) for row in data])
    limit = extrapolate(at_release)
    if kind == "star":
        scale = (3*math.sqrt(1-k)-1)/2
        density = 1.5*k
        pressure = density*(1-math.sqrt(1-k))/(2*scale)
        target = density+3*pressure
        print("density only %.8f distant time %.8f" % (density, limit*scale*scale))
        assert abs(target-density) > .01 and abs(target-limit*scale*scale) > .01
    else:
        target = -3*k
    print(kind, k, "observed %.11g target %.11g difference %.4g" %
          (limit, target, limit-target))
    print("  largest ball times", data[-1], "short time vs size", at_release)
    assert abs(limit-target) < 1e-6
    if k:
        assert abs(at_release[0]-target) < abs(at_release[-1]-target)/10
        assert abs(data[-1, 0]-at_release[-1]) < abs(data[-1, -1]-at_release[-1])/10
    return times, sizes, data, limit


def fall(m, start, tau):
    # Exact radial motion from rest, remaining above the horizon in these trials.
    x = tau*mp.sqrt(8*m/start**3)
    eta = mp.findroot(lambda y: y+mp.sin(y)-x, x/2)
    r = start*(1+mp.cos(eta))/2
    assert r > 2*m
    return r


def shear(mass):
    # Initially neighboring radii and equal initial angular velocity zero.
    mp.mp.dps = 60
    m = mp.mpf(mass)
    r0 = mp.mpf(1)
    k = m/r0**3
    for experiment in ["exterior", "wave"]:
        target = mp.mpf(1)/(2 if experiment == "exterior" else 6)
        estimates = []
        for t in map(mp.mpf, [".2", ".1", ".05", ".025"]):
            if experiment == "exterior":
                transverse = fall(m, r0, t)/r0
                central = mp.diff(lambda r: fall(m, r, t), r0)
                paired = []
                for h in [mp.mpf("1e-6"), mp.mpf("5e-7")]:
                    radial = (fall(m, r0+h, t)-fall(m, r0-h, t))/(2*h)
                    paired.append(radial)
                assert abs(paired[1]-central) < abs(paired[0]-central)/3
                ratio = transverse**2*(4*paired[1]-paired[0])/3
                assert abs(ratio-transverse**2*central) < mp.mpf("1e-22")
            else:
                ratio = mp.cosh(t*mp.sqrt(k))*mp.cos(t*mp.sqrt(k))
            value = (1-ratio)/(k*k*t**4)
            estimates.append(value)
            if t == mp.mpf(".2"):
                print(experiment, mass, "initial apparent loss %.8g" % (2*(1-ratio)/t**2))
        limit = extrapolate(estimates[::-1])
        print("  fourth order", [round(float(x), 9) for x in estimates], "limit %.12g" % limit)
        assert abs(limit-target) < 1e-9
        assert abs(estimates[-1]-target) < abs(estimates[0]-target)/40


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=["primary", "reserve"])
    args = parser.parse_args()
    if args.group == "primary":
        sweep("star", .2)
        sweep("flat", 0)
        shear(".1")
    else:
        sweep("star", .65)
        sweep("deSitter", .16)
        shear(".325")
