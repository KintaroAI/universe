"""Independent quadrature and pulse controls for U-004a.03. All powers are in the benchmark."""

import argparse
import math
from functools import lru_cache

import mpmath as mp
import sympy as sp


def need(ok, msg):
    if not ok:
        raise AssertionError(msg)


def compare(x, y, tol=1e-9):
    need(math.isclose(x, y, abs_tol=tol, rel_tol=tol), (x, y))
    return abs(x-y)


@lru_cache(None)
def polar(n):
    with mp.workdps(32):
        roots, weights = mp.gauss_quadrature(n, "legendre")
        return tuple((float(t), float(w)/2) for t, w in zip(roots, weights))


def shell(r, radius):
    """Independent angular integration of retarded Green functions after settling.

    Measure strength in units of Q/(4 pi) and return potential and outward current.
    """
    values = []
    for t, w in polar(36):
        dr = r-radius*t
        rr = r*r + radius*radius - 2*r*radius*t
        values.append((w/math.sqrt(rr), -w*dr/rr**1.5))
    return tuple(math.fsum(column) for column in zip(*values))


def simple():
    errors = []
    for radius in (1, 3):
        for r in (radius/3, 2*radius, 7*radius):
            phi, j = shell(r, radius)
            errors.append(compare(phi, 1/max(r, radius)))
            errors.append(compare(j, 0 if r < radius else -1/(r*r)))
    print("shell cases", len(errors)//2, "max residual", format(max(errors), ".3g"))
    # Integrate a continuous distribution of terminal radii, including its tail.
    for scale in (mp.mpf("0.25"), mp.mpf("2.5")):
        for x in (mp.mpf("0.5"), mp.mpf("2"), mp.mpf("20")):
            r = x * scale
            pdf = lambda z: mp.exp(-z/scale)/scale
            potential = lambda y: mp.quad(lambda z: pdf(z)/max(y, z), [0, y, mp.inf])
            derivative = mp.diff(potential, r)
            compare(1 + r*r*derivative, mp.exp(-x))
    # Two ad hoc rules. One fails addition, the other responds to an outer shell.
    magnitude = lambda j: abs(j)*j
    shifted = lambda p, j: p*j
    need(magnitude(2) != 2*magnitude(1), "nonlinear")
    need(shifted(1, 1)+shifted(1, 0) != shifted(2, 1), "outer shell")
    print("exponential tails 6 and response controls")


def symbolic():
    r, t, c = sp.symbols("r t c", positive=True)
    rate = sp.Function("rate")
    ret = t-r/c
    p = rate(ret)/r
    j = sp.diff(p, r)
    d = sp.diff(p, t)/c**2
    need(sp.simplify(sp.diff(d, t)-sp.diff(r*r*j, r)/r**2) == 0, "budget")
    need(sp.simplify(sp.diff(j, t)-c**2*sp.diff(d, r)) == 0, "kick")
    need(sp.simplify(j*r**2 + rate(ret)+r/c*sp.diff(rate(ret), t)) == 0, "front")
    # Angular momentum about a static center for an arbitrary radial current.
    pos = sp.Matrix(sp.symbols("x y z"))
    vel = sp.Matrix(sp.symbols("vx vy vz"))
    strength, coefficient = sp.symbols("alpha kappa", positive=True)
    current = -strength*pos
    torque = lambda field: vel.cross(vel) + pos.cross(field)
    angular = pos.cross(vel)
    need(sp.expand(torque(coefficient*current)) == sp.zeros(3, 1), "torque")
    drag = torque(coefficient*(current-vel))
    need(sp.expand(drag+coefficient*angular) == sp.zeros(3, 1), "relative velocity")
    need(drag != sp.zeros(3, 1), "drag must be detectable")
    print("time-dependent point solution and torque controls")


def pulse():
    # Q = sin^4(pi*t) on 0..1. Independent integral of site shortage changes.
    c = 2
    p = math.pi

    def q(t):
        if t <= 0 or t >= 1:
            return 0, 0, 0
        a, b = math.sin(p*t), math.cos(p*t)
        return a**4, 4*p*a**3*b, 4*p*p*a*a*(3*b*b-a*a)

    errors, reverse, quiet = [], 0, 0
    for r in (0.5, 2, 5):
        for t in (0.125, 0.33, 0.7, 1.0, 1.25, 1.7, 2.2, 3.3, 4):
            start, end = max(0, c*(t-1)), min(r, c*t)
            rate = 0
            if end > start:
                for z, w in polar(36):
                    x = (start + end + z*(end-start))/2
                    rate += (end-start)*w*x*q(t-x/c)[2]/(c*c)
            ret, dq, _ = q(t-r/c)
            inward = ret + r*dq/c
            reverse += inward < 0
            quiet += t > 1+r/c and inward == 0
            errors.append(compare(rate, q(t)[0]-inward))
    need(reverse and quiet, (reverse, quiet))
    print("pulse", len(errors), "reverse", reverse, "after", quiet,
          "max residual", format(max(errors), ".3g"))


def centers(pos, s, d):
    x = [pos[i]-s[i] for i in range(3)]
    length = math.hypot(*x)
    return tuple(-a/length**3 if length > d else 0.0 for a in x)


def surface_integral(position, radius, origin, source_radius):
    # The primary's radial formula is tested separately by shell().
    # Now average its field across a second, tilted emission cloud.
    force = [0.0]*3
    for t, w in polar(24):
        lat = math.sqrt(1-t*t)
        for k in range(48):
            a = 2*math.pi*k/48
            p = lat*math.cos(a), lat*math.sin(a), t
            site = tuple(x + radius*dx for x, dx in zip(position, p))
            for i, f in enumerate(centers(site, origin, source_radius)):
                force[i] += f*w/48
    return force


def pairs():
    cases, errors = 0, []
    for a, b, r, s in (((0, 0, 0), (0, 0, 12), 1, 3),
                       ((3, -2, 5), (6, 2, -7), 3, 1),
                       ((0, 0, 0), (1, -2, 1), 8, 1)):
        inside = math.dist(a, b) < max(r, s)
        u = surface_integral(a, r, b, s)
        v = surface_integral(b, s, a, r)
        for qa, qb in ((1, 1), (1, 7)):
            for ca, cb in ((1, 1), (1, 2)):
                # Q/m fixed here. Test whether forces can cancel when response varies.
                fa = [ca*qa*qb*x for x in u]
                fb = [cb*qa*qb*x for x in v]
                net = math.hypot(*(x+y for x, y in zip(fa, fb)))
                need((net < 1e-9) == (inside or ca == cb), "reciprocity")
                for i in range(3):
                    ref = 0 if inside else centers(a, b, 0)[i]
                    errors.append(compare(fa[i], ca*qa*qb*ref))
                    errors.append(compare(fb[i], -cb*qa*qb*ref))
                cases += 1
    # Differentiating the integrated current numerically probes every tide component.
    step = 1e-5
    for axis in range(3):
        for j in range(3):
            def component(h):
                center = [h if a == axis else 0 for a in range(3)]
                return sum(surface_integral(center, 0.5, (x, 0, 0), 0.5)[j]
                           for x in (-2, 2))
            tide = (component(step)-component(-step))/(2*step)
            target = (2 if j == 0 else -1)/4 if axis == j else 0
            errors.append(compare(tide, target))
    print("paired", cases, "tides 9", "max residual", format(max(errors), ".3g"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=("small", "reserve", "all"))
    group = parser.parse_args().group
    if group != "reserve":
        symbolic()
        simple()
        pulse()
    if group != "small":
        pairs()
