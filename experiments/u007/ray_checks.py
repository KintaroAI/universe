"""U-007a.01. Light deflection and radar delay from four static actions."""

import argparse
import math
from pathlib import Path
import sys

import mpmath as mp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"u006"))
from metrics import BRANCHES, LIGHT, SOLAR, RADIUS, CALIBRATED
from metrics import factors, slopes, log_index_change, index_float


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def closest(name, x):
    if name == "conformal":
        return mp.mpf(1)
    if name == "reciprocal":
        return -mp.lambertw(-2*x)/(2*x)
    def f(y):
        a, b = factors(name, x*y)
        return y-b/a
    y = mp.findroot(f, 1, solver="newton")
    return y


def leg(name, x, y0, end=0, time=False):
    # y = b/r = y0*(1-t²). Evaluate the turning-point difference
    # as a logarithmic increment to keep the singular end regular.
    tmax = mp.sqrt(1-end/y0)
    w0 = x*y0

    def integrand(t):
        t2 = t*t
        change = log_index_change(name, w0, -w0*t2)
        shifted = mp.expm1(2*change)
        if t == 0:
            a, b = slopes(name, w0)
            ang = mp.sqrt(2/(1-w0*(b-a)))
        else:
            ang = 2*t/mp.sqrt(t2*(2-t2)+shifted)
        return ang*(1+shifted)/(1-t2)**2 if time else ang
    return mp.quad(integrand, [0, tmax])


def angle(name, x):
    y0 = closest(name, x)
    return 2*leg(name, x, y0)-mp.pi


def ode_angle(name, x):
    def f(phi, state):
        y, z = state
        w = x*y
        a, b = slopes(name, w)
        n = index_float(name, w)
        return z, x*n*n*(b-a)-y

    def endpoint(phi, state):
        return state[0]

    endpoint.terminal = True
    endpoint.direction = -1
    sol = solve_ivp(f, (0., 20.), [0., 1.], method="DOP853",
                    rtol=1e-13, atol=1e-15, max_step=.08, events=endpoint)
    require(sol.status == 1, (name, x, sol.message))
    return sol.t[-1]-math.pi


def deflection():
    previous = {s: 0. for s in BRANCHES}
    err = 0.
    for strength in [".0001", ".02", ".1", ".16", ".18"]:
        x = mp.mpf(strength)
        values = {}
        for name in BRANCHES:
            y0 = closest(name, x)
            a, b = slopes(name, x*y0)
            require(1-x*y0*(b-a) > 0, "inner turning point")
            result = angle(name, x)
            err = max(err, float(abs(result-ode_angle(name, float(x)))))
            if name == "conformal":
                require(abs(result) < 1e-45, "conformal control")
            else:
                require(result > previous[name], "ordering")
            values[name] = result
            previous[name] = result
        require(values["reciprocal"] > values["schwarzschild"], "excess")
        print("x", strength, *(mp.nstr(y, 10) for y in values.values()))
    print("ODE max absolute", err)
    require(err < 1e-9, "ODE")
    x = mp.mpf("1e-6")
    for name, lead, second in zip(BRANCHES, [0, 2, 4, 4], [0, 5*mp.pi/4, 4*mp.pi, 15*mp.pi/4]):
        coeff = (angle(name, x)-lead*x)/x**2
        print(name, "second", mp.nstr(coeff, 12), "error", mp.nstr(coeff-second, 6))
        require(abs(coeff-second) < mp.mpf(".0001"), (name, coeff, second))
    for name in BRANCHES:
        print(name, "closest radius/impact at .18", float(1/closest(name, mp.mpf(".18"))))
    for x in [mp.mpf(SOLAR)/(RADIUS*LIGHT**2), mp.mpf(SOLAR)/(2*RADIUS*LIGHT**2),
              mp.mpf(CALIBRATED)/24]:
        exp = angle("reciprocal", x)*648000/mp.pi
        sch = angle("schwarzschild", x)*648000/mp.pi
        print("strength", mp.nstr(x, 12), "arcsec", mp.nstr(exp, 14), mp.nstr(sch, 14),
              "difference microarcsec", mp.nstr((exp-sch)*1e6, 10))


def delay(name, x0, d1, d2):
    # x0 = r_g / b0. Distances in units b0, time in b0/c.
    ends = [mp.sqrt(d*d+1) for d in (d1, d2)]
    target = mp.atan(d1)+mp.atan(d2)

    def path(b, time=False):
        x = x0/b
        y0 = closest(name, x)
        return sum(leg(name, x, y0, b/r, time) for r in ends)*(b if time else 1)

    if name == "conformal":
        b = mp.mpf(1)
    else:
        b = mp.findroot(lambda u: path(u)-target, (mp.mpf(1), mp.mpf("1.01")),
                        tol=mp.mpf("1e-40"))
    require(b > 0, "branch")
    residual = abs(path(b)-target)/target
    duration = path(b, True)
    flat = d1+d2
    A, _ = factors(name, x0/ends[0])
    slope = dict(zip(BRANCHES, [0, 1, 2, 2]))[name]
    lead = slope*x0*(mp.asinh(d1)+mp.asinh(d2))
    return b, duration-flat, lead, A*duration-flat, residual


def shoot(name, x0, d1, d2):
    def step(x, state):
        y, p, excess = state
        r2 = x*x+y*y
        w = x0/math.sqrt(r2)
        a, b = slopes(name, w)
        q = -(1+p*p)*(b-a)*w*(y-p*x)/r2
        extra = math.expm1(log_index_change(name, 0, w, math)+.5*math.log1p(p*p))
        return p, q, extra

    def end(p):
        sol = solve_ivp(step, (-d1, d2), [1., p, 0.], method="DOP853",
                        rtol=3e-13, atol=[1e-14, 2e-17, 1e-17])
        require(sol.success, sol.message)
        return sol.y[0, -1]-1, sol.y[2, -1]

    p = brentq(lambda v: end(v)[0], -1e-6, 1e-5, xtol=1e-18)
    return end(p)


def returns():
    b0 = 2*RADIUS
    nominal = mp.mpf(SOLAR)/(b0*LIGHT**2)
    for d1, d2 in [(20, 40), (100, 800)]:
        print("endpoints", d1, d2, flush=True)
        scale = 2*nominal*(mp.asinh(d1)+mp.asinh(d2))
        for name in BRANCHES:
            b, dt, lead, proper, err = delay(name, nominal, d1, d2)
            trial, weak, weaklead, _, err2 = delay(name, nominal/100, d1, d2)
            e, de = shoot(name, float(nominal), d1, d2)
            discrepancy = abs(de-dt)/scale
            require(discrepancy < 1e-4 and abs(e) < 1e-10, "shooting")
            if name == "conformal":
                require(max(abs(dt), abs(weak)) < mp.mpf("1e-38"), "flat path")
                f, reduction = 0, 0
            else:
                f = abs(dt/lead-1)
                reduction = f/abs(weak/weaklead-1)
                require(f < .002 and reduction > 50, ("leading", name, f, reduction))
            print(name, "b/b0, round-trip excess us, clock, relative, improvement,",
                  "shoot, root", *(mp.nstr(v, 9) for v in (
                      b, 2*dt*b0/LIGHT*1e6, 2*proper*b0/LIGHT*1e6, f, reduction,
                      discrepancy, max(err, err2))), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["rays", "return", "all"])
    mode = parser.parse_args().mode
    mp.mp.dps = 55
    if mode != "return":
        deflection()
    if mode != "rays":
        returns()
