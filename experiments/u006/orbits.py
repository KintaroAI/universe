"""U-006a.01. Predict from one reading, integrate in an independent frozen vector array."""

import argparse
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad

from check_probe import field
from dense import HALF, JOBS
from probe import Meter, evolve
from wave_cases import require


norm = np.linalg.norm
AXES = np.array([[1., 0., 0.], [0., 1., 0.]])
TILT = np.array([[2., 2., 1.], [2., -1., -2.]])/3
PLANES = (AXES, TILT)
FALL = (16, 24, 40, 64)


def half_time(p, r, mu):
    # Integrate the first integral of x''=-K/x^p from rest.
    # x=r*(1-u²) removes the endpoint singularity.
    scale = math.sqrt(r**(p+1)/(2*mu*24**(p-2)))

    def f(u):
        log = -math.log1p(-u*u)
        changed = log if p == 1 else math.expm1((p-1)*log)/(p-1)
        return 2*u/math.sqrt(changed)

    value = scale*quad(f, 0, 1/math.sqrt(2), epsabs=1e-12)[0]
    if p == 2:
        require(abs(value/scale-(math.pi/4+.5)) < 1e-12, "fall integral")
    return value


def event(f, sign, stop=False):
    f.direction = sign
    f.terminal = stop
    return f


def period(axis, mu):
    return 2*math.pi*math.sqrt(axis**3/mu)


def tangent(r, v, plane):
    return np.hstack([r*plane[0], v*plane[1]])


def falls(meter, mu, plane):
    times = []
    for r in FALL:
        initial = tangent(r, 0, plane)
        half = event(lambda t, arr: norm(arr[:3])-r/2, -1, True)
        s = evolve(meter, initial, 2*half_time(2, r, mu), 100., [half])
        require(len(s.t_events[0]) == 1, "no half crossing")
        times.append(s.t_events[0][0])
    slope = np.polyfit(np.log(FALL), np.log(times), 1)[0]
    errors = [max(abs(t/half_time(p, r, mu)-1) for r, t in zip(FALL, times))
              for p in (1, 2, 5)]
    print(f"fall slope {slope:.9f} errors 1 2 5", *[f"{e:.7g}" for e in errors])
    return errors[1] < .001 and min(errors[0], errors[2]) > .1


def invariants(s, period_count=6):
    # Include all accepted endpoints and 512 uniform samples per nominal cycle.
    ts = np.unique(np.r_[s.t, np.linspace(0, s.t[-1], period_count*512+1)])
    a = s.sol(ts).T
    h = np.cross(a[:, :3], a[:, 3:])
    change = max(norm(h-h[0], axis=1))/norm(h[0])
    plane = max(norm(np.cross(h, h[0]), axis=1)/norm(h, axis=1))/norm(h[0])
    return norm(a[:, :3], axis=1), change, plane


def circle(meter, mu, axes, r):
    initial = tangent(r, math.sqrt(mu/r), axes)
    crossing = event(lambda _, arr: arr[:3]@axes[1], 1)
    T = period(r, mu)
    s = evolve(meter, initial, 6.6*T, 100., [crossing])
    ts = s.t_events[0]
    hits = ts[ts > T/4][:6]
    require(len(hits) == 6 and np.min(axes[0]@s.sol(hits)[:3]) > 0, "circular returns")
    err = max(abs(np.diff(np.r_[0., hits])/T-1))
    radii, h, angle = invariants(s)
    drift = max(abs(radii/r-1))
    print(f"circle {r} period {err:.7g} radial {drift:.7g} H {h:.7g} plane {angle:.7g}")
    return err < .001 and drift < .002 and h < 1e-5, h


def ellipse(meter, mu, axes, rp, ra, cap=100., method="DOP853", save=None):
    a = (rp+ra)/2
    initial = tangent(rp, math.sqrt(mu*(2/rp-1/a)), axes)
    peri = event(lambda _, arr: arr[:3]@arr[3:], 1)
    apo = event(lambda _, arr: arr[:3]@arr[3:], -1)
    T = period(a, mu)
    s = evolve(meter, initial, 6.65*T, cap, [peri, apo], method=method)
    tp, ta = s.t_events
    tp, ta = tp[tp > .25*T][:6], ta[ta > .25*T][:6]
    require(len(tp) == len(ta) == 6 and np.all(ta < tp) and np.all(tp[:-1] < ta[1:]),
            "turn count")
    radii, h, plane = invariants(s)
    del radii
    time_error = max(abs(np.diff(np.r_[0., tp])/T-1))
    inner, outer = s.sol(tp)[:3], s.sol(ta)[:3]
    turn_err = max(max(abs(norm(inner, axis=0)/rp-1)), max(abs(norm(outer, axis=0)/ra-1)))
    angles = np.unwrap(np.r_[0., np.arctan2(axes[1]@inner, axes[0]@inner)])
    shift = np.mean(np.diff(angles))
    if save is not None:
        t = np.linspace(0., tp[-1], 3001)
        with save.open("xb") as out:
            np.savez(out, t=t, y=s.sol(t), axes=axes, peri=tp, apo=ta, mu=mu)
    print(f"ellipse {rp} {ra} {method} cap {cap:.0f} period {time_error:.7g} "
          f"turn {turn_err:.7g} H {h:.7g} plane {plane:.7g} apsidal {shift:+.10g}")
    return time_error < .002 and turn_err < .002 and abs(shift) < .001, h, shift


def crossing(meter, mu, axes):
    outcomes = []
    for factor in (.8, 1.1):
        initial = tangent(16, factor*math.sqrt(2*mu/16), axes)
        turn = event(lambda _, arr: arr[:3]@arr[3:], -1, True)
        outer = event(lambda _, arr: norm(arr[:3])-64, 1, True)
        s = evolve(meter, initial, 2*period(32, mu), 100., [turn, outer])
        outcomes.append(tuple(len(points) for points in s.t_events))
    print("escape decision", outcomes)
    return outcomes == [(1, 0), (0, 1)]


def suite(meter, mu, key, keep=None):
    ok, torque = [], []
    for label, axes in zip(("xy", "tilt"), PLANES):
        print(f"case {key} plane {label} mu {mu:.15g}", flush=True)
        ok.append(falls(meter, mu, axes))
        for r in (16, 32, 56):
            test, h = circle(meter, mu, axes, r)
            ok.append(test)
            torque.append(h)
        for rp, ra in ((16, 48), (20, 60)):
            dest = None if keep is None else keep/f"{key}-{label}-{rp}.npz"
            test, h, phi = ellipse(meter, mu, axes, rp, ra, save=dest)
            ok.append(test)
            torque.append(h)
            if key == "A19" and label == "tilt" and rp == 16:
                for cap, method in ((50., "DOP853"), (100., "RK45")):
                    _, _, check = ellipse(meter, mu, axes, rp, ra, cap, method)
                    ok.append(abs(check-phi) < 1e-6)
        ok.append(crossing(meter, mu, axes))
    print("summary", key, "passed", sum(ok), "total", len(ok), "max H", max(torque), flush=True)
    return all(ok), max(torque)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--save", type=Path)
    args = parser.parse_args()
    val = {}
    for job, key in zip(JOBS, ("A19", "A7", "B19")):
        _, array = field(args.folder, job)
        if key == "A19":
            origin = HALF-1
            mu = -24**2*array[origin+24, origin, origin, 0]
            require(mu > 0, "calibration")
        strength = mu*(7 if key == "B19" else 1)
        val[key] = suite(Meter(array, 5), strength, key, args.save)
        if key == "A19":
            val["linear"] = suite(Meter(array, 1), strength, "linear", args.save)
        del array
    print("A19", val["A19"][0], "B19", val["B19"][0],
          "A7 breaks a margin", not val["A7"][0],
          "torque ratio", val["linear"][1]/val["A19"][1])


if __name__ == "__main__":
    main()
