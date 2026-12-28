"""Audit full graph arrivals, matched post-arrival schedules and U-001f.02 outcomes."""
import csv
from itertools import product
from pathlib import Path
import sys

import numpy as np

from analyze_scale import MARKS, SIZES, dimension, initial_geometry, longest, mean_se, raw, read_trial


def initial_matrix(path, edges, seed):
    d = np.loadtxt(path/"initial.csv", delimiter=",", dtype=np.int64)
    assert d.shape == (MARKS, MARKS)
    assert np.array_equal(d, d.T) and (d == 1).sum() == 2*edges
    # Recover adjacency and check by Floyd-Warshall, independently of the BFS.
    check = np.where(d == 1, 1, MARKS)
    np.fill_diagonal(check, 0)
    for k in range(MARKS):
        check = np.minimum(check, check[:, [k]] + check[[k], :])
    assert np.array_equal(d, check) and d.max() < MARKS
    i, j = np.triu_indices(MARKS, k=1)
    if seed is not None:
        assert np.array_equal(d[i, j], seed[0])
    return d[i, j], i, j, np.floor(np.log2(d[i, j])).astype(int), None, None


def analyze(folder, first):
    matched, ratios = {}, {}
    seeds = {s: initial_geometry(s) for s in ("path", "tree")}
    with (folder/"metrics.csv").open("w") as out, (folder/"dimension.csv").open("w") as dims, \
            (folder/"arrivals.csv").open("w") as attempts:
        mw, dw, aw = csv.writer(out), csv.writer(dims), csv.writer(attempts)
        mw.writerow("start p size metric trials mean se".split())
        dw.writerow("start p size r filter count fraction q1 median q3 near3 trials mean_median se pass".split())
        aw.writerow("start p id reached sites edges attempts returns".split())
        print("start p   hit    t      d0    R    SE   gain   SE   b    current   qualifying lengths   growth")
        for shape, p in product(("one", "pair", "bare", "path", "tree"), (80, 95)):
            group, volumes, ids, times = [], [], [], []
            for i in range(first, first+32):
                path = folder / f"{shape}-{p}-{i}"
                sites, edges, time, returns = raw(path, "arrival")
                aw.writerow([shape, p, i, int(sites == MARKS), sites, edges, time, returns])
                assert time <= 512 and (shape not in seeds or time == 0)
                if sites != MARKS:
                    assert (shape == "bare" and sites == 1) or time == 512
                    continue
                geometry = initial_matrix(path, edges, seeds.get(shape))
                stats, balls = read_trial(path, geometry)
                steps = stats["steps"]
                assert np.array_equal(matched.setdefault((p, i), steps), steps)
                stats["d0"] = np.full(len(SIZES), geometry[0].mean())
                stats["b0"] = np.full(len(SIZES), (edges-MARKS+1)/MARKS)
                stats["gain"] = np.diff(stats["R"], prepend=1.)
                group.append(stats)
                volumes.append(balls)
                ids.append(i)
                times.append(time)
            if len(group) < 2:
                raise ValueError(f"Insufficient successful starts: {shape} {p}")
            ratios[shape, p] = dict(zip(ids, [v["R"][-1] for v in group]))
            results, lengths = {}, []
            for j, n in enumerate(SIZES):
                passed = dimension(np.stack([b[j] for b in volumes]), n, (shape, p), dw)
                lengths.append(longest(passed))
                for metric in ["R", "gain", "b", "b0", "d0", "current_distance", "degree_max",
                               "steps", "coincident", "bin1", "fallback"]:
                    results[metric] = mean_se([v[metric][j] for v in group])
                    mw.writerow([shape, p, n, metric, len(group), *results[metric]])
            growth = all(results[k][0]-3*results[k][1] > threshold
                         for k, threshold in (("R", 1), ("gain", 0), ("b", .05)))
            print(f"{shape:5} {p} {len(group):2} {np.mean(times):6.1f}",
                  " ".join(f"{x:6.3f}" for x in (results["d0"][0], *results["R"], *results["gain"],
                                               results["b"][0], results["current_distance"][0])),
                  lengths, growth)
        for p in (80, 95):
            one, pair = ratios["one", p], ratios["pair", p]
            ids = sorted(set(one) & set(pair))
            difference, se = mean_se([one[i]-pair[i] for i in ids])
            print(f"one - pair at {p}%: {difference:.4f} SE {se:.4f}, n={len(ids)}, "
                  f"flag={abs(difference)>4*se}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Validation requires running without -O")
    analyze(Path(sys.argv[1]), int(sys.argv[2]))
