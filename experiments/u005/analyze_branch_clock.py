"""Audit U-005a.13 and score each forecast on each independent graph."""
from collections import defaultdict
import csv
from pathlib import Path
import sys

import numpy as np


def read(path, arm, sizes):
    assert (path/"done").is_dir()
    n, t, s, c, redraws = map(int, (path/(arm+"-stop.txt")).read_text().split())
    if n != sizes[-1]:
        raise ValueError(f"Incomplete {path}/{arm} size {n} at {t}")
    assert 1+s-c == n and t >= s+c and t <= 8*n
    assert (arm == "uniform" and t == s+c) or redraws == 0
    meta = np.loadtxt(path/(arm+".csv"), skiprows=1, delimiter=",")
    clocks = np.loadtxt(path/(arm+"-clocks.csv"), skiprows=1, delimiter=",")
    clocks = clocks.reshape(len(sizes), 256, 3, 6)
    assert np.array_equal(meta[:, 0], sizes)
    assert meta[-1, 1] == t and meta[-1, 2] == s+c
    assert np.all(meta[:, 3] >= sizes-1) and np.all(meta[:, 4] > 0)
    assert np.all(meta[:, 5:] == meta[0, 5:])
    assert np.all(clocks[:, :, :, 0] == sizes[:, None, None])
    assert np.all(clocks[:, :, :, 1] == np.arange(256)[:, None])
    assert np.all(clocks[:, :, :, 2] == np.arange(3))
    values = clocks[:, :, :, 3:]
    assert np.all(values[0] == 0) and np.all(np.diff(values, axis=0) >= 0)
    assert np.all(values[:, :, :, 1:] <= values[:, :, :, :1])
    if arm != "uniform":
        assert np.all(values == values[:, :, :, :1])

    B, C, G = meta[0, 5:]
    P = 2*sizes[0]/(B-C)
    ratio = meta[:, 4]/meta[0, 4]
    results = {"R": ratio, "G": G*np.ones_like(ratio), "P": P*np.ones_like(ratio)}
    for j, key in enumerate(("K", "X", "W")):
        readings = values[:, :, :, j]
        results[key] = readings[:, :, 0].mean(axis=1)
        results["delta_"+key] = readings[:, :, 2].mean(axis=1)-readings[:, :, 1].mean(axis=1)
        results["zero_"+key] = (readings[:, :, 0] == 0).mean(axis=1)
        results["increment_"+key] = np.diff(results[key], prepend=0)
    results["predicted"] = P*np.log(sizes/sizes[0])
    results["tick_error"] = results["predicted"]-results["X"]
    for key in ("K", "X", "W", "predicted"):
        error = np.exp(G*results[key])/ratio-1
        results["error_"+key] = error
        results["abs_"+key] = np.abs(error)
    return results, np.array([t, s+c, redraws])


def analyze(folder, first, count, power):
    sizes = 2**np.arange(14, power+1, 2)
    with (folder/"metrics.csv").open("w") as f, (folder/"trials.csv").open("w") as t:
        mw, tw = csv.writer(f), csv.writer(t)
        mw.writerow("arm metric size mean se median min max".split())
        tw.writerow("arm id metric size value".split())
        for arm in ("inverse", "matched", "uniform"):
            rows = defaultdict(list)
            totals = np.zeros(3, dtype=np.int64)
            for trial in range(first, first+count):
                data, ledger = read(folder/str(trial), arm, sizes)
                totals += ledger
                for k, row in data.items():
                    rows[k].append(row)
                    for n, x in zip(sizes, row):
                        tw.writerow([arm, trial, k, n, x])
            print(arm, "steps/accepted/redraws", *totals)
            avg, se, median = {}, {}, {}
            for k, trials in rows.items():
                x = np.stack(trials)
                assert np.isfinite(x).all()
                avg[k] = x.mean(axis=0)
                se[k] = x.std(axis=0, ddof=1)/np.sqrt(count)
                median[k] = np.median(x, axis=0)
                for j, size in enumerate(sizes):
                    mw.writerow([arm, k, size, avg[k][j], se[k][j], median[k][j],
                                 x[:, j].min(), x[:, j].max()])
            for k in ("delta_K", "delta_X", "delta_W", "zero_X"):
                d, e = avg[k][-1], se[k][-1]
                if k == "zero_X":
                    print(k, d, e, "above third", d-3*e > 1/3)
                else:
                    passed = d > 3*e if arm == "uniform" and k == "delta_K" else abs(d) <= 4*e
                    print(k, d, e, passed)
            tick = (np.abs(avg["tick_error"][1:])+3*se["tick_error"][1:])/avg["X"][1:]
            print("tick screen", tick, (tick < .05).all())
            for key in ("X", "W", "K", "predicted"):
                if arm != "uniform" and key in ("K", "W"):
                    continue
                err = np.abs(avg["error_"+key][1:])+3*se["error_"+key][1:]
                med = median["abs_"+key][1:]
                print(key, "screen", err, "median", med, (err < .05).all() and (med < .1).all())


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    analyze(Path(sys.argv[1]), *map(int, sys.argv[2:]))
