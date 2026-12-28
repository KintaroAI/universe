"""Apply the two-cohort U-001g.11 tests using one graph as the unit."""
import csv
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from analyze_balanced_growth import ledger
from analyze_fair import geometry
from analyze_scale import MARKS, dimension, initial_geometry, longest, mean_se


def seeds():
    i, j = np.triu_indices(MARKS, 1)
    arc = np.minimum(j-i, MARKS-(j-i))
    return {"path": (252, 2, j-i), "tree": (438, 0, initial_geometry("tree")[0]),
            "cycle": (254, 0, arc), "star": (15876, 0, 1+(i != 0)),
            "ring": (1524, 0, (arc+1)//2)}


def analyze(folder, first, count, power):
    sizes = [MARKS, *(1 << p for p in range(12, power+1, 2))]
    last = sizes[-1]
    current = {}
    with (folder/"metrics.csv").open("w") as f, (folder/"dimension.csv").open("w") as d, \
            (folder/"trials.csv").open("w") as t:
        mw, dw, tw = map(csv.writer, (f, d, t))
        mw.writerow("shape size metric count mean se median min max".split())
        dw.writerow("shape size r filter count fraction q1 median q3 near3 trials mean_median se pass".split())
        tw.writerow("shape id size metric value".split())
        for shape, (b, c, expected) in seeds().items():
            data, volumes = defaultdict(list), defaultdict(list)
            for i in range(first, first+count):
                path = folder/str(i)/shape
                assert (path.parent/"done").is_dir()
                rows = ledger(path, "uniform", sizes, MARKS)
                assert (rows[0]["B"], rows[0]["C"], rows[0]["attempts"]) == (b, c, 0)
                d0 = np.loadtxt(path/"markers.csv", dtype=int, delimiter=",",
                                skiprows=1, max_rows=MARKS)[:, 3:]
                assert np.array_equal(expected, d0[np.triu_indices(MARKS, 1)])
                for n, row, balls in geometry(path, rows, MARKS):
                    volumes[n].append(balls)
                    B, C = row["B"], row["C"]
                    shortage = 2*n-row["m"]
                    assert B+28*shortage >= 10*C
                    row.update(next=B/(B+C), births_per_site=B/n, deaths_per_site=C/n,
                               shortage=shortage)
                    for key, x in row.items():
                        data[n, key].append(x)
                        tw.writerow([shape, i, n, key, x])
            stats = {}
            for (n, k), row in data.items():
                assert len(row) == count and np.isfinite(row).all()
                stats[n, k] = mean_se(row)
                mw.writerow([shape, n, k, count, *stats[n, k], np.median(row), min(row), max(row)])
            passed = {n: dimension(np.stack(volumes[n]), n, (shape,), dw) for n in sizes}
            print(shape, "actions/redraws", *(sum(data[last, k]) for k in ("attempts", "redraws")),
                  "usable", [sorted(r) for r in passed.values()],
                  "dimension", longest(passed[last]) >= 3 and
                  longest(passed[last]) > longest(passed[4096]))
            current[shape] = np.array(data[last, "current"])
            for key, target, tolerance in [("split_fraction", .9517, .0005),
                                           ("next", .9517, .0005), ("late", 1.486, .03)]:
                avg, se = stats[last, key]
                score = abs(avg-target)+3*se
                print(key, "%.7f ± %.7f score %.7f" % (avg, se, score), score < tolerance)
            print(" ".join(f"{k} {stats[last, k][0]:.6g}±{stats[last, k][1]:.4g}"
                           for k in ("R", "current", "max_degree", "coincident", "shortage")))
    avg, se = mean_se(current["path"]-current["star"])
    print("current hops path minus star", avg, se, avg > 3*se)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    analyze(Path(sys.argv[1]), *map(int, sys.argv[2:]))
