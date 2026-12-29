"""U-004c.01. Replay actual terminal erasures through the weak field solver."""

import argparse
from collections import Counter
from itertools import accumulate
from pathlib import Path
import sys

from wave_cases import Q, Run, ZERO, add, require

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"u002"))
from crossing_graph import FIRST, SQUARE, World
from crossings import U

CASES = {"square": SQUARE, "hex": (FIRST, (ZERO,)*len(FIRST))}
UP = (0, 0, 1)
ROUNDS = 192


def stations(pair):
    steps = [tuple(t//U for t in v) for v in pair[0]]
    positions = list(accumulate(steps, add, initial=ZERO))
    require(positions[-1] == ZERO, "loop")
    return positions[:-1]


def generate(name, root):
    pair = CASES[name]
    graph = World(pair, ROUNDS+2)
    base = graph.shape()
    fixed, folded = {}, {}
    for node, point in zip(graph.sites, stations(pair)):
        for depth, x in enumerate(graph.arm(node)[1:], 1):
            fixed[x] = add(point, UP)
            folded[x] = fixed[x] if depth % 2 else point
    lines = []
    for tick in range(ROUNDS):
        initial = set(graph.adj)
        for hop in range(3):
            plan = graph.options()
            require(len(plan) == len(pair[0]), "all stations")
            for u, dest, tag, k in plan:
                for _ in range(k):
                    graph.pulse(u, True)
                graph.slide(tag, u, dest)
        require(set(graph.adj) <= initial, "uncanceled birth")
        lost = initial-set(graph.adj)
        require(len(lost) == len(pair[0]), "round count")
        for v in sorted(lost):
            lines.append((tick, v, *fixed[v], *folded[v]))
        if (tick+1) % len(pair[0]) == 0:
            require(base == graph.shape(), "unrestored core")
    require(len(lines) == graph.counts["terminal"] ==
            graph.counts["erase"]-graph.counts["birth"], "inventory")
    with (root/f"{name}.events").open("x") as f:
        for row in lines:
            print(*row, file=f)
    print(name, dict(graph.counts), flush=True)


def meters():
    for r in (12, 18, 24, 32, 40):
        for step in FIRST:
            yield tuple(r*t//U for t in step)
    for r in (8, 12, 16, 20, 24):
        yield (r, r, r)


def build(name, kind, stencil, root):
    run = Run(220, 2*ROUNDS, stencil)
    seen = set()
    counts = Counter()
    for line in (root/f"{name}.events").read_text().splitlines():
        tick, vertex, *xyz = map(int, line.split())
        require(len(xyz) == 6 and vertex not in seen and 0 <= tick < ROUNDS, "event")
        seen.add(vertex)
        site = tuple(xyz[:3] if kind == "fixed" else xyz[3:])
        run.source[2*tick, site] += Q/(4*run.dt)
        counts[site] += 1
    require(len(seen) == ROUNDS*len(CASES[name][0]), "supply")
    for t in range(run.steps-191, run.steps+1):
        for site in meters():
            run.sense(t, site)
    require(run.margin() > 0, "wall")
    return run, counts


def jobs(names, root):
    for name in names:
        for kind in ("fixed", "folded"):
            for stencil in (7, 19):
                yield name, kind, stencil, root/f"{name}-{kind}-{stencil}.bin"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("names", nargs="+", choices=list(CASES))
    parser.add_argument("--binary", type=Path)
    args = parser.parse_args()
    if args.binary is None:
        for name in args.names:
            generate(name, args.out)
    else:
        for name, kind, stencil, path in jobs(args.names, args.out):
            run, _ = build(name, kind, stencil, args.out)
            print(path.name, "reads", len(run.reads), "margin", run.margin(), flush=True)
            run.run(args.binary, path)
