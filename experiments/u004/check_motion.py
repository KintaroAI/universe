"""U-004a.08. Timing control and deposition checks on a small grid."""

import argparse
import array
from fractions import Fraction as F
from functools import lru_cache
import math
from pathlib import Path

from run_motion import Path as Route, cardinal, history, stencil
from wave_cases import require


@lru_cache(None)
def recursive(t, n=8):
    # Causal support [0,n] here.
    if n == 1:
        return F(int(0 <= t < 1))
    if t <= 0 or t >= n:
        return F(0)
    return (t*recursive(t, n-1)+(n-t)*recursive(t-1, n-1))/(n-1)


def polynomial():
    maxerr = 0.
    for phase in range(-96, 97):
        p = F(phase, 64)
        row = stencil(float(p), False)
        for i, y in row:
            require(y > 0, "negative")
            maxerr = max(maxerr, abs(y-float(recursive(i-p+4))))
        for k, target in enumerate([1., 0., 2/3]):
            u = math.fsum(w*(i-float(p))**k for i, w in row)
            maxerr = max(maxerr, abs(u-target))
    require(maxerr < 1e-12 and cardinal(4.) == 0., "profile")
    print(f"subcell checks 193 max {maxerr:.3g}")


def reflect(p):
    return -p[0], p[1], p[2]


def timing(binary, out):
    path = Route(96, 144, .125, (1, -2, 3), 20, 1/64)
    snapshots = range(145)
    offsets = [(8, 0, 0), (0, 16, 0), (-12, 12, 6)]
    fwd = history(path, "smooth", offsets, snapshots)
    plus = fwd.run(binary)
    mirror = Route(96, 144, -.125, reflect(path.center), 20, 1/64)
    reverse = history(mirror, "smooth", list(map(reflect, offsets)), snapshots)
    neg = reverse.run(binary)
    require(len(plus) == len(neg), "samples")
    delta = max(abs(v-neg[t, reflect(x)]) for (t, x), v in plus.items())
    require(delta < 1e-14 and max(plus.values()) > 0, "symmetry")
    walk = history(path, "carry", offsets, snapshots)
    shifted = walk.run(binary)
    require(shifted != plus, "displaced mark")
    print("timing samples", len(plus)*3, "reflection", delta,
          "margins", fwd.margin(), reverse.margin(), walk.margin())
    if out:
        with Path(out).open("xb") as dest:
            for d in (plus, neg, shifted):
                dest.write(array.array("d", d.values()).tobytes())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary")
    parser.add_argument("--out")
    args = parser.parse_args()
    polynomial()
    timing(args.binary, args.out)
