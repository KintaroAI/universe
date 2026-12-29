"""Audit arrow ledgers, measure undirected distances and test graph-level contrasts."""
from collections import defaultdict
import csv
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from analyze_fair import geometry
from analyze_scale import MARKS, dimension, longest, mean_se


def analyze(folder, first, count, power):
    sizes = [MARKS, *(1 << p for p in range(12, power+1, 2))]
    last = sizes[-1]
    paired = {}
    with (folder/"metrics.csv").open("w") as f, (folder/"dimension.csv").open("w") as d, \
            (folder/"trials.csv").open("w") as t:
        mw, dw, tw = map(csv.writer, (f, d, t))
        mw.writerow("arm size metric count mean se median min max".split())
        dw.writerow("arm size r filter count fraction q1 median q3 near3 trials mean_median se pass".split())
        tw.writerow("arm id size metric value".split())
        for arm in ("plain", "directed"):
            data, balls = defaultdict(list), defaultdict(list)
            for trial in range(first, first+count):
                path = folder/str(trial)/arm
                assert (path.parent/"done").is_dir()
                with (path/"counts.csv").open() as records:
                    rows = [{k: int(x) for k, x in row.items()} for row in csv.DictReader(records)]
                assert [row["n"] for row in rows] == sizes
                for n, row, volume in geometry(path, rows, 5):
                    assert row["m"] == 2*n and not row["fallback"]
                    assert row["n"] == 5+row["splits"]-row["merges"]
                    assert row["attempts"] == row["splits"]+row["merges"] <= 8*last
                    assert 0 <= 3*row["active"] <= 3*row["C"] <= row["B"]
                    assert row["active"] == row["C"] if arm == "plain" else row["leaves"] == 0
                    row["blocked"] = (row["C"]-row["active"])/max(1, row["C"])
                    for k, x in row.items():
                        data[n, k].append(x)
                        tw.writerow([arm, trial, n, k, x])
                    balls[n].append(volume)
            stats = {}
            for (n, k), xs in data.items():
                assert np.isfinite(xs).all()
                stats[n, k] = mean_se(xs)
                mw.writerow([arm, n, k, len(xs), *stats[n, k], np.median(xs), min(xs), max(xs)])
            for k in ("R", "split_fraction"):
                paired[arm, k] = np.array(data[last, k])
            radii = {n: dimension(np.stack(balls[n]), n, (arm,), dw) for n in sizes}
            print(arm, "actions/redraws", sum(data[last, "attempts"]), sum(data[last, "redraws"]),
                  "dimension", longest(radii[last]) >= 3 and longest(radii[last]) > longest(radii[4096]))
            print("radii", [sorted(r) for r in radii.values()])
            for k, aim, limit in [("split_fraction", .9517, .0005), ("late", 1.486, .03)]:
                avg, se = stats[last, k]
                score = abs(avg-aim)+3*se
                print(k, "%.7f ± %.7f score %.7f" % (avg, se, score), score < limit)
            print(" ".join(f"{k} {stats[last, k][0]:.6g}±{stats[last, k][1]:.3g}"
                           for k in ("R", "current", "max_degree", "leaves", "blocked")))
    for k in ("R", "split_fraction"):
        ref = paired["plain", k]
        avg, se = mean_se(paired["directed", k]-ref)
        rel = (abs(avg)+3*se)/ref.mean()
        print(k, "directed minus plain", avg, se, rel, rel < .05 if k == "R" else avg > 3*se)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    analyze(Path(sys.argv[1]), *map(int, sys.argv[2:]))
