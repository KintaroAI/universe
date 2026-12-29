"""Finite elapsed time, translated continuous line profile. Never imported by the solver."""

from functools import lru_cache
import math

import numpy as np

from wave_cases import cloud, require


@lru_cache(None)
def legendre(order):
    x, w = np.polynomial.legendre.leggauss(order)
    return (x+1)/2, w/2


def rise_scale(t, rise):
    x = np.clip(t/rise, 0., 1.)
    return sum(math.comb(17, j)*x**j*(1-x)**(17-j) for j in range(9, 18))


def inside(w, a):
    """Interior Green function and derivative with respect to w by Horner's rule."""
    x = w*(a*a/4)
    require(np.max(np.abs(x)) < 12., "tail series range")
    val, derivative = 1., 0.
    for k in range(29, 0, -1):
        derivative = (val + derivative*x)/(k*(k+1))
        val = 1 + val*x/(k*(k+1))
    return val*a*a/2, derivative*a**4/8


def points(displacements, speed, age, rise, gamma, order=28):
    """Return four columns P, j_x, j_y, j_z, for Q/(4 pi)=1. Require full direct signal."""
    a, B = gamma/2, 1-speed*speed
    delta = np.asarray(displacements, dtype=float)
    x, y, z = delta.T
    r = np.sqrt(x*x+B*(y*y+z*z))
    u = (speed*x+r)/B
    require(np.min(age-u) >= rise, "ramp front still in view")
    e = np.array([1., 0., 0.])
    du = (delta+speed*u[:, None]*e)/r[:, None]
    dr = np.stack([x, B*y, B*z], axis=1)/r[:, None]
    direct = np.exp(-a*u)
    p = direct/r
    j = -p[:, None]*(a*du+dr/r[:, None])
    if a:
        # Boundary from differentiating the lower integration limit.
        j -= direct[:, None]*(a*a/2)*du
        nodes, weights = legendre(order)
        for low, high in ((u, age-rise), (np.full_like(u, age-rise), age)):
            length = (high-low)[:, None]
            s = low[:, None] + length*nodes
            sq = B*s**2-2*speed*x[:, None]*s-np.sum(delta**2, axis=1)[:, None]
            G, dG = inside(sq, a)
            quadrature = length*weights*np.exp(-a*s)*rise_scale(age-s, rise)
            p += (quadrature*G).sum(axis=1)
            j -= 2*(quadrature*dG).sum(axis=1)[:, None]*delta
            j[:, 0] -= 2*speed*(quadrature*dG*s).sum(axis=1)
    return np.column_stack([p, j])


def density(s, n=8):
    if n == 1:
        return ((0 <= s) & (s < 1)).astype(float)
    return (s*density(s, n-1)+(n-s)*density(s-1, n-1))/(n-1)


@lru_cache(None)
def profile(order):
    xs, weights = legendre(order)
    s = np.hstack([xs+i for i in range(8)])
    w = np.tile(weights, 8)*density(s)
    require(abs(w.sum()-1) < 1e-13, "continuous normalization")
    return s-4, w


def prediction(path, kind, loc, t, order=8):
    """loc relative to the final source position at path.steps."""
    shape = "walk" if kind in ("lag", "carry") else "point"
    source = cloud(19, shape)
    by_time = {}
    for (wait, dx), p in source.items():
        by_time.setdefault(wait, []).append((dx, float(p)))
    x, w = profile(order)
    longitudinal = np.column_stack([x, np.zeros_like(x), np.zeros_like(x)])
    result = np.zeros(4)
    for wait, terms in by_time.items():
        origins, shares = zip(*terms)
        shift = np.asarray(origins, dtype=float)
        shift[:, 0] += path.speed*((t-path.steps)*.5-(wait if kind == "lag" else 0))
        rel = np.asarray(loc)-shift[:, None, :]-longitudinal
        weights = np.outer(shares, w)
        resp = points(rel.reshape(-1, 3), path.speed, t*.5-wait, path.rise, path.gamma)
        result += weights.ravel()@resp
    return result


def verify():
    import mpmath as mp
    from run_motion import Path

    mp.mp.dps = 35

    def direct(pos, v, t, rise, gamma):
        a = mp.mpf(gamma)/2
        x, y, z = pos
        dist = lambda u: mp.sqrt((x+v*u)**2+y*y+z*z)
        q = mp.findroot(lambda u: u-dist(u), (0, dist(0)/(1-abs(v))))
        front = mp.exp(-a*q)/(q*(1-mp.diff(dist, q)))

        def term(u):
            w = mp.sqrt(max(0, u*u-dist(u)**2))
            ramp = mp.betainc(9, 9, 0, min(1, (t-u)/rise), regularized=True)
            return mp.exp(-a*u)*ramp*(a*mp.besseli(1, a*w)/w if w else a*a/2)
        return front+mp.quad(term, [q, t-rise, t])

    errors = []
    settings = [((-3, 11, -8), .125, 81, 21, 1/16), ((9, 8, 0), -.25, 152, 45, 1/32)]
    for pos, *pars in settings:
        raw = points([pos], *pars)[0]
        r = math.hypot(*pos)
        errors.append(abs(raw[0]-float(direct(pos, *pars)))*r)
        for i in range(3):
            def side(h):
                a = list(pos)
                a[i] += h
                return direct(a, *pars)
            h = mp.mpf("1e-9")
            numerical = float((side(h)-side(-h))/(2*h))
            errors.append(abs(numerical-raw[i+1])*r*r)
    print("integral and spatial derivative errors", len(errors), max(errors))
    require(max(errors) < 1e-9, "tail")
    errors = []
    for kind in ("smooth", "lag", "carry"):
        p = Path(96, 144, .125, (1, -2, 3), 20, 1/64 if kind == "smooth" else 0)
        u, v = [prediction(p, kind, (-12, 12, 6), p.steps, order) for order in (8, 12)]
        errors.append(max(abs(u-v))*18**2)
    print("longitudinal profile errors", max(errors))
    require(max(errors) < 1e-10, "profile quadrature")


if __name__ == "__main__":
    verify()
