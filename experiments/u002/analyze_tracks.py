"""Matched graph-level estimates for U-002a.02. No pair is an independent run."""
import argparse
import csv
from pathlib import Path

import numpy as np


def estimate(values):
    return values.mean(), values.std(ddof=1)/np.sqrt(len(values))


def compare(path, first, count):
    data = np.genfromtxt(path, delimiter=",", names=True, dtype=int).reshape(-1, 2)
    assert np.all(data["support"] == [1, 0])
    assert np.all(data["d0"] >= 2) and np.all(data["d1"] >= 2) and np.all(data["d2"] >= 2)
    for field in ("id", "pair", "swap", "d0", "d1", "d2"):
        assert np.all(data[field][:, 0] == data[field][:, 1])
    assert np.all(data["repair"] + data["coalescence"] <= 1)
    for label in ("fixed", "alive"):
        assert np.all(data[label+"4"] >= data[label+"16"])
        assert np.all(data[label+"16"] >= data[label+"64"])
    for h in ("4", "16", "64"):
        assert np.all(data["fixed"+h] <= data["alive"+h])
    assert np.all(data["renewed64"] == data["alive64"] * data["turnover"])
    assert np.all(data["fixed64"] * data["turnover"] == 0)

    ids = data["id"][:, 0]
    unique, n = np.unique(ids, return_counts=True)
    assert np.array_equal(unique, np.arange(first, first+count))
    assert np.all(n <= 32)
    assert np.all(data["pair"][:, 0] == np.concatenate([np.arange(v) for v in n]))
    print(f"{count} graphs {len(data)} matching pairs, min {n.min()}, max {n.max()}")
    print("outcome    supported isolated  difference   SE      shuffled   SE   pass")
    decisions = []
    matched = {}
    with path.with_suffix(".estimates.csv").open("w") as out:
        writer = csv.writer(out)
        writer.writerow("outcome supported isolated difference se shuffled shuffle_se".split())
        group = ids - first

        def average(x):
            return np.bincount(group, x) / n

        for metric in data.dtype.names[7:]:
            left, right = data[metric].T
            diff, se = estimate(average(left-right))
            random, random_se = estimate(average((1-2*data["swap"][:, 0])*(left-right)))
            stats = [average(left).mean(), average(right).mean(), diff, se, random, random_se]
            writer.writerow([metric, *stats])
            decision = ""
            if metric in ("alive16", "turnover", "repair"):
                matched[metric] = average(left-right)
                if abs(random) > 4*random_se:
                    raise ValueError(f"Check sham contrast at {metric}")
                decisions.append(diff > 3*se)
                decision = str(decisions[-1])
            print(f"{metric:11}", " ".join(f"{v:9.6f}" for v in stats), decision)
    print("All three outcomes pass:", all(decisions))
    return matched


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path", type=Path)
    ap.add_argument("first", type=int)
    ap.add_argument("--count", type=int, default=1024)
    args = ap.parse_args()
    if not __debug__:
        ap.error("Run without -O for integrity checks")
    compare(args.path, args.first, args.count)
