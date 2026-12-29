"""Prescribe paths and terminal losses without any field formula. Times in wave units."""

from collections import defaultdict
from dataclasses import dataclass
from functools import lru_cache
import math

from wave_cases import ZERO, Q, Run, add, cloud, ramp, require


@dataclass(frozen=True)
class Path:
    wall: int
    steps: int
    speed: float
    center: tuple
    rise: int
    gamma: float = 0.
    amount: int = 1


@lru_cache(None)
def cardinal(x):
    """Centered degree-seven spline, truncated-power form."""
    t = 4-abs(x)
    if t <= 0:
        return 0.
    return math.fsum((-1)**k*math.comb(8, k)*(t-k)**7
                     for k in range(math.ceil(t)))/5040


def stencil(center, snap):
    if snap:
        return [(math.floor(center+.5), 1.)]
    lo = math.floor(center)
    return [(i, cardinal(i-center)) for i in range(lo-3, lo+5) if abs(i-center) < 4]


def history(path, kind, offsets, snapshots):
    require(kind in ("smooth", "snap", "lag", "carry"), "motion")
    marks = cloud(19, "walk" if kind in ("lag", "carry") else "point")
    r = Run(path.wall, path.steps, 19, gamma=path.gamma)
    end = r.steps*r.dt
    for t in range(r.steps):
        # Each delay and y,z group share the same longitudinal subcell position.
        scales = {flight: ramp(t*r.dt-flight, path.rise) for flight, _ in marks}
        target = path.amount*Q
        by_delay = {}
        for flight, _ in marks:
            if scales[flight] and flight not in by_delay:
                u = t*r.dt-end-(flight if kind == "lag" else 0)
                x = path.center[0] + path.speed*u
                by_delay[flight] = stencil(x, kind == "snap")
        deposit = defaultdict(float)
        for (flight, (dx, dy, dz)), w in marks.items():
            if flight not in by_delay:
                continue
            rate = target*float(w)*scales[flight]
            for i, a in by_delay[flight]:
                deposit[i+dx, path.center[1]+dy, path.center[2]+dz] += rate*a
        total = target*math.fsum(float(w)*scales[flight] for (flight, _), w in marks.items())
        require(abs(math.fsum(deposit.values())-total) < 1e-13*target, "normalization")
        require(all(a > 0 for a in deposit.values()), "sign")
        r.source.update({(t, loc): value for loc, value in deposit.items()})
    for t in snapshots:
        for offset in offsets:
            r.sense(t, add(path.center, offset))
    require(r.margin() > 0, "reflection")
    return r


# Production jobs below. The small controls above do not use these definitions.
RADII = (16, 24, 32, 48, 64)
OFFSETS = tuple(x for r in RADII for x in (
    (0, r, 0), (0, -r, 0), (0, 0, r), (r, 0, 0), (-r, 0, 0))) + tuple(
        (s*2*r//3, 2*r//3, -r//3) for r in (24, 48) for s in (-1, 1))
PATHS = {"A": Path(256, 384, .125, ZERO, 48),
         "B": Path(320, 448, -.25, (3, -4, 2), 56, amount=7)}
CASES = ("static", "smooth", "snap", "lag", "carry", "damped")
JOBS = {f"{key}-{case}": (key, case) for key in PATHS for case in CASES}


def inputs(name):
    from dataclasses import replace

    key, case = JOBS[name]
    path = PATHS[key]
    kind = case
    if case == "static":
        path = replace(path, speed=0.)
        kind = "smooth"
    if case == "damped":
        path = replace(path, gamma=1/32)
        kind = "smooth"
    snapshots = (path.steps-8, path.steps-4, path.steps)
    require(len(set(OFFSETS)) == 29, "probe geometry")
    return path, kind, snapshots


def production(name):
    path, kind, times = inputs(name)
    return history(path, kind, OFFSETS, times)


def main():
    import argparse
    import pathlib

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary")
    parser.add_argument("out", type=pathlib.Path)
    parser.add_argument("jobs", nargs="*")
    args = parser.parse_args()
    todo = args.jobs or list(JOBS)
    require(len(todo) == len(set(todo)) and set(todo) <= JOBS.keys(), "jobs")
    for name in todo:
        f = args.out/(name+".bin")
        require(args.out.is_dir() and not f.exists(), f)
        r = production(name)
        print(name, "sites", len(r.source), "reads", len(r.reads), "margin", r.margin(), flush=True)
        r.run(args.binary, out=f)


if __name__ == "__main__":
    main()
