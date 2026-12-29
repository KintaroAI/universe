"""Measure two cycles of an initially static circular line with winding."""

import argparse
from itertools import product
import math

import numpy as np
from scipy.integrate import solve_ivp


def integrate(a, stiffness, n, u, s, tol, samples=1025):
    """Coordinate Hamilton equations, c = 1, start at the large root."""
    b = stiffness*n**2
    A, B = math.exp(-u), math.exp(u)
    energy = 2*math.sqrt(a*b/(1-s*s))
    r0 = (energy+math.sqrt(energy**2-4*a*b))/(2*a)
    length = 8*math.sqrt(b/a)/A/math.sqrt(1-s*s)
    initial = [r0/B, 0., 0., 0.]

    def rates(R, P):
        r = R*B
        rest = a*r+b/r
        h = A*np.hypot(P/B, rest)
        vel = A**2*P/(B**2*h)
        dp = -A**2*rest*B*(a-b/r**2)/h
        beta = vel*B/A
        alpha = np.sqrt(1-beta**2)
        lap = A*alpha/r
        # Variation at fixed coordinate velocity and radius.
        strength = 2*A*(alpha*b/r+rest*beta**2/alpha)
        return h, vel, dp, lap, strength

    def rhs(t, state):
        return rates(state[0], state[1])[1:]

    def outer(t, state):
        return state[1]

    outer.direction = -1
    sol = solve_ivp(rhs, (0., 2.25*length), initial, method="DOP853",
                    atol=tol*.02, rtol=tol, events=outer, dense_output=True,
                    max_step=length/32)
    events = sol.t_events[0]
    if not sol.success or len(events) < 3 or events[0] != 0:
        raise ArithmeticError((events, sol.message))
    t = np.linspace(0, events[2], samples)
    R, P, theta, budget = sol.sol(t)
    h, vel, dp, lap, strength = rates(R, P)
    return dict(t=t, R=R, p=P, theta=theta, total=budget, h=h, j=strength,
                events=events, arcs=sol.y_events[0], steps=len(sol.t)-1)


def compare(params, tol):
    out = integrate(*params, tol)
    a, stiffness, n, u, s = params
    A, B = math.exp(-u), math.exp(u)
    e = 2*math.sqrt(a*stiffness*n*n/(1-s*s))
    omega = 2*a/e
    period = 2*math.pi/(omega*A)
    cos = np.cos(out["t"]*omega*A)
    y = e**2*(1+s*s+2*s*cos)/(4*a*a)
    H = A*e
    arcs = out["arcs"][:3]
    errors = [
        np.max(abs(out["h"]/H-1)),
        np.max(abs(np.diff(out["events"][:3])/period-1)),
        np.max(abs(np.diff(arcs[:, 2])/(2*math.pi)-1)),
        np.max(abs(np.diff(arcs[:, 3])/(H*period)-1)),
        np.max(abs((B*out["R"])**2-y))/np.max(y),
        np.max(abs(out["j"]/H-(1-s*cos))),
    ]
    return out["steps"], np.min(out["j"]/H), errors


def run(extra):
    trials = [(1, 1, 1, 0., .2)]
    if extra:
        trials = [(*p, u, s) for p, u, s in product(
            [(1, 1, 1), (3, 2, -2), (.4, 1.7, 3)],
            [-.15, 0., .35], [.002, .2, .65, .92])]
    for tol in [2e-9, 2e-12]:
        counts, strengths, results = zip(*(compare(case, tol) for case in trials))
        values = np.array(results)
        print("tolerance", tol, "cases", len(trials), "steps", min(counts),
              max(counts), "minimum J/H", min(strengths))
        for col, name in enumerate(["energy", "time", "angle", "integral",
                                    "radius2", "strength"]):
            worst = int(np.argmax(values[:, col]))
            print(f"{name:10s} {values[worst, col]:.6g}", trials[worst])
        if tol < 1e-10 and not (min(strengths) > 0 and
                               np.all(values < 1e-7)):
            raise AssertionError("tight integration failed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    run(parser.parse_args().mode == "reserve")
