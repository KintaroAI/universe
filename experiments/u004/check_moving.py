"""U-004a.07. Compare moving steady fields and a time integral, c_s = Q/(4 pi) = 1."""
import argparse
import math

import mpmath as mp
import sympy as sp

from wave_cases import cloud, require


def symbolic():
    x, y, v, a = sp.symbols("x y v a", positive=True)
    B = 1-v*v
    R = sp.sqrt(x*x+B*y*y)
    s = sp.exp(-a*v*(x+R)/B)/R
    steady = B*sp.diff(s, x, 2)+sp.diff(s, y, 2)+sp.diff(s, y)/y+2*a*v*sp.diff(s, x)
    require(sp.simplify(steady/s) == 0, "moving stationary residual")
    t = (v*x+R)/B
    require(sp.simplify(t*t-(x+v*t)**2-y*y) == 0, "retarded root")
    require(sp.simplify(t-v*(x+v*t)-R) == 0, "retarded Jacobian")
    print("stationary differential equation, retarded root and Jacobian checked")


def steady(pos, v, a=0.):
    x, y, z = pos
    B = 1-v*v
    r = math.sqrt(x*x+B*(y*y+z*z))
    lam = a*v/B
    phi = math.exp(-lam*x-abs(lam)*r)/r
    j = tuple(-phi*((1/r+abs(lam))*u/r + (lam if i == 0 else 0.))
              for i, u in enumerate((x, B*y, B*z)))
    return phi, j


def retarded(x, y, z, v, a, end=mp.inf):
    # Positive retarded root found numerically. Integrate I_1 rather
    # than the grid benchmark's power series. end is time since switch on.
    distance = lambda u: mp.sqrt((x+v*u)**2+y*y+z*z)
    r0 = distance(0)
    t = mp.findroot(lambda u: u-distance(u), (0, r0/(1-abs(v))))
    if end < t:
        return 0
    front = mp.exp(-a*t)/(t*(1-mp.diff(distance, t)))
    if not a:
        return front

    def interior(u):
        w = mp.sqrt(max(0, u**2-distance(u)**2))
        term = a*mp.besseli(1, a*w)/w if w else a*a/2
        return mp.exp(-a*u)*term

    return front+mp.quad(interior, [t, end])


def controls(reserve):
    mp.mp.dps = 25
    errors = []
    velocities = (0., .125, -.125)
    if reserve:
        velocities += (.75, -.75, .5)
    for v in velocities:
        for pos in [(0, 3, 0), (4, 2, 1), (-3, 0, 1), (2, 0, 0)]:
            p, j = steady(pos, v)
            r = math.hypot(*pos)
            errors.append(abs(p-float(retarded(*pos, v, 0)))*r)
            for axis, val in enumerate(j):
                def moved(x):
                    args = list(pos)
                    args[axis] = x
                    return retarded(*args, v, 0)
                errors.append(abs(val-float(mp.diff(moved, pos[axis])))*r*r)
    print("undamped checks", len(errors), "max", format(max(errors), ".6g"))
    require(max(errors) < 1e-9, "undamped")
    for v in velocities:
        pos = (-2, 3, 1)
        a = mp.mpf("0.375")
        p, _ = steady(pos, v, float(a))
        p0 = float(retarded(*pos, v, a))
        err = abs(p0/p-1)
        p1 = float(retarded(*pos, v, a, 15))
        print("damped", v, "relative error", format(err, ".3g"),
              "short exposure deficit", format(1-p1/p, ".7g"))
        require(err < 1e-9 and p0 >= p1, "damped integral")
        if v == 0:
            require(1-p1/p > .1, "transient")
    for v in velocities:
        d = (1-v*v)**.5
        if v:
            require(abs(steady((0, 1, 0), v)[1][0]) == 0 and abs(v/d) > .1,
                    "naive retardation control")
    print("retarded aiming control checked")


def mark(pos, v, keep):
    fields = []
    for (t, (x, y, z)), w in cloud(19, "walk").items():
        rel = (pos[0]-x+(0 if keep else v*t), pos[1]-y, pos[2]-z)
        fields.append((steady(rel, v)[1], float(w)))
    return tuple(math.fsum(j[i]*w for j, w in fields) for i in range(3))


def transverse(reserve):
    tau = sum(t*w for (t, _), w in cloud(19, "walk").items())
    for v in ((.125, .25, -.5) if reserve else (.125,)):
        target = v*float(tau)/(1-v*v)
        for r in (32, 64, 128, 256, 512, 1024):
            values = []
            for keep in (False, True):
                j = mark((0, r, 0), v, keep)
                values.append(j[0]/j[1])
            measured, carried = values
            print(f"v {v:+.3f} r {r} lag {measured:+.9g} carry {carried:+.9g} "
                  f"coefficient {measured*r:+.9g} target {target:+.9g}")
        require(abs(measured*r/target-1) < .01, "leading dipole")
        require(abs(carried*r/target) < .01, "carried control")
    print("lag and carried", 18 if reserve else 6)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    extra = parser.parse_args().mode == "reserve"
    symbolic()
    controls(extra)
    transverse(extra)
