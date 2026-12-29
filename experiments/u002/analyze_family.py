"""Paired whole-world comparisons at the registered family crossings."""
import csv
from collections import defaultdict
from math import sqrt
from statistics import mean, stdev
import sys

ARMS = (("distinct", "switch"), ("face",), ("polygon",))
FIELDS = ("one", "one_full", "live", "ever", "weak", "present")
CROSSINGS = (4096, 16384, 65536)


def estimate(a):
    return mean(a), stdev(a) / sqrt(len(a))


def show(a):
    return "%.6f ± %.6f" % estimate(a)


def main(path, first, count, mode):
    data = defaultdict(dict)
    arms = ARMS[mode]
    ids = set(range(first, first+count))
    with open(path) as f:
        for raw in csv.DictReader(f):
            arm = raw.pop("arm")
            r = {k: int(v) for k, v in raw.items()}
            i, n = r["id"], r["target"]
            assert arm in arms and i in ids and n in CROSSINGS and i not in data[arm, n]
            assert r["n"] == (3 if mode == 2 else 1)+r["steps"]-2*r["merges"]
            assert r["steps"] <= (8, 256, 1024)[mode]*65536
            assert r["redraws"] >= r["rejectB"]+r["rejectC"]
            assert 0 <= r["one"] <= r["live"] <= r["selected"] <= 32
            assert 0 <= r["one_full"] <= r["ever"] <= r["weak"] <= r["selected"]
            assert 0 <= r["present"] <= min(r["ever"], r["live"])
            assert r["keys"] == r["selected"]+r["branches"]-r["deaths"]-r["joins"]
            if mode:
                assert r["T"]-r["m"]+r["n"]-1 == 0 and r["rejectC"] == 0
            if mode == 2:
                assert r["live"] == r["selected"] and r["deaths"] == 0
            data[arm, n][i] = r
    failed = False
    vectors = {}
    for arm in arms:
        assert data[arm, 4096].keys() == ids
        previous = {}
        for n in CROSSINGS:
            group = data[arm, n]
            if previous:
                assert group.keys() == {i for i, r in previous.items() if r["n"] == r["target"]}
                for i, r in group.items():
                    old = previous[i]
                    assert old["selected"] == r["selected"] and old["steps"] < r["steps"]
                    assert old["live"] >= r["live"] and old["ever"] <= r["ever"]
            previous = group
            arrived = [i for i, r in sorted(group.items()) if r["n"] == n]
            usable = [i for i in arrived if group[i]["selected"]]
            failed |= len(arrived) != count or len(usable) < .95*count
            print(first, arm, n, "arrivals", len(arrived), "nonempty", len(usable),
                  "full samples", sum(group[i]["selected"] == 32 for i in usable))
            if len(usable) >= 2:
                for key in FIELDS:
                    x = {i: group[i][key]/group[i]["selected"] for i in usable}
                    print(key, show(x.values()))
                    vectors[arm, n, key] = x
        for key in ("steps", "merges", "redraws", "rejectB", "rejectC", "branches",
                    "rescues", "deaths", "joins"):
            print(key, sum(r[key] for r in previous.values()))
    if failed:
        raise SystemExit("Crossing or coverage failure. Retain records and withhold a pass.")
    if mode:
        return
    for i in ids:
        assert data["distinct", 4096][i]["selected"] == data["switch", 4096][i]["selected"]
    for n, field, other in ((16384, "live", "one"), (65536, "ever", "one_full")):
        a = vectors["distinct", n, field]
        b = vectors["distinct", n, other]
        c = vectors["switch", n, field]
        assert a.keys() == b.keys() == c.keys()
        for key, vals in (("all minus single", [a[i]-b[i] for i in a]),
                          ("switch minus distinct", [c[i]-a[i] for i in a])):
            m, se = estimate(vals)
            print(n, field, key, show(vals), "pass", m > 3*se)
    m, se = estimate(vectors["distinct", 65536, "ever"].values())
    print("ever under .10", m+3*se, m+3*se < .1)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main(sys.argv[1], *map(int, sys.argv[2:]))
