"""One source probes a fresh and an old sign on identical graph changes."""
from math import sqrt
from pathlib import Path
from statistics import mean, stdev
import csv
import sys


def test(label, values):
    m, se = mean(values), stdev(values)/sqrt(len(values))
    print(label, "%.3f ± %.3f" % (100*m, 100*se), "pass" if m > 3*se else "miss")


def run(path, first, n):
    with Path(path).open() as f:
        raw = [{k: int(v) for k, v in line.items()} for line in csv.DictReader(f)]
    assert [(r["id"], r["age"]) for r in raw] == [
        (i, j) for i in range(first, first+n) for j in (4, 16, 64, 256)]
    for r in raw:
        assert r["size"]*r["age"] == 1+r["steps"]-2*r["merges"]
        assert r["new"] in (0, 2, 3) and r["late"] in (0, 2, 3)
        assert not r["new"] or r["fresh"]
        assert not r["late"] or r["kept"]
        assert -1 <= r["match"] <= r["any"] <= 1
        assert not r["fresh"] or r["options"] > 0
    data = raw[3::4]
    pairs = [x for x in data if x["kept"] and x["fresh"]]
    origins = [x for x in raw[2::4] if x["options"] and x["kept"]]
    print("options kept-old kept-new both", sum(x["options"] > 0 for x in data),
          sum(x["kept"] for x in data), sum(x["fresh"] for x in data), len(pairs))
    print("at launch eligible, old odd anywhere, old odd on pick", len(origins),
          sum(x["any"] for x in origins), sum(x["match"] for x in origins))
    for label, sample in (("all", data), ("pairs", pairs)):
        print(label, "old-E old-B new-E new-B both-B",
              *(sum(x[k] >= b for x in sample) for k in ("late", "new") for b in (3, 2)),
              sum(bool(x["late"] and x["new"]) for x in sample))
    print("steps merges redraws", *(sum(x[k] for x in data) for k in ("steps", "merges", "redraws")))
    if len(pairs) < 200:
        print("insufficient pairs")
        return
    test("coverage - .1", [int(x["kept"] and x["fresh"])-.1 for x in data])
    test("new B - old B - .2", [(x["new"] > 0)-(x["late"] > 0)-.2 for x in pairs])
    test(".05 - old B", [.05-(x["late"] > 0) for x in pairs])
    test("new B - new E", [int(x["new"] == 2) for x in pairs])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
