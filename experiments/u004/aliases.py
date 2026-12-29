"""U-004a.09. Forecast an unwanted frequency and generate fresh raw histories."""

import argparse
from fractions import Fraction as F
from functools import lru_cache
import math
from pathlib import Path

from wave_cases import Q, Run, add, ramp, require

CENTER = (1, 3, -2)
RANGE = range(22, 123)
JOBS = [(n, m) for n in (-8, 10) for m in (8, 12)]


def root(n):
    speed = abs(2/n)
    lo, hi = 0., math.pi
    for _ in range(55):
        k = (lo+hi)/2
        f = math.sin(speed*(2*math.pi-k)/4) - .5*math.sin(k/2)
        if f < 0:
            hi = k
        else:
            lo = k
    return (lo+hi)/2


@lru_cache(None)
def placement(phase, m):
    cells = []
    for i in range(-m//2, m//2+1):
        x = i-phase+F(m, 2)
        y = sum((-1)**j*math.comb(m, j)*max(x-j, 0)**(m-1) for j in range(m+1))
        if y:
            cells.append((i, y/math.factorial(m-1)))
    require(all(w > 0 for _, w in cells) and sum(w for _, w in cells) == 1, "weight")
    require(sum((i-phase)*w for i, w in cells) == 0, "mean")
    require(sum((i-phase)**2*w for i, w in cells) == F(m, 12), "variance")
    return tuple((i, float(w)) for i, w in cells)


def sensor(n, r):
    return add(CENTER, (r if n < 0 else -r, 0, 0))


def build(n, m):
    r = Run(384, 520, 19)
    for t in range(1, r.steps):
        pos = F(t-r.steps, n)
        i = math.floor(pos)
        q = Q*ramp(t*r.dt, 56)
        for dx, w in placement(pos-i, m):
            r.source[t, add(CENTER, (i+dx, 0, 0))] = q*w
    for d in RANGE:
        r.sense(r.steps, sensor(n, d))
    require(r.margin() > 0, "reflection")
    return r


def file(folder, n, m):
    return folder/f"move{n}_order{m}.bin"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--binary")
    args = parser.parse_args()
    for n, m in JOBS:
        k = root(n)
        gain = 1/(2*(1-math.cos(2*k)))
        require(0 < gain <= .5, "positive filter")
        r = build(n, m)
        print(n, m, "k", k, "weight", gain, "margin", r.margin(), "reads", len(r.reads), flush=True)
        if args.binary:
            r.run(args.binary, out=file(args.folder, n, m))
