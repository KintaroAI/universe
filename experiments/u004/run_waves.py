"""Build reproducible mean-loss histories. Raw samples are native doubles outside Git."""

import argparse
from dataclasses import dataclass
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path

from wave_cases import Run, ZERO, add, links, require


@dataclass(frozen=True)
class Group:
    center: tuple
    strength: int
    wall: int
    steps: int
    pulse_wall: int
    pulse_steps: int
    rise: int
    switch: int
    offset: tuple
    radii: tuple


R = (12, 16, 24, 32, 48, 64, 96)
GROUPS = {
    "A": Group(ZERO, 1, 256, 384, 288, 464, 48, 68, (24, 0, 0), R),
    "B": Group((3, -4, 2), 7, 400, 560, 352, 576, 72, 88, (16, 16, 8), R+(128, 144))
}
STATIC = ((7, "point"), (7, "walk"), (19, "point"), (19, "walk"), (19, "axes"),
          (19, "round"), (19, "preview"))
PAIRS = ("equal", "unequal")
PULSE = ("pulse_point", "pulse_walk")
OFFSETS = ((0, 9, 0), (3, -5, 7), (-6, 2, 5))
PROBES = (16, 32, 64, 96)
JOBS = {f"{g}-{s}-{kind}": (g, s, kind) for g in GROUPS
        for s, kind in STATIC + tuple((19, k) for k in PAIRS+PULSE)}


def orbit(v):
    return sorted({tuple(x*y for x, y in zip(p, sign))
                   for sign in product((-1, 1), repeat=3) for p in permutations(v)})


def positions(group):
    for r in group.radii:
        for v in orbit((r, 0, 0)):
            yield r, v
        if r % 3 == 0:
            for v in orbit((2*r//3, 2*r//3, r//3)):
                yield r, v


def sources(group, kind):
    b = group.strength
    if kind in PAIRS:
        v = group.offset
        return (("walk", add(group.center, tuple(-x for x in v)), b if kind == "equal" else 1),
                ("walk", add(group.center, v), b if kind == "equal" else 7))
    return ((kind.removeprefix("pulse_"), group.center, b),)


@lru_cache(None)
def box(group):
    inside = {add(group.center, x) for x in product(range(-4, 5), repeat=3)}
    edges = []
    lt = links(19)
    for p in sorted(inside):
        for e, w in lt:
            q = add(p, e)
            if q not in inside:
                edges.append((p, q, float(w)))
    return sorted(inside), edges


def build(name):
    key, s, kind = JOBS[name]
    g = GROUPS[key]
    pulse = kind in PULSE
    r = Run(g.pulse_wall, g.pulse_steps, s) if pulse else Run(g.wall, g.steps, s)
    for shape, center, q in sources(g, kind):
        r.emit(shape, center, q, g.rise, g.switch if pulse else None)
    if pulse:
        inside, bonds = box(g)
        surface = sorted({v for x, y, _ in bonds for v in (x, y)})
        for t in range(r.steps+1):
            for distance in PROBES:
                r.sense(t, add(g.center, (distance, 0, 0)))
            if t < r.steps:
                r.reads.update((t, p) for p in surface)
            if t >= r.steps-1:
                r.reads.update((t, p) for p in inside)
        require({p for _, p in r.source}.issubset(inside), "loss outside box")
    else:
        for t in (r.steps-4, r.steps):
            if kind in PAIRS:
                for site in (*OFFSETS, ZERO):
                    r.sense(t, add(g.center, site))
                for e, _ in links(s):
                    r.sense(t, add(g.center, e))
            else:
                for _, v in positions(g):
                    r.sense(t, add(g.center, v))
    require(r.margin() > 0, "clamped wall")
    return r


def sample_file(directory, job):
    return Path(directory)/f"{job}.bin"


def load(directory, job):
    r = build(job)
    return r, r.decode(sample_file(directory, job).read_bytes())


def run(job, args):
    r = build(job)
    print(job, "side", 2*r.wall+1, "steps", r.steps, "events", len(r.source),
          "reads", len(r.reads), "margin", r.margin(), flush=True)
    if args.binary:
        path = sample_file(args.out, job)
        require(not path.exists(), f"result already present: {path}")
        r.run(args.binary, out=path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", help="omit to validate inputs only")
    parser.add_argument("--out", help="existing data directory")
    parser.add_argument("jobs", nargs="*", help="empty for all or supply job names")
    args = parser.parse_args()
    if args.binary:
        require(args.out and Path(args.out).is_dir(), "specify a directory for outputs")
    todo = args.jobs or list(JOBS)
    require(len(todo) == len(set(todo)) and set(todo) <= JOBS.keys(), "unknown job")
    for job in todo:
        run(job, args)
