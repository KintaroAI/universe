"""Generate sparse count sources and read requests, with no exterior field data."""

import array
from collections import defaultdict
from dataclasses import dataclass, field
from fractions import Fraction as F
from itertools import permutations, product
import math
from pathlib import Path
import subprocess


ZERO = (0, 0, 0)
Q = 1/64


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def links(stencil):
    require(stencil in (7, 19), "stencil")
    return [(e, F(1) if stencil == 7 else F(1, 3*sum(map(abs, e))))
            for e in product((-1, 0, 1), repeat=3)
            if 1 <= sum(map(abs, e)) <= (1 if stencil == 7 else 2)]


def ramp(t, rise):
    if t <= 0:
        return 0.0
    if t >= rise:
        return 1.0
    # Integral of a symmetric eighth-order bump, normalized to unit step.
    x = t/rise
    return math.fsum(math.comb(17, i)*x**i*(1-x)**(17-i) for i in range(9, 18))


def cloud(stencil, kind):
    """Pairs (arrival time, displacement) with rational terminal weights."""
    if kind == "point":
        return {(0, ZERO): F(1)}
    if kind in ("axes", "round"):
        out = {}
        for e, copies in [((3, 0, 0), 52), ((2, 2, 1), 27)]:
            if copies == 27 and kind == "axes":
                continue
            for p in permutations(e):
                for sign in product((-1, 1), repeat=3):
                    target = tuple(x*y for x, y in zip(p, sign))
                    out[(5, target)] = F(1, 6) if kind == "axes" else F(copies, 960)
        require(sum(out.values()) == 1, "orbit")
        return out
    require(kind in ("walk", "preview"), "cloud")
    choices = links(stencil)
    total = sum(w for _, w in choices)
    current = {ZERO: F(1)}
    end = defaultdict(F)
    for step in range(1, 4):
        nxt = defaultdict(F)
        for site, share in current.items():
            for offset, w in choices:
                at = add(site, offset)
                mass = share*w/total
                if kind == "preview":
                    # Intentional violation. Cancel only attempted +x motions.
                    end[0 if offset[0] > 0 else 2, site if offset[0] > 0 else at] += mass
                elif step == 3 or (step == 1 and at[0] > 0) or (step == 2 and at[1] < 0):
                    end[2*step, at] += mass
                else:
                    nxt[at] += mass
        current = nxt
    require(not current and sum(end.values()) == 1, "mark loss")
    return dict(end)


def order(event):
    t, (x, y, z) = event
    return t, z, y, x


@dataclass
class Run:
    wall: int
    steps: int
    stencil: int
    dt: float = .5
    speed: float = 1.
    gamma: float = 0.
    source: dict = field(default_factory=lambda: defaultdict(float))
    reads: set = field(default_factory=set)

    def emit(self, kind, pos=ZERO, strength=1., rise=48., switch=None):
        pieces = cloud(self.stencil, kind)
        for wait in sorted({delay for delay, _ in pieces}):
            hits = [(add(pos, offset), strength*float(w)*Q)
                    for (delay, offset), w in pieces.items() if delay == wait]
            for t in range(self.steps):
                time = self.dt*t-wait
                scale = ramp(time, rise)-(0 if switch is None else ramp(time-switch, rise))
                if scale:
                    for place, rate in hits:
                        self.source[t, place] += scale*rate

    def sense(self, t, site):
        self.reads.add((t, site))
        for e, _ in links(self.stencil):
            self.reads.add((t, add(site, e)))

    def margin(self):
        a = max((max(map(abs, p)) for _, p in self.source), default=0)
        b = max(max(map(abs, p)) for _, p in self.reads)
        return 2*self.wall - a - b - self.steps

    def encode(self):
        rows = [" ".join(map(str, (self.wall, self.steps, self.stencil, self.dt,
                                   self.speed, self.gamma, len(self.source), len(self.reads))))]
        for t, p in sorted(self.source, key=order):
            rows.append(f"{t} {p[0]} {p[1]} {p[2]} {self.source[t, p]:.17g}")
        for t, (x, y, z) in sorted(self.reads, key=order):
            rows.append(f"{t} {x} {y} {z}")
        return ("\n".join(rows)+"\n").encode("ascii")

    def decode(self, raw):
        values = array.array("d")
        values.frombytes(raw)
        require(len(values) == len(self.reads) and all(map(math.isfinite, values)), "rows")
        return dict(zip(sorted(self.reads, key=order), values))

    def run(self, exe, out=None, isolated=True):
        if isolated:
            require(self.margin() > 0, "wall may influence data")
        result = subprocess.run([str(Path(exe).resolve())], input=self.encode(), check=True,
                                stdout=subprocess.PIPE)
        data = self.decode(result.stdout)
        if out is not None:
            with Path(out).open("xb") as dest:
                dest.write(result.stdout)
        return data

    def current(self, samples, t, site):
        return tuple(math.fsum(xyz[i]*float(a)*(samples[t, add(site, xyz)]-samples[t, site])
                               for xyz, a in links(self.stencil) if xyz[i])/2
                     for i in range(3))
