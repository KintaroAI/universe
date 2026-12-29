"""Validate every U-001g.09 ledger and apply the fixed size comparisons."""
from collections import defaultdict
from pathlib import Path
import csv
import sys

import numpy as np

from analyze_fair import geometry
from analyze_scale import MARKS, dimension, longest, mean_se


def ledger(path, arm, sizes, start=1, ordinary=False):
    with (path/"counts.csv").open() as f:
        rows = [{k: (float(x) if k in ("a", "cv") else int(x)) for k, x in row.items() if x}
                for row in csv.DictReader(f)]
    assert rows[-1]["hit"] == 0 and all(r["hit"] for r in rows[:-1])
    stop = rows[-1]
    assert stop["attempts"] <= 8*sizes[-1]
    for r in rows:
        assert r["n"] == start+r["splits"]-r["merges"] > 0
        assert r["m"] >= r["n"]-1
        assert r["attempts"] == r["splits"]+r["merges"]+r["rejected"]+r["empty"]
        assert 0 <= r["mismatch"] <= r["rejected"]
        assert arm == "matched" or r["mismatch"] == 0
        if arm == "uniform":
            assert r["rejected"] == r["empty"] == 0
        else:
            assert r["redraws"] == 0
        if r["hit"]:
            if ordinary:
                assert r["B"] > 0 and 3*r["C"] <= r["B"] and r["fallback"] == 0
            else:
                assert r["B"] >= 2*r["m"] and 2*r["C"] <= r["B"]
            assert 0 <= r["a"] <= r["m"]+1e-7 and 3*r["C"] <= 4*r["m"]
            assert arm == "uniform" or r["cv"] == 0
    if [r["n"] for r in rows[:-1]] != sizes:
        raise ValueError(f"{path}: incomplete arrival {stop}")
    assert all(stop[k] == rows[-2][k] for k in stop if k != "hit")
    return rows[:-1]


def analyze(folder, first, count, power):
    sizes = [MARKS, *(1 << p for p in range(12, power+1, 2))]
    with (folder/"metrics.csv").open("w") as f, (folder/"dimension.csv").open("w") as d, \
            (folder/"trials.csv").open("w") as t:
        mw, dw, tw = map(csv.writer, (f, d, t))
        mw.writerow("arm size metric trials mean se median min max".split())
        dw.writerow("arm size r filter count fraction q1 median q3 near3 trials mean_median se pass".split())
        tw.writerow("arm id size metric value".split())
        for arm in ("inverse", "matched", "uniform"):
            data, volumes = defaultdict(list), defaultdict(list)
            for i in range(first, first+count):
                path = folder/str(i)/arm
                assert (path.parent/"done").is_dir()
                rows = ledger(path, arm, sizes)
                for n, values, balls in geometry(path, rows):
                    volumes[n].append(balls)
                    if "bin8" in values:
                        values["contrast"] = values["bin1"]-values["bin8"]
                    for key, x in values.items():
                        data[n, key].append(x)
                        tw.writerow([arm, i, n, key, x])
            stats = {}
            for (n, k), row in data.items():
                stats[n, k] = mean_se(row) if len(row) > 1 else (row[0], np.nan)
                mw.writerow([arm, n, k, len(row), *stats[n, k], np.median(row), min(row), max(row)])
            last = sizes[-1]
            print(arm, "attempted/accepted/mismatched/redraws",
                  *(sum(data[last, k]) for k in ("attempts", "accepted", "mismatch", "redraws")))
            lengths = {}
            for n in sizes:
                radii = dimension(np.stack(volumes[n]), n, (arm,), dw)
                lengths[n] = longest(radii)
                if n != MARKS:
                    print(n, "R %.4f ± %.4f late %.4f ± %.4f" %
                          (*stats[n, "R"], *stats[n, "late"]), "radii", sorted(radii))
            print("dimension", lengths[last] >= 3 and lengths[last] > lengths[4096])
            print("cycles", all(min(data[n, "cycles"]) > 0 for n in sizes[1:]),
                  "both growth tests", all(stats[n, k][0]-3*stats[n, k][1] > 1
                                          for n in sizes[-2:] for k in ("R", "late")))
            avg, se = stats[last, "late"]
            print("1.32 prediction", abs(avg-1.32)+3*se, abs(avg-1.32)+3*se < .05)
            for key, threshold in (("contrast", 0), ("cv", .25)):
                avg, se = stats.get((last, key), (np.nan, np.nan))
                print(key, len(data[last, key]), avg, se, avg-3*se > threshold)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    analyze(Path(sys.argv[1]), *map(int, sys.argv[2:]))
