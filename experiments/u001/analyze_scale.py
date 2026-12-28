"""Audit U-001e graphs and apply the separate growth and dimension tests."""

import argparse
import csv
from itertools import product
from pathlib import Path

import numpy as np

SIZES = 4 ** np.arange(6, 11)
RADII = 2 ** np.arange(12)
MARKS = 127
PROBES = 256


def mean_se(values):
    x = np.asarray(values)
    return x.mean(), x.std(ddof=1) / np.sqrt(len(x))


def initial_geometry(shape):
    """Independent seed all-pairs distances and the two reflection halves."""
    verts = np.arange(MARKS)
    distance = np.full((MARKS, MARKS), MARKS)
    distance[verts, verts] = 0
    parent = (verts[1:] - 1) // (1 if shape == "path" else 2)
    distance[verts[1:], parent] = distance[parent, verts[1:]] = 1
    for k in verts:
        distance = np.minimum(distance, distance[:, k, None] + distance[None, k, :])
    center = MARKS // 2 if shape == "path" else 0
    left, right = np.flatnonzero(distance[center] == 1)
    halves = np.sign(distance[right] - distance[left])
    assert abs(halves).sum() == MARKS - 1 and not halves.sum()
    i, j = np.triu_indices(MARKS, k=1)
    bins = np.floor(np.log2(distance[i, j])).astype(int)
    return distance[i, j], i, j, bins, center, halves


def raw(folder, name):
    return np.loadtxt(folder / f"{name}.csv", delimiter=",", skiprows=1, dtype=np.int64)


def read_trial(folder, geometry):
    steps = raw(folder, "stats")
    assert np.array_equal(steps[:, 0], SIZES), f"Incomplete trial at {folder}"
    assert np.all(2 * steps[:, 3] - steps[:, 1] + MARKS == SIZES)
    assert np.all(steps[:, 2] >= SIZES-1)
    assert np.all(np.diff(steps[:, 1]) > 0)
    marks = raw(folder, "markers").reshape(len(SIZES), MARKS, MARKS+3)
    assert np.all(marks[:, :, 0] == SIZES[:, None]) and np.all(marks[:, :, 1] == np.arange(MARKS))
    sites, dist = marks[:, :, 2], marks[:, :, 3:]
    assert np.all(dist == dist.transpose(0, 2, 1)) and dist.min() == 0
    assert np.all((dist == 0) == (sites[:, :, None] == sites[:, None, :]))
    start, i, j, bins, center, halves = geometry
    pairs = dist[:, i, j]
    metrics = dict(R=pairs.sum(axis=1)/start.sum(), b=(steps[:, 2]+1)/SIZES-1,
                   coincident=(pairs == 0).mean(axis=1), fallback=steps[:, 4]/steps[:, 3],
                   degree_max=steps[:, 5], steps=steps[:, 1])
    if center is not None:
        central = dist[:, center]
        metrics["reflection"] = (central @ halves)/central.sum(axis=1)
    for k in range(bins.max()+1):
        selected = bins == k
        metrics[f"bin{1<<k}"] = pairs[:, selected].sum(axis=1) / start[selected].sum()

    balls = raw(folder, "balls").reshape(len(SIZES), PROBES, 5 + len(RADII) + 1)
    assert np.all(balls[:, :, 0] == SIZES[:, None])
    assert all(len(np.unique(row)) == PROBES for row in balls[:, :, 1])
    volume, ecc = balls[:, :, 5:], balls[:, :, 3]
    assert np.all(volume[:, :, 0] == balls[:, :, 2] + 1)
    assert np.all(np.diff(volume, axis=2) >= 0) and np.all(volume <= SIZES[:, None, None])
    assert np.all((volume[:, :, 1:] == SIZES[:, None, None]) == (ecc[:, :, None] <= 2*RADII))
    metrics["current_distance"] = balls[:, :, 4].mean(axis=1)/(PROBES-1)
    assert all(np.isfinite(v).all() for v in metrics.values())
    return metrics, volume


def dimension(volume, n, key, writer):
    """Keep ordinary unsaturated and stricter interior estimates."""
    valid = set()
    for k, r in enumerate(RADII):
        a, b = volume[:, :, k], volume[:, :, k+1]
        values = np.log2(b / a)
        for label, usable in [("unsaturated", b < n), ("interior", b <= n//4)]:
            x = values[usable]
            count = len(x)
            fraction = usable.mean()
            if count:
                q1, med, q3 = np.quantile(x, [.25, .50, .75])
                near = ((x >= 2.5) & (x <= 3.5)).mean()
            else:
                q1 = med = q3 = near = float("nan")
            medians = [np.median(row[mask]) for row, mask in zip(values, usable) if mask.any()]
            avg, se = mean_se(medians) if len(medians) > 1 else (float("nan"), float("nan"))
            passed = fraction >= .90 and 2.8 <= med <= 3.2 and near >= .75
            if label == "interior" and passed:
                valid.add(int(r))
            writer.writerow([*key, n, r, label, count, fraction, q1, med, q3, near,
                             len(medians), avg, se, int(passed)])
    return valid


def longest(radii):
    best = run = 0
    for r in RADII:
        run = run+1 if r in radii else 0
        best = max(best, run)
    return best


def analyze(folder, first, count, probabilities=(80, 95)):
    with (folder/"metrics.csv").open("w") as metrics, (folder/"dimension.csv").open("w") as dims, \
            (folder/"trials.csv").open("w") as trials:
        mw, dw, tw = csv.writer(metrics), csv.writer(dims), csv.writer(trials)
        mw.writerow("shape p size metric mean se median".split())
        dw.writerow("shape p size r filter count fraction q1 median q3 near3 trials mean_median se pass".split())
        tw.writerow("shape p id size metric value".split())
        joint = {(p, n): set(RADII) for p, n in product(probabilities, SIZES)}
        print("seed    p      R   SE      gain   SE      b   adjacent   far   error%   signed   SE   median|bias|  growth scale")
        for shape, p in product(("path", "tree"), probabilities):
            geometry = initial_geometry(shape)
            key = (shape, p)
            ids = range(first, first+count)
            rows, balls = zip(*(read_trial(folder / f"{shape}-{p}-{i}", geometry) for i in ids))
            group = {k: np.array([m[k] for m in rows]) for k in rows[0]}
            group["abs_reflection"] = abs(group["reflection"])
            group["gain"] = np.diff(group["R"], axis=1, prepend=1.)
            far = group[f"bin{1<<geometry[3].max()}"]
            errors = {f"error{k[3:]}": v/far - 1 for k, v in group.items()
                      if k.startswith("bin") and v is not far}
            group.update(errors)
            for j, n in enumerate(SIZES):
                joint[p, n] &= dimension(np.stack([b[j] for b in balls]), n, key, dw)
                for k, arr in group.items():
                    values = arr[:, j]
                    mw.writerow([*key, n, k, *mean_se(values), np.median(values)])
                    tw.writerows([*key, i, n, k, v] for i, v in zip(ids, values))

            def at_end(metric):
                return mean_se(group[metric][:, -1])

            growth = all(avg - 3*se > floor for k, floor in (("R", 1), ("b", .05), ("gain", 0))
                         for avg, se in [at_end(k)])
            scale = all(abs(avg) + 3*se < .1 for k in errors for avg, se in [at_end(k)])
            bias, se = at_end("reflection")
            print(f"{shape:5} {p:3}", " ".join(f"{x:7.3f}" for x in
                   (*at_end("R"), *at_end("gain"), at_end("b")[0], at_end("bin1")[0],
                    far[:, -1].mean(), 100*at_end("error1")[0], bias, se,
                    np.median(group["abs_reflection"][:, -1]))), growth, scale)
            if abs(bias) > 4*se:
                print("Investigate reflection imbalance", key)
        for p in probabilities:
            runs = [longest(joint[p, n]) for n in SIZES]
            print(f"p={p}: longest common dimension runs {runs}, pass =",
                  runs[-1] >= 3 and runs[-1] > runs[0])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("first", type=int)
    parser.add_argument("--count", type=int, default=32)
    args = parser.parse_args()
    if not __debug__:
        parser.error("Validation requires running without -O")
    analyze(args.folder, args.first, args.count)
