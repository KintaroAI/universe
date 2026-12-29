"""U-006a.01. Field extraction, integer/continuous controls and ODE tests."""
import argparse
from pathlib import Path

import numpy as np

from dense import HALF, JOBS, read_cube
from probe import Meter, evolve
from wave_cases import Run, add, links, require


def field(folder, job):
    p = read_cube(folder, job)
    j = np.zeros((2*HALF-1,)*3+(3,))
    directions = links(int(job.split("-")[1]))
    for step, coeff in directions:
        key = tuple(slice(1+d, p.shape[0]-1+d) for d in step)
        delta = p[key]-p[1:-1, 1:-1, 1:-1]
        for i, e in enumerate(step):
            if e:
                j[..., i] += float(coeff)*e/2*delta
    return p, j


def integer(folder, job):
    p, j = field(folder, job)
    m = Meter(j, 5)
    r = Run(1, 1, int(job.split("-")[1]))
    differences = []
    for cell in ((0, 0, 0), (1, 1, 0), (24, 0, 0), (9, 7, 15), (-78, -2, 61)):
        data = {(1, xyz): p[tuple(x+HALF for x in xyz)]
                for xyz in [cell]+[add(cell, e) for e, _ in links(r.stencil)]}
        target = np.asarray(r.current(data, 1, cell))
        differences.append(max(abs(target-m(cell))))
    print(job, "link max error", max(differences))
    require(max(differences) < 1e-16, "integer sample")


def validation():
    def polynomial(x, y, z):
        return np.stack([x**5*(y+z), x*y*z**4+1, (x-y*z)**3], axis=-1)

    xyz = np.indices((17,)*3, dtype=float)-8
    m = Meter(polynomial(*xyz), 5)
    points = [(1.25, -1.125, 3.375), (-3.25, -2.5, 2.75), (.13, .78, .625)]
    errors = [max(abs(m(p)-polynomial(*p))) for p in points]
    require(max(errors) < 1e-11, "polynomial")
    try:
        m((7.5, 0, 0))
    except ValueError:
        pass
    else:
        raise AssertionError("must reject missing support")
    m = Meter(np.broadcast_to(np.array([.25, -.125, .5]), (17, 17, 17, 3)), 5)
    run = evolve(m, np.zeros(6), 3., .5)
    uniform = np.array([1.125, -.5625, 2.25, .75, -.375, 1.5])
    require(max(abs(run.y[:, -1]-uniform)) < 1e-12, "uniform")
    m = Meter(-xyz.transpose(1, 2, 3, 0), 5)
    error = []
    for method in ("RK45", "DOP853"):
        state = np.array([3., 0., 0., 0., 2., 0.])
        run = evolve(m, state, 2*np.pi, .1, method=method)
        error.append(max(abs(run.y[:, -1]-state)))
    print("polynomial", max(errors), "oscillator RK45 DOP853", *error)
    require(max(error) < 3e-9, "oscillator")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?")
    args = parser.parse_args()
    validation()
    if args.folder:
        for job in JOBS:
            integer(args.folder, job)
