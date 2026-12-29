"""U-001g.15. Compare identity censoring, transport and the two probability laws."""
from collections import defaultdict
import csv
from pathlib import Path
import sys

import numpy as np

from analyze_balanced_growth import ledger
from analyze_fair import geometry
from analyze_scale import MARKS, dimension, longest, mean_se, raw


def trial(folder, arm, sizes):
    rows = ledger(folder, "uniform", sizes)
    with (folder/"census.csv").open() as f:
        counts = [{k: int(x) for k, x in r.items()} for r in csv.DictReader(f)]
    assert len(counts) == len(sizes)
    identities = np.loadtxt(folder/"alive.csv", delimiter=",", dtype=int)
    assert identities.shape == (len(sizes), MARKS+1)
    assert (identities[:, 0] == sizes).all()
    live = identities[:, 1:]
    assert (live[0] == 1).all() and (live[-1] >= 0).all() and (np.diff(live, axis=0) <= 0).all()
    marks = raw(folder, "markers").reshape(len(sizes), MARKS, MARKS+3)
    i, j = np.triu_indices(MARKS, 1)
    pairs = marks[:, i, 3+j]
    for h, (n, data, volumes) in enumerate(geometry(folder, rows)):
        c = counts[h]
        assert n == c["n"] and c["B"] == data["B"] and c["C"] == data["C"]
        assert c["b"] == c["B"]-3*c["T"] and c["c"] == c["C"]-c["P"]
        assert c["b"]*2 >= 5*c["c"] >= 0 and c["b"]+14*(2*n-data["m"]) >= 6*c["c"]
        assert 0 <= c["accepted_b"] <= data["splits"] and 0 <= c["accepted_c"] <= data["merges"]
        assert 0 <= c["rejected_b"]+c["rejected_c"] <= data["redraws"]
        if arm == "complete":
            assert all(c[key] == 0 for key in ("accepted_b", "accepted_c", "rejected_b", "rejected_c"))
        survivors = (live[h, i] & live[h, j]).astype(bool)
        assert survivors.any() and (pairs[h, survivors] > 0).all()
        data.update(c)
        data["transport"] = data["R"]
        data["survivors"] = pairs[h, survivors].sum()/pairs[0, survivors].sum()
        data["retention"] = live[h].mean()
        data["p_complete"] = c["B"]/(c["B"]+c["C"])
        data["p_distinct"] = c["b"]/(c["b"]+c["c"])
        data["shift"] = data["p_distinct"]-data["p_complete"]
        data["b_loss"] = 1-c["b"]/c["B"]
        if c["C"]:
            data["c_loss"] = 1-c["c"]/c["C"]
        if "bin8" in data:
            data["contrast"] = data["bin1"]-data["bin8"]
        yield n, data, volumes


def report(values):
    return "%.7f ± %.7f" % mean_se(values)


def compare(first, second):
    difference = first-second
    value, error = mean_se(difference)
    score = (abs(value)+3*error)/np.mean(second)
    print("difference", report(difference), "score %.6f" % score, "within 5%", score < .05)


def analyze(folder, first, count, power):
    sizes = [MARKS, *(2**p for p in range(12, power+1, 2))]
    arms = ("complete", "distinct")
    data = defaultdict(list)
    with (folder/"metrics.csv").open("w") as f, (folder/"trials.csv").open("w") as t, \
            (folder/"dimension.csv").open("w") as d:
        mw, tw, dw = map(csv.writer, [f, t, d])
        mw.writerow("arm size metric trials mean se".split())
        tw.writerow("arm id size metric value".split())
        dw.writerow("arm size r filter count fraction q1 median q3 near3 trials mean_median se pass".split())
        for arm in arms:
            volumes = defaultdict(list)
            for ident in range(first, first+count):
                assert (folder/str(ident)/"done").is_dir()
                for n, metrics, balls in trial(folder/str(ident)/arm, arm, sizes):
                    volumes[n].append(balls)
                    for k, v in metrics.items():
                        data[arm, n, k].append(v)
                        tw.writerow([arm, ident, n, k, v])
            for n in sizes:
                radii = dimension(np.stack(volumes[n]), n, (arm,), dw)
                print(arm, n, "radii", sorted(radii), "interval", longest(radii),
                      "R", report(data[arm, n, "R"]), "current", report(data[arm, n, "current"]))
        for (arm, n, k), v in data.items():
            mw.writerow([arm, n, k, len(v), *(mean_se(v) if len(v) > 1 else (v[0], np.nan))])

    last = sizes[-1]
    for arm in arms:
        def values(k):
            result = np.array(data[arm, last, k])
            assert len(result) == count and np.isfinite(result).all()
            return result
        print(arm, "steps, redraws, rejected and accepted duplicates B C",
              *(sum(values(k)) for k in ("attempts", "redraws", "rejected_b", "rejected_c",
                                         "accepted_b", "accepted_c")))
        for k in ("split_fraction", "p_complete", "p_distinct", "shift", "b_loss", "c_loss",
                  "retention", "transport", "survivors", "late", "current", "coincident", "max_degree"):
            print(k, report(values(k)))
        x, se = mean_se(values("split_fraction"))
        z = abs(x-.9517)
        print("fraction pass / clear miss", z+3*se <= .0005, z-3*se > .0005)
        x, se = mean_se(values("late"))
        print("late pass", abs(x-1.486)+3*se <= .03)
        for k in ("transport", "survivors"):
            x, se = mean_se(values(k))
            print(k, "growth", x-3*se > 1)
        compare(values("survivors"), values("transport"))
        v = data[arm, last, "contrast"]
        if len(v) >= 2:
            x, se = mean_se(v)
            print("contrast", len(v), report(v), "pass", len(v) >= .9*count and x-3*se > 0)
        else:
            print("insufficient contrast", len(v))
    for k in ("transport", "current", "survivors", "split_fraction"):
        print("distinct minus complete", k)
        compare(np.array(data["distinct", last, k]), np.array(data["complete", last, k]))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    analyze(Path(sys.argv[1]), *map(int, sys.argv[2:]))
