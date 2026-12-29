"""Evaluate the U-004a.08 frozen histories on the requested probes only."""
import argparse
from pathlib import Path

import numpy as np

from motion_benchmark import prediction, profile
from run_motion import JOBS, OFFSETS, RADII, inputs, production
from wave_cases import Q, add, require


def stationary_path(path, radius):
    x, weights = profile(8)
    v = path.speed
    b = 1-v*v
    r = np.sqrt(x*x + b*radius**2)
    # Probe at x=0, so the relative x coordinate is -x.
    return weights@(np.exp(-path.gamma*(-v*x+abs(v)*r)/(2*b))/r)


def analyze(directory, name):
    path, kind, snapshots = inputs(name)
    _, case = JOBS[name]
    scale = Q*path.amount/(4*np.pi)
    r = production(name)
    data = r.decode((directory/(name+".bin")).read_bytes())
    results, angles, stationary = [], {}, []
    for t in snapshots:
        for loc in OFFSETS:
            p = add(loc, path.center)
            vector = np.asarray(r.current(data, t, p))/scale
            scalar = data[t, p]/scale
            theory = prediction(path, kind, loc, t)
            err = np.linalg.norm(vector-theory[1:])/np.linalg.norm(theory[1:])
            results.append((abs(scalar/theory[0]-1), err))
            if t == path.steps and loc[0] == loc[2] == 0 and loc[1] > 0:
                angles[loc[1]] = (vector[0]/vector[1], theory[1]/theory[2])
                if case == "damped":
                    stationary.append(abs(scalar/stationary_path(path, loc[1])-1))
    require(len(results) == 87 and tuple(angles) == RADII, "coverage")
    require(np.isfinite(results).all() and np.isfinite(list(angles.values())).all(), name)
    ep, ej = np.max(results, axis=0)
    observed, expected = np.asarray(list(angles.values())).T
    gap = np.max(abs(observed-expected))
    tests = {"profile": ej > .02 if kind == "snap" else max(ep, ej) < .002}
    if case in ("smooth", "carry"):
        tests["neutral"] = max(abs(observed)) < .001
    if case in ("lag", "damped"):
        tests["lag"] = gap < .002 and min(observed*path.speed) > 0
        tests["trend"] = (abs(angles[32][0]) > abs(angles[64][0]) if case == "lag"
                          else abs(angles[32][0]) < abs(angles[64][0]))
    if case == "damped":
        tests["tail"] = max(stationary) > .01
    misses = [k for k, ok in tests.items() if not ok]
    print("MISS" if misses else "OK", name, f"P {ep:.7g} j {ej:.7g} "
          f"angular gap {gap:.7g} vs stationary {max(stationary, default=0):.6g}", *misses)
    for label, row in [("observed", observed), ("expected", expected)]:
        print(" ", label, *[f"{x:+.8g}" for x in row])
    return len(tests), [name+"/"+m for m in misses]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    failures, total = [], 0
    for job in JOBS:
        n, bad = analyze(args.folder, job)
        failures.extend(bad)
        total += n
    print("jobs", len(JOBS), "decisions", total, "misses", len(failures), failures)
