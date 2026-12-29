"""Causal readout as fractions of initial rank, one observation per history."""
from pathlib import Path
import csv
from math import sqrt
from statistics import mean, stdev
import sys


def stats(vals):
    return mean(vals), stdev(vals)/sqrt(len(vals))


def test(label, vals):
    a, e = stats(vals)
    print(label, round(a, 3), round(e, 3), "pass" if a > 3*e else "miss")


def run(path, first, size):
    data = {}
    with Path(path).open() as f:
        for line in csv.DictReader(f):
            x = {k: int(v) for k, v in line.items()}
            key = x["id"], x["age"]
            assert key not in data
            data[key] = x
    assert len(data) == 5*size
    keys = ["rank", "edge", "broad", "anyedge", "anybroad"]
    print("age eligible no-rank site-retained  ", "    ".join(keys))
    for age in (1, 4, 16, 64, 256):
        sample = [data[i, age] for i in range(first, first+size)]
        eligible = [x for x in sample if x["initial"]]
        for x in sample:
            assert x["n"] == 63*age == 1+x["steps"]-2*x["merges"]
            for k in ("broad", "anyedge"):
                assert 0 <= x["edge"] <= x[k] <= x["anybroad"] <= x["rank"] <= x["initial"]
            if age == 1:
                assert x["rank"] == x["initial"] and x["anybroad"] == 0
            else:
                old = data[x["id"], age//4]
                assert x["initial"] == old["initial"]
                loss = old["rank"]-x["rank"]
                assert loss >= 0 and all(old[k]-x[k] <= loss for k in keys)
        assert len(eligible) >= 2
        vals = {k: [100*x[k]/x["initial"] for x in eligible] for k in keys}
        print(age, len(eligible), sum(not x["rank"] for x in sample),
              sum(x["original"] for x in sample),
              *["%.3f ± %.3f" % stats(vals[k]) for k in keys])
        print("any readout", *(sum(x[k] > 0 for x in eligible) for k in keys[1:]),
              "full", *(sum(x[k] == x["rank"] > 0 for x in eligible) for k in keys[1:]))
    test("retained - 90", [a-90 for a in vals["rank"]])
    test("10 - selected", [10-a for a in vals["edge"]])
    test("broadcast - 50", [a-50 for a in vals["broad"]])
    for a, b in (("broad", "edge"), ("anyedge", "edge"), ("anybroad", "broad")):
        test(a+" - "+b, [x-y for x, y in zip(vals[a], vals[b])])
    print("steps merges redraws", *(sum(x[k] for x in sample) for k in ("steps", "merges", "redraws")))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
