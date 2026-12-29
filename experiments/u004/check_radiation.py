"""U-004a.10. Periodic direct evolution and independent modal energy checks.

The finite torus is a check of the equations only. The strip calculation
uses continuously varying wave numbers on the infinite lattice.
"""

import argparse
import cmath
from fractions import Fraction as F
from itertools import product
import math

from wave_cases import links, require


N, P, H = 8, 1, .25
SIDE = 12
BASE = 2*math.pi/SIDE


def eigen(stencil, k):
    x, y, z = map(math.cos, k)
    if stencil == 7:
        return 2*(3-x-y-z)
    return (6-x-y-z-x*y-y*z-z*x)*(2/3)


def modes(stencil):
    # All Fourier modes of a torus, including homogeneous and oblique modes.
    for l in product(range(SIDE), repeat=3):
        k = tuple(x*BASE for x in l)
        w = 2*math.asin(math.sqrt(H*max(0., eigen(stencil, k)))/2)
        yield k, w


def waves(w, m):
    # Complex geometric sum, including the exactly resonant case.
    w = math.remainder(w, 2*math.pi)
    if abs(w) < 1e-13:
        return complex(m)
    return cmath.exp(.5j*(m-1)*w)*math.sin(m*w/2)/math.sin(w/2)


def forcing(label, n):
    if label == "still":
        return [(0, 0, 0, 1.)]
    if label == "jump":
        return [(n//N, 0, 0, 1.)]
    # A moving, changing finite shape with asymmetric transverse contributions.
    frac = (n % N)/N
    return [(n//N, 0, 0, .75*(1-frac)), (n//N+1, 0, 0, .75*frac),
            (n//N, n % N if n % N < 3 else -1, 1-(n % 2), .25)]


def direct(stencil, label, counts):
    def cell(x, y, z):
        return ((x % SIDE)*SIDE+y % SIDE)*SIDE+z % SIDE

    # Use the actual stencil for the update and a conserved cross-time energy.
    bonds = [(e, float(w)) for e, w in links(stencil)]
    grid = list(product(range(SIDE), repeat=3))
    nbr = [[(cell(x+u, y+v, z+w), c) for (u, v, w), c in bonds] for x, y, z in grid]
    prev, curr = [0.]*len(grid), [0.]*len(grid)
    out = []
    for n in range(N*max(counts)):
        nxt = [2*a-b+H*sum(c*(curr[j]-a) for j, c in row)
               for a, b, row in zip(curr, prev, nbr)]
        for x, y, z, value in forcing(label, n):
            nxt[cell(x, y, z)] += H*value
        prev, curr = curr, nxt
        if n+1 in [N*m for m in counts]:
            energy = math.fsum((a-b)**2 + H/2*sum(
                c*(curr[j]-a)*(prev[j]-b) for j, c in row)
                               for a, b, row in zip(curr, prev, nbr))
            out.append(energy)
    return out


def periodic(stencil, label, counts):
    p = 0 if label == "still" else P
    for t in range((max(counts)-1)*N):
        expected = [(x+p, y, z, q) for x, y, z, q in forcing(label, t)]
        require(forcing(label, t+N) == expected, "phase does not repeat")
    integrated = [[] for _ in counts]
    for (kx, ky, kz), w in modes(stencil):
        amp = sum(q*cmath.exp(1j*(s*w-kx*x-ky*y-kz*z))
                  for s in range(N) for x, y, z, q in forcing(label, s))
        shift = N*w-p*kx
        for m, vals in zip(counts, integrated):
            vals.append(abs(H*amp*waves(shift, m))**2)
    modal = [math.fsum(row)/SIDE**3 for row in integrated]
    real = direct(stencil, label, counts)
    err = max(abs(u-v)/max(1., abs(v)) for u, v in zip(modal, real))
    require(err < 1e-9, "periodic field")
    print("torus", stencil, label, "energy", *[round(x, 6) for x in real], f"max {err:.3g}")


def resonances(stencil):
    kx = 2*math.pi/3
    kz = math.pi/(3 if stencil == 7 else 2)
    w = math.pi/3
    for z in (kz, -kz):
        require(abs(H*eigen(stencil, (kx, 0, z))-4*math.sin(w/2)**2) < 1e-12, "dispersion")
        require(abs(N*w-P*kx-2*math.pi) < 1e-12, "translation")
    require(abs(abs(waves(w, N))-math.sqrt(3)) < 1e-12, "nonzero jump")
    # Check an explicit lower bound strip, approaching the surface from both sides.
    cases = 0
    for m, dx, dy, side in product((1, 8, 91, 1024), (-.01, 0., .01), (-.01, 0., .01),
                                   (-.5, 0., .5)):
        x = kx+dx
        a = (x+2*math.pi+side/m)/N
        slope = 2 if stencil == 7 else 2*(1+math.cos(x)+math.cos(dy))/3
        cosz = 1-(4*math.sin(a/2)**2/H-eigen(stencil, (x, dy, 0)))/slope
        require(abs(cosz) < 1 and abs(waves(a, N)) > .5, "strip")
        for z in (math.acos(cosz), -math.acos(cosz)):
            det = math.sin(a)/(slope*abs(math.sin(z)))
            require(det > .4, "Jacobian")
            require(abs(H*eigen(stencil, (x, dy, z))-4*math.sin(a/2)**2) < 1e-12, "sheet")
            require(abs(H*waves(a, N)*waves(N*a-x, m)) >= H*m/4, "coherence")
            cases += 1
    print("strip", stencil, "two branches", cases)


def neutral(stencil):
    # Prescribe P at phase 3 at an individual site. Apply the wave operator
    # to it to construct compact signed deposits. Its total is exactly zero.
    rows = links(stencil)
    terms = [(t, (0, 0, 0), F(4*c)) for t, c in ((2, 1), (3, -2), (4, 1))]
    terms += [(3, e, -w) for e, w in rows]
    terms.append((3, (0, 0, 0), sum(w for _, w in rows)))
    require(sum(c for _, _, c in terms) == 0, "signed total")
    largest = 0
    for k, w in modes(stencil):
        amp = sum(float(c)*cmath.exp(1j*(t*w-sum(x*y for x, y in zip(k, e))))
                  for t, e, c in terms)
        largest = max(largest, abs(amp))
    require(largest < 1e-11, "signed silent forcing")
    print("neutral", stencil, "max", largest)


def line():
    # Exact Laurent identity (2-X-1/X) A = h(2-X^N-X^-N) - (2-X-1/X).
    for n in range(4, 21):
        weights = {i: F(n-abs(i), 4)-int(i == 0) for i in range(1-n, n)}
        require(min(weights.values()) >= 0 and sum(weights.values()) > 0, "positive line")
        for i in range(-n, n+1):
            observed = 2*weights.get(i, 0)-weights.get(i-1, 0)-weights.get(i+1, 0)
            target = (2*int(i == 0)-int(abs(i) == n))*F(1, 4)
            target -= 2*int(i == 0)-int(abs(i) == 1)
            require(observed == target, "identity")
    print("one-dimensional positive controls 17")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    reserve = parser.parse_args().mode == "reserve"
    for rule in ((7, 19) if reserve else (7,)):
        resonances(rule)
        neutral(rule)
        for shape in (("jump", "still", "varied") if reserve else ("jump",)):
            periodic(rule, shape, (1, 3, 11) if reserve else (1, 3))
    line()
