"""Additional frozen extrapolation tests for U-001g.06."""
import csv
from collections import defaultdict
from pathlib import Path
import sys
from analyze_scale import mean_se


def test(path):
    data = defaultdict(dict)
    with (path/"trials.csv").open() as f:
        for r in csv.DictReader(f):
            key = (r["arm"], int(r["size"]), r["metric"])
            data[key][int(r["id"])] = float(r["value"])
    for arm, factor in (("inverse", 1.32), ("reference", 1.295)):
        for n in (262144, 1048576):
            ratios = data[arm, n, "late"]
            assert len(ratios) == 32
            avg, se = mean_se(list(ratios.values()))
            print(arm, n, "late", avg, se, "grows", avg-3*se > 1,
                  "nonincreases", sum(x <= 1 for x in ratios.values()))
        print("last factor", abs(avg-factor)+3*se, abs(avg-factor)+3*se < .05)
        if arm == "inverse":
            avg, se = mean_se(list(data[arm, n, "split_fraction"].values()))
            print("splits", avg, se, abs(avg-.825)+3*se < .005)
        x, y = (data[arm, n, b] for b in ("bin1", "bin8"))
        diff = [x[i]-y[i] for i in sorted(x.keys() & y.keys())]
        avg, se = mean_se(diff)
        print("near - far", len(diff), avg, se, avg-3*se > 0)


if __name__ == "__main__":
    test(Path(sys.argv[1]))
