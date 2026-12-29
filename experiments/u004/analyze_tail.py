"""U-004c.02. Forecast at fixed offsets using the unbounded impulse response."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from pathlib import Path

import numpy as np

from analyze_ring import AREA, norm, smooth
from impulse import samples
from ring_field import CASES, Q, build, jobs, require

SITES = {"square": [(24, 24, 24)], "hex": [(40, 0, 0), (12, 12, 12)]}
LENGTHS = (384, 768, 1536, 3072, 6144)


def offset(a, b):
    return tuple(sorted(abs(x-y) for x, y in zip(a, b)))


def repeating(run):
    base = [{x: v for (t, x), v in run.source.items() if t == u} for u in range(4)]
    require(not base[1] and not base[3], "odd input")
    require({(t, x): v for t in range(run.steps)
             for x, v in base[t % 4].items()} == dict(run.source), "period four")
    return base[0], base[2]


def field(history, site, bank):
    # Each lane repeats after four time steps.
    steps = len(next(iter(bank.values())))
    force = np.zeros(steps)
    for shift, row in zip([0, 2], history):
        for address, strength in row.items():
            force[shift:] += .25*strength*bank[offset(address, site)][:steps-shift]
    out = np.zeros(steps+1)
    out[1:] = np.cumsum(force.reshape(-1, 4), axis=0).ravel()
    return out


def energy(history, bank):
    steps = len(next(iter(bank.values())))
    work = np.zeros(steps)
    for shift, row in zip([0, 2], history):
        n = np.arange(shift, steps, 4)
        for site, strength in row.items():
            p = field(history, site, bank)
            work[n] += strength*(p[n+1]-p[np.maximum(n-1, 0)])/2
    return np.cumsum(work)


def analyze(root, processes):
    live, offsets = [], set()
    for name, kind, stencil, path in jobs(CASES, root):
        if stencil != 7:
            continue
        run, counts = build(name, kind, 7, root)
        history = repeating(run)
        origin = np.average(list(counts), weights=list(counts.values()), axis=0)
        for x in counts:
            for site in [*SITES[name], *counts]:
                offsets.add(offset(x, site))
        live.append((name, kind, path, run, history, origin))
    order = sorted(offsets)
    print("offsets", len(order), flush=True)
    with ProcessPoolExecutor(max_workers=processes) as pool:
        bank = dict(zip(order, map(np.array, pool.map(
            partial(samples, count=LENGTHS[-1]), order))))
    for name, kind, path, run, history, origin in live:
        q = len(CASES[name][0])*Q/4
        data = run.decode(path.read_bytes())
        for site in SITES[name]:
            p = field(history, site, bank)
            scale = q/(AREA*norm(np.array(site)-origin))
            err = max(abs(data[n, site]-p[n]) for n in range(193, 385))/scale
            require(err < 1e-10, ("field", site, err))
            harmonic = []
            for length in LENGTHS:
                n = np.arange(length//2+1, length+1)
                weights = smooth(len(n))*np.array([1., -1j, -1., 1j])[n % 4]
                harmonic.append(2*abs(weights@p[n])/scale)
            print(name, kind, site, f"check={err:.3g}", *(f"{x:.7g}" for x in harmonic))
        val = energy(history, bank)/q**2
        require(np.min(val) >= -1e-12, "negative energy")
        print("energy/Qtot²", *(f"{val[n-1]:.9g}" for n in LENGTHS),
              "ratio", f"{val[-1]/val[len(val)//2-1]:.7g}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--processes", type=int, default=6)
    args = parser.parse_args()
    analyze(args.root, args.processes)
