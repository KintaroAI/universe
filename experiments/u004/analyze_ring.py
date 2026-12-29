"""Analyze terminal-vertex histories from U-004c.01."""

import argparse
import math
from pathlib import Path

import numpy as np

from lattice_reference import Reference
from ring_field import CASES, ROUNDS, build, jobs, meters
from wave_cases import Q, add, links, require

CAL = .00124339240469
AREA = 4*math.pi
norm = np.linalg.norm


def smooth(N):
    a = np.sin(np.pi*np.arange(N)/N)**8
    return a/a.sum()


def references(stencil):
    return [Reference(stencil, n) for n in [96, 128]]


def analyze(item, refs, verbose=False):
    name, kind, s, path = item
    run, counts = build(name, kind, s, path.parent)
    data = run.decode(path.read_bytes())
    coords = list(counts)
    w = np.array([counts[p] for p in coords])/sum(counts.values())
    origin = w@np.asarray(coords)
    total = Q*sum(counts.values())/(4*ROUNDS)
    require(total == len(CASES[name][0])*Q/4, "rate")
    times = np.arange(run.steps-191, run.steps+1)
    weight, short = smooth(192), smooth(128)
    exp1 = np.exp(-1j*times*math.pi/2)
    rows = []
    for site in meters():
        target = np.asarray(site)-origin
        r = norm(target)
        e = target/r
        P0 = total/(AREA*r)
        C0 = P0/r
        phi = np.array([data[t, site] for t in times])/P0
        curr = np.zeros((len(times), 3))
        for delta, strength in links(s):
            off = add(site, delta)
            obs = [data[t, off]-data[t, site] for t in times]
            curr += np.outer(obs, delta)*(float(strength)/(2*C0))
        mean = weight@curr
        harmonic = 2*abs((weight*exp1)@phi)
        variation = np.sqrt(np.sum(weight[:, None]*(curr-mean)**2))
        truth = []
        for ref in refs:
            gt = np.array([ref.current(tuple(int(x) for x in np.asarray(site)-p))
                           for p in coords], dtype=float)
            truth.append(w@gt*total/C0)
        err = norm(mean-truth[1])
        ab = norm(truth[0]-truth[1])
        point = norm(mean/(CAL*AREA/Q)+e)
        shorter = norm(short@curr[-128:]-mean)
        phase = abs(2*abs((short*exp1[-128:])@phi[-128:])-harmonic)
        if verbose:
            print(site, r, err, point, harmonic, variation, ab, shorter, phase)
        rows.append((r, err, point, harmonic, variation, ab, shorter, phase))
    return np.array(rows)


def evaluate(root):
    bank = {s: references(s) for s in (7, 19)}
    checks = []
    for job in jobs(CASES, root):
        name, kind, stencil, path = job
        data = analyze(job, bank[stencil])
        far = data[data[:, 0] >= 16]
        close = data[data[:, 0] < 16]
        err, ref, win, phase = np.max(data[:, [1, 5, 6, 7]], axis=0)
        point, harmonic, noise = np.max(far[:, 2:5], axis=0)
        expected = kind == "folded" and stencil == 7
        hit = harmonic > .01 if expected else harmonic < .001
        tests = (err < .003, point < .025, hit)
        checks.extend(tests)
        print(path.stem, "far", len(far), *[bool(x) for x in tests],
              "mean, far point, far harmonic, far rms, quadrature, window, phase, near point",
              *(f"{x:.6g}" for x in [err, point, harmonic, noise, ref, win,
                                      phase, max(close[:, 2])]), flush=True)
    print("decisions", len(checks), "misses", len(checks)-sum(checks))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    evaluate(parser.parse_args().out)
