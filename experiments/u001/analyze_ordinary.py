"""Test U-001g.13. Uncertainty uses one value per graph, paired by ID."""
from collections import defaultdict
import csv
from pathlib import Path
import sys

import numpy as np

from analyze_balanced_growth import ledger
from analyze_fair import geometry
from analyze_scale import MARKS, dimension, longest, mean_se, raw


def analyze(folder, first, count, power):
    sizes = [MARKS, *(1 << p for p in range(12, power+1, 2))]
    ratios = {}
    with (folder/"metrics.csv").open("w") as f, (folder/"dimension.csv").open("w") as d, \
            (folder/"trials.csv").open("w") as t:
        mw, dw, tw = map(csv.writer, (f, d, t))
        mw.writerow("arm size metric count mean se median min max".split())
        dw.writerow("arm size r filter count fraction q1 median q3 near3 trials mean_median se pass".split())
        tw.writerow("arm id size metric value".split())
        for arm, D in [("full", None), ("path", 4), ("triangle", 3), ("neutral", 0)]:
            init = 5 if D == 0 else 3
            data, balls = defaultdict(list), defaultdict(list)
            for trial in range(first, first+count):
                path = folder/str(trial)
                assert (path/"done").is_dir()
                rows = ledger(path/arm, "uniform", sizes, init, D is not None)
                leaf = dict(raw(path, arm+"-leaves"))
                assert list(leaf) == sizes
                for n, row, volume in geometry(path/arm, rows, init):
                    shortage = 2*n-row["m"]
                    assert D is None or shortage == D
                    assert 0 <= leaf[n] < n
                    assert row["B"] >= 2*row["m"]-leaf[n]
                    row.update(charge=2*shortage, leaves=leaf[n], has_leaf=int(leaf[n] > 0),
                               next=row["B"]/(row["B"]+row["C"]))
                    for k, x in row.items():
                        data[n, k].append(x)
                        tw.writerow([arm, trial, n, k, x])
                    balls[n].append(volume)
            stats = {}
            for (n, k), xs in data.items():
                assert np.isfinite(xs).all()
                stats[n, k] = mean_se(xs)
                mw.writerow([arm, n, k, len(xs), *stats[n, k], np.median(xs), min(xs), max(xs)])
            last = sizes[-1]
            ratios[arm] = np.asarray(data[last, "R"])
            radii = {n: dimension(np.stack(balls[n]), n, (arm,), dw) for n in sizes}
            print(arm, "actions/redraws", sum(data[last, "attempts"]), sum(data[last, "redraws"]),
                  "dimension", longest(radii[last]) >= 3 and longest(radii[last]) > longest(radii[4096]))
            print("radii", [sorted(r) for r in radii.values()])
            print("graphs with leaves", [sum(data[n, "has_leaf"]) for n in sizes])
            for k, aim, limit in [("split_fraction", .9517, .0005), ("late", 1.486, .03)]:
                avg, se = stats[last, k]
                score = abs(avg-aim)+3*se
                print(k, "%.7f ± %.7f score %.7f" % (avg, se, score), score < limit)
            print(" ".join(f"{k} {stats[last, k][0]:.6g}±{stats[last, k][1]:.3g}"
                           for k in ("R", "current", "max_degree", "leaves", "charge")))
    avg, se = mean_se(ratios["path"]-ratios["full"])
    score = (abs(avg)+3*se)/ratios["full"].mean()
    print("path minus full", avg, se, "score", score, score < .05)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    analyze(Path(sys.argv[1]), *map(int, sys.argv[2:]))
