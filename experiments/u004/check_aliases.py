"""Observe the phase of the current discrepancy with an independent continuous profile."""

import argparse
import math
from pathlib import Path

import numpy as np

from aliases import RANGE, build, file, root, sensor
from motion_benchmark import density, legendre
from wave_cases import Q, require


def residual(folder, n, m):
    r = build(n, m)
    data = r.decode(file(folder, n, m).read_bytes())
    y = [r.current(data, r.steps, sensor(n, d))[0] for d in RANGE]
    # Inward component along the source axis in units of Q/(4 pi).
    measured = np.sign(n)*np.asarray(y)*4*math.pi/Q
    g, w = legendre(12)
    s = np.concatenate([g+i for i in range(m)])
    weights = np.tile(w, m)*density(s, m)
    require(abs(weights.sum()-1) < 1e-12, "profile")
    # On axis the analytic moving field of each contribution is independent of speed.
    x = np.asarray(RANGE)
    target = (x[:, None]+s-m/2)**(-2)@weights
    e = measured-target
    return x, e, target


def score(folder, n, m):
    x0, e, target = residual(folder, n, m)
    k = root(n)
    weight = 1/(2*(1-math.cos(2*k)))
    smoothed = (1-2*weight)*e[2:-2]+weight*(e[4:]+e[:-4])
    x = x0[2:-2]
    a = e[2:-2]*x
    b = smoothed*x
    window = np.hanning(len(x))
    amplitude = lambda p: abs(np.sum((p-p.mean())*window*np.exp(-1j*k*x)))/window.sum()*2
    kgrid = 2*math.pi*np.fft.rfftfreq(8192)
    spectrum = abs(np.fft.rfft((a-a.mean())*window, 8192))
    peak = kgrid[np.argmax(np.where((kgrid >= .5) & (kgrid <= 2.5), spectrum, 0))]
    design = np.column_stack([np.ones_like(x), np.cos(k*x), np.sin(k*x)])
    fitted = design@np.linalg.lstsq(design, a, rcond=None)[0]
    r2 = 1-np.sum((a-fitted)**2)/np.sum((a-a.mean())**2)
    worst = np.max(abs(e[2:-2]/target[2:-2]))
    print(n, m, f"forecast {k:.7f} peak {peak:.7f} projected {r2:.7f} max {worst:.7g} "
          f"amplitude {amplitude(a):.6g} smoothed {amplitude(b):.6g}")
    return peak, worst, amplitude(a), amplitude(b)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    for n in (-8, 10):
        peak, worst, a, b = score(args.folder, n, 8)
        _, wider, high, _ = score(args.folder, n, 12)
        print("ratios", a/b, a/high, worst/wider)
        checks = [abs(peak-root(n)) < .1, a > 5*b, a > 5*high, worst > 2*wider]
        print("peak notch degree maximum", *map(bool, checks))
