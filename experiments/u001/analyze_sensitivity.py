"""Audit U-001e.03 pairings and compare interventions with the matched control."""
from contextlib import redirect_stdout
import csv
from itertools import product
from pathlib import Path
import sys

import numpy as np

from analyze_scale import analyze, mean_se, raw, SIZES
from analyze_offset import read


def review(folder, first):
    arms = ("control", "parent", "periodic", "inheritance")
    data = {}
    for arm in arms:
        path = folder / arm
        with (path / "report.txt").open("w") as log, redirect_stdout(log):
            analyze(path, first, 32)
        data[arm] = read(path / "trials.csv")
    for shape, p, i in product(("path", "tree"), (80, 95), range(first, first+32)):
        key = f"{shape}-{p}-{i}"
        for name in ("stats.csv", "balls.csv"):
            path = Path(key) / name
            assert (folder/"control"/path).read_bytes() == (folder/"inheritance"/path).read_bytes()
        times = raw(folder / "control" / key, "stats")[:, [0, 1, 3]]
        assert np.array_equal(times, raw(folder / "parent" / key, "stats")[:, [0, 1, 3]])
        periodic = raw(folder / "periodic" / key, "stats")
        assert np.all(abs(periodic[:, 3] - periodic[:, 1] * (p/100)) < 1)
    print("All pairings checked. Columns give end means, gain, paired differences and their SEs.")
    print("seed p arm            R    gain     dR      SE    dMaxDeg      SE       dDist      SE")
    with (folder / "contrasts.csv").open("w") as file:
        writer = csv.writer(file)
        writer.writerow("shape p arm metric mean se dmean dse".split())
        for shape, p in product(("path", "tree"), (80, 95)):
            def values(arm, metric):
                return np.array(data[arm][shape, p, SIZES[-1], metric])

            for arm in arms:
                result = []
                for metric in ("R", "degree_max", "current_distance", "gain"):
                    arr = values(arm, metric)
                    change = mean_se(arr - values("control", metric))
                    writer.writerow([shape, p, arm, metric, *mean_se(arr), *change])
                    if metric != "gain":
                        result.extend(change)
                print(f"{shape} {p} {arm:11} {values(arm,'R').mean():6.3f}"
                      f" {values(arm,'gain').mean():7.3f} {result[0]:7.3f} {result[1]:7.3f}"
                      f" {result[2]:10.2f} {result[3]:7.2f} {result[4]:11.3f} {result[5]:7.3f}")

            def effect(metric):
                return np.abs(values("inheritance", metric)/values("control", metric) - 1)

            near, far = effect("bin1"), effect("bin64" if shape == "path" else "bin8")
            d, se = mean_se(near - far)
            writer.writerow([shape, p, "inheritance", "near_minus_far", *mean_se(near), d, se])
            print(f"  |relative change| near={near.mean():.4f} far={far.mean():.4f}, "
                  f"difference={d:.4f} SE={se:.4f} pass={d>3*se}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Validation requires running without -O")
    review(Path(sys.argv[1]), int(sys.argv[2]))
