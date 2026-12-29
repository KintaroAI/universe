"""U-004b.02. Translation and energy checks without integrating a trajectory."""

import argparse
from fractions import Fraction as F
import math

import sympy as sp


def require(ok, context):
    if not ok:
        raise AssertionError(context)


def turn(a, b):
    """Complex multiplication for two rational components."""
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def dot(a, b):
    return a[0]*b[0]+a[1]*b[1]


def wedge(a, b):
    return a[0]*b[1]-a[1]*b[0]


def scale(s, a):
    return tuple(s*t for t in a)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def phase(u, k):
    w = F(1), F(0)
    for _ in range(k):
        w = turn(w, u)
    require(dot(w, w) == 1, "rotation")
    return w


def mode_checks(modes, phases, shift, failure=None):
    speed2, rho = F(25, 4), F(7, 3)
    field_energy = interaction = field_momentum = F(0)
    forces = [F(0)]*len(phases)
    velocities = [F(4-i*7, 3+i) for i in range(len(phases))]
    quadratics = [F(0)]*3
    for k in modes:
        rotate = phase(shift, k)
        p = turn(rotate, (F(2-3*k, k+2), F(k+1, 3*k)))
        b = turn(rotate, (F(k*k-2, 4*k), F(-5*k, 7)))
        s = sd = (F(0), F(0))
        for i, (position, v) in enumerate(zip(phases, velocities)):
            u = phase(turn(position, shift), k)
            q = [1, 7, 2, 5][i]
            coeff = F(q*(-1)**(i*k), (i+1)*(k+2)**2)
            s = add(s, scale(coeff, u))
            change = scale(k*coeff, (-u[1], u[0]))
            sd = add(sd, scale(v, change))
            factor = F(1)
            if i == 0 and failure == "passive":
                factor += F(1, 7)
            if i == 1 and failure == "profile" and k == modes[-1]:
                factor /= 2
            forces[i] += rho/2*dot(change, p)*factor

        # p' = b and b' = speed^2 (s - k^2 p).
        acc = scale(speed2, add(s, scale(-k*k, p)))
        field_energy += rho/2*(dot(b, acc)/speed2 + k*k*dot(p, b))
        interaction -= rho/2*(dot(sd, p)+dot(s, b))
        if failure != "momentum":
            field_momentum += rho*k/(2*speed2)*(wedge(b, b)+wedge(p, acc))
        quadratics[0] += rho/4*(dot(b, b)/speed2 + k*k*dot(p, p))
        quadratics[1] -= rho/2*dot(s, p)
        quadratics[2] += rho*k/(2*speed2)*wedge(p, b)
    de = field_energy+interaction+sum(f*v for f, v in zip(forces, velocities))
    dp = field_momentum+sum(forces)
    if failure is None:
        require(de == dp == 0, (de, dp))
    else:
        require(dp != 0 and (failure == "momentum") == (de == 0), (failure, de, dp))
    return quadratics, forces


def batches(reserve):
    base = [(F(3, 5), F(4, 5)), (F(-5, 13), F(12, 13))]
    more = [(F(7, 25), F(-24, 25)), (F(-8, 17), F(-15, 17))]
    jobs = [([1, 2, 3], base)]
    if reserve:
        jobs.extend([([2, 3, 7], more), ([1, 5, 6, 9], base+more),
                     ([3, 8], more+base[:1])])
    for modes, positions in jobs:
        for failure in (None, "passive", "profile", "momentum"):
            ref = mode_checks(modes, positions, (1, 0), failure)
            for rotate in (base[0], more[0], (0, -1)):
                require(ref == mode_checks(modes, positions, rotate, failure), "translation")
    print("exact balances", 4*len(jobs), "broken controls", 12*len(jobs))


def balls():
    # F = Q/(4 pi), with rho=1. Integrate field and interaction separately.
    r, R, f, b, D = sp.symbols("r R f b D", positive=True)
    inner, outer = f*(3-r**2/R**2)/(2*R), f/r
    require(sp.simplify(inner.subs(r, R) - outer.subs(r, R)) == 0, "surface")
    inv_lap = -sp.diff(r*r*sp.diff(inner, r), r)/r**2
    require(sp.simplify(inv_lap-3*f/R**3) == 0, "density")
    grad = sp.integrate((r*sp.diff(inner, r))**2, (r, 0, R))
    grad += sp.integrate((r*sp.diff(outer, r))**2, (r, R, sp.oo))
    pair = sp.integrate(r*r*inv_lap*inner, (r, 0, R))
    require(sp.simplify(grad/2 - pair + 3*f*f/(5*R)) == 0, "self energy")
    # Average b/d over directions centered inside the first ball, D>R.
    y = sp.symbols("y", positive=True)
    avg = sp.integrate(y*b/y, (y, D-r, D+r))/(2*D*r)
    cross = sp.integrate(avg*inv_lap*r*r, (r, 0, R))
    require(sp.simplify(cross-b*f/D) == 0, "pair")
    require(sp.simplify(sp.diff(cross, D)+b*f/D**2) == 0, "sign")
    print("uniform ball and separated pair integrals checked")


def capture():
    c, g, gravity = 299792458, 9.8, 6.67430e-11
    year, axis, decay = 365.25*86400, 12274000., .203
    k0 = g/c
    max_rate = decay/(2*year*axis)
    print(f"minimum k {k0:.9g} minimum rho {k0*k0/(4*math.pi*gravity):.9g}")
    print(f"q/m upper {4*math.pi*gravity/k0:.8g} power/m lower {k0*c*c:.9g}")
    print(f"lambda budget {max_rate:.8g} fraction {max_rate/k0:.8g}")
    for f in (1, 1e-6, max_rate/k0):
        dh = -math.expm1(-k0*year*f)
        print(f"drag fraction {f:.7g} angular loss {dh:.8g} initial m/y {2*axis*k0*year*f:.8g}")
    require(math.exp(-k0*year) < .5 and 1e-6*k0 > max_rate, "drag")
    print(f"unbounded speed in units of c {k0/max_rate:.9g}")
    require(g/(2e8*c) < max_rate, "counterexample")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    batches(parser.parse_args().mode == "reserve")
    balls()
    capture()
