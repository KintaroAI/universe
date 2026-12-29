"""U-003b.05. Positive terminal clouds in an undamped exterior."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"u004"))
from wave_cases import ZERO, add, cloud, links, require


AXES = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
ROTATED = ((F(2, 3), F(2, 3), F(1, 3)), (F(2, 3), F(-1, 3), F(-2, 3)),
           (F(-1, 3), F(2, 3), F(-2, 3)))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def opposite(x):
    return tuple(-v for v in x)


def frame_moments(dist, frame):
    for i, n in enumerate(frame):
        for k, m in enumerate(frame):
            require(dot(n, m) == int(i == k), "orthonormal")
    average = lambda f: sum(w*f(t, x) for (t, x), w in dist.items())
    t0 = average(lambda t, x: t)
    t2 = average(lambda t, x: (t-t0)**2)
    r2 = average(lambda t, x: dot(x, x))
    moments = []
    for u in frame:
        for n in (u, opposite(u)):
            samples = [(t-dot(x, n), w) for (t, x), w in dist.items()]
            mean = sum(z*w for z, w in samples)
            var = sum((z-mean)**2*w for z, w in samples)
            moments.append((mean, var))
    total = sum((mean-t0)**2+var for mean, var in moments)
    require(total == 6*t2+2*r2, "common origin")
    return moments


def ledger(stencil, fixed):
    """Enumerate the continuing distribution and its occupation dipole."""
    directions = links(stencil)
    norm = sum(w for e, w in directions)
    v = sum(w*e[0]**2 for e, w in directions)/norm
    frontier = {ZERO: F(1)}
    loss = defaultdict(F)
    dipole = [0, 0, 0]
    for k in range(1, 4):
        nxt = defaultdict(F)
        for x, p in frontier.items():
            for i in range(3):
                dipole[i] += p*x[i]
            for e, w in directions:
                y = add(x, e)
                stop = k == 3 or (not fixed and ((k == 1 and y[0] > 0)
                                                 or (k == 2 and y[1] < 0)))
                if stop:
                    loss[2*k, y] += p*w/norm
                else:
                    nxt[y] += p*w/norm
        frontier = nxt
    require(not frontier and sum(loss.values()) == 1, "complete")
    return loss, dipole, v


def check(stencil):
    cases = {"point": cloud(stencil, "point"), "preview": cloud(stencil, "preview")}
    for key, fixed in (("fixed", True), ("walk", False)):
        dist, dipole, v = ledger(stencil, fixed)
        if not fixed:
            require(dist == cloud(stencil, "walk"), "same launch")
        t0 = sum(t*w for (t, _), w in dist.items())
        t2 = sum((t-t0)**2*w for (t, _), w in dist.items())
        for frame in (AXES, ROTATED):
            result = frame_moments(dist, frame)
            for n, (mean, var) in zip([p for u in frame for p in (u, opposite(u))], result):
                require(mean == t0, "common mean")
                require(var == t2 + v*t0/2 - 4*dot(dipole, n), "variance")
        print(stencil, key, "dipole", *(str(x) for x in dipole))
        cases[key] = dist
    mirror = defaultdict(F)
    for (t, x), w in cases["walk"].items():
        mirror[t, x] += w/2
        mirror[t, opposite(x)] += w/2
    cases["symmetric"] = mirror
    # All readings along +x arrive at time 2 despite different T and X.
    cases["two"] = {(1, (-1, 0, 0)): F(1, 2), (3, (1, 0, 0)): F(1, 2)}
    for name, dist in cases.items():
        times = [pair for frame in (AXES, ROTATED) for pair in frame_moments(dist, frame)]
        means, variances = zip(*times)
        require((len(set(means)) != 1) == (name == "preview"), "first moment")
        require((len(set(variances)) == 1) == (name in ("fixed", "symmetric", "point")),
                "second moment")
        require((sum(variances) == 0) == (name == "point"), "positive")
        if name == "two":
            require(times[0] == (2, 0) and times[1][1] == 4, "single direction")
        print(stencil, name, "mean", str(means[0]), "variances", *map(str, variances[:6]))
        if name == "walk":
            # Unit area of the ramp difference. Average over both frames.
            for R, L in ((48, 68), (72, 88)):
                base = F(R*R, 4*19) + F(L*L, 12)
                print("  input variance", float(base),
                      "axis mean increase", float(sum(variances)/len(variances)/base))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    rules = (7, 19) if parser.parse_args().mode == "reserve" else (7,)
    for rule in rules:
        check(rule)
    print("clouds", 6*len(rules), "directions", 72*len(rules))
