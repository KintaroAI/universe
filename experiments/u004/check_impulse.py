"""Direct integer controls for U-004c.02. No numerical library or field files."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product

from impulse import kernel


def neighbors(x):
    a, b, c = x
    yield from ((a+1, b, c), (a-1, b, c), (a, b+1, c), (a, b-1, c),
                (a, b, c+1), (a, b, c-1))


def integer_check(steps):
    previous, current = {}, {(0, 0, 0): 1}
    sites = [(i, j, k) for i in range(steps+2)
             for j in range(i+1) for k in range(j+1) if i+j+k <= steps+1]
    targets = {p: list(kernel(p, steps)) for p in sites}
    for n in range(steps):
        for p in sites:
            if targets[p][n] != current.get(p, 0):
                raise AssertionError((p, n))
        out = defaultdict(int)
        for x, value in previous.items():
            out[x] -= 16*value
        for x, value in current.items():
            out[x] += 2*value
            for y in neighbors(x):
                out[y] += value
        previous, current = current, out
    print("integer impulse checks", len(sites)*steps, "sites", len(sites))


def local_work(steps):
    # Direct half-step wave evolution, exact dyadic field values.
    old, now = {}, {}
    tau = F(1, 2)
    work = 0
    sources = [{(0, 0, 0): 2, (-1, 0, 1): 3}, {}, {(3, 2, -1): 1}, {}]
    for n in range(steps):
        source = sources[n % 4]
        def lap(site):
            return sum(now.get(p, 0) for p in neighbors(site))-6*now.get(site, 0)
        scan = set(now) | set(old) | set(source)
        for p in now:
            scan.update(neighbors(p))
        new = {p: 2*now.get(p, 0)-old.get(p, 0)+tau**2*(lap(p)+source.get(p, 0))
               for p in scan}
        work += sum((new[p]-old.get(p, 0))*q for p, q in source.items())*F(1, 2)
        kinetic = sum((new[p]-now.get(p, 0))**2 for p in scan)/(2*tau**2)
        spatial = -sum(new[p]*lap(p) for p in scan)*F(1, 2)
        if work != kinetic+spatial or work < 0:
            raise AssertionError((n, work, kinetic+spatial))
        old, now = now, new
    print("direct work checks", steps)


if __name__ == "__main__":
    integer_check(22)
    local_work(11)
