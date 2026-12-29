"""U-002c.02. Floquet maps of linear out-of-plane disturbances."""

import argparse
from itertools import product
import math

import numpy as np
from scipy.integrate import solve_ivp


def mode_map(s, chi, m, *, tol=2e-12, direct=False):
    """Return the two columns in the basis of displacement and derivative."""
    def ode(t, z):
        d = (1-s*s)/(1+s*s+2*s*math.cos(t))
        if direct:
            h = chi*d/2
            hp = chi*s*math.sin(t)*d*d/(1-s*s)
            a = 1j*m*hp-m*m*(1-d*d)/4
            b = 2j*m*h
        else:
            a = -m*m*(1-(1-chi*chi)*d*d)/4
            b = 0.
        u, v, w, x = z
        return [w, x, a*u+b*w, a*v+b*x]

    initial = np.eye(2, dtype=complex if direct else float).ravel()
    sol = solve_ivp(ode, (0., 2*math.pi), initial, method="DOP853",
                    rtol=tol, atol=.02*tol, max_step=math.pi/18)
    if not sol.success:
        raise ArithmeticError(sol.message)
    return sol.y[:, -1].reshape(2, 2)


def physical(T, s, chi, m):
    slope = 1j*m*chi*(1-s)/(2*(1+s))
    M = np.array([[1, 0], [slope, 1]])
    Mi = np.array([[1, 0], [-slope, 1]])
    return np.exp(1j*math.pi*m*chi)*M@T@Mi


def relative(left, right):
    return np.max(abs(left-right))/max(1., np.max(abs(right)))


def run(extra):
    cases = [.2]
    if extra:
        cases += [0., .02, .1, .4, .65, .92]
    flows = [0., .25, .8, 1.]
    harmonics = [0, 1, 2, 3, 4, 5, 8, 12]
    errors, controls, determinants, matrices = [], [], [], []
    traces = {}
    for params in product(cases, flows, harmonics):
        s, chi, m = params
        T = mode_map(*params)
        tr = np.trace(T)
        traces[params] = tr
        errors.append(relative(np.trace(mode_map(*params, tol=2e-9)), tr))
        if np.max(abs(T)) < 100:
            determinants.append(abs(np.linalg.det(T)-1))
        if m <= 1 or s == 0. or chi == 1.:
            controls.append(abs(tr-2*math.cos(math.pi*m*chi)))
        raw = physical(T, *params)
        if chi == 1. and m:
            controls.append(np.max(abs(raw-np.eye(2))))
        if m in {1, 2, 4}:
            ref = mode_map(*params, direct=True)
            matrices.append(relative(raw, ref))
    for s in cases:
        for chi in flows:
            values = [traces[s, chi, m] for m in harmonics[2:]]
            print(f"{s:4.2g} {chi:4.2g} "+" ".join(f"{x:.8g}" for x in values))
    print("error", len(errors), max(errors), "controls", len(controls), max(controls))
    print("physical", len(matrices), max(matrices), "det", len(determinants),
          max(determinants))
    if not (max(errors) < 1e-6 and max(controls) < 1e-7 and max(matrices) < 1e-7):
        raise AssertionError("one or more transfer maps failed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    run(parser.parse_args().mode == "reserve")
