"""U-002a.07. Summaries use worlds as the only independent samples."""
from collections import defaultdict
from math import sqrt
from statistics import mean, stdev
import csv
import sys


def stats(x):
    return mean(x), stdev(x)/sqrt(len(x))


def show(a):
    return "%.6f ± %.6f" % stats(a)


def main(path, first, count):
    data = defaultdict(dict)
    ids = list(range(first, first+count))
    with open(path) as source:
        for row in csv.DictReader(source):
            x = {k:int(v) for k,v in row.items()}
            age, i = x["age"], x["id"]
            assert age in (1, 4, 16, 64, 256) and i not in data[age]
            assert x["n"] == 1+x["steps"]-2*x["merges"]
            assert x["steps"] <= 8*16128 and x["old"] <= 63
            assert 0 <= x["all4"] <= x["all8"] <= x["D"] <= x["initial"] <= x["chords"]
            assert 0 <= x["new4"] <= x["new8"] <= x["new"] <= x["D"]
            assert x["new4"] <= x["all4"] and x["new8"] <= x["all8"]
            assert x["random"] <= x["D"]
            data[age][i] = x
    assert sorted(data[1]) == ids
    usable = [i for i in ids if data[1][i]["initial"]]
    print("positive rank", len(usable), "of", count)
    if len(usable) < .95*count:
        raise SystemExit("Insufficient initial coverage")
    for a in (1, 4, 16, 64, 256):
        group = data[a]
        arrivals = sum(x["n"] == 63*a for x in group.values())
        print("multiplier", a, "arrived", arrivals)
        if sorted(group) != ids or arrivals != count:
            raise SystemExit("Missing or capped history")
        for i in ids:
            x = group[i]
            if a == 1:
                assert x["old"] == 63 and x["new"] == x["random"] == 0
                assert x["D"] == x["initial"]
            else:
                prev = data[a//4][i]
                assert x["initial"] == prev["initial"] and x["D"] <= prev["D"]
                assert x["old"] <= prev["old"] and x["steps"] > prev["steps"]
        for key in ("initial", "old"):
            print(key, show([group[i][key] for i in ids]))
        v = {k: [group[i][k]/group[i]["initial"] for i in usable]
             for k in ("D", "all4", "all8", "new", "new4", "new8", "random")}
        for k, values in v.items():
            print(k, show(values), "positive", sum(x > 0 for x in values))
        if a == 256:
            for key, threshold, sign in (("D", .5, 1), ("new", .25, 1), ("all8", .05, -1)):
                m, se = stats(v[key])
                print(key, "pass", sign*(m-threshold) > 3*se)
            paired = [r-n for r, n in zip(v["random"], v["new"])]
            m, se = stats(paired)
            print("random minus new", show(paired), "pass", m > 3*se)
            for k in ("steps", "merges", "redraws"):
                print(k, sum(x[k] for x in group.values()))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main(sys.argv[1], *map(int, sys.argv[2:]))
