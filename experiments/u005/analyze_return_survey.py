"""Coverage among all starts. No subsequent message data enter the analysis."""
from collections import Counter
from math import sqrt
from statistics import mean
import csv
import sys


def survey(path, start, n):
    with open(path) as f:
        raw = []
        for line in csv.DictReader(f):
            choices = [tuple(map(int, x.split(":"))) for x in line.pop("choices").split()]
            r = {k: int(v) for k, v in line.items()}
            assert r["age"]*r["size"] == 1+r["steps"]-2*r["merges"]
            assert r["degree"] >= len(choices)
            assert [x for x, *_ in choices] == sorted({x for x, *_ in choices})
            r["choices"] = choices
            raw.append(r)
    assert [(r["id"], r["age"]) for r in raw] == [
        (i, j) for i in range(start, start+n) for j in (4, 16, 64)]
    print("age live any-new any-match same-sign distinct longer equal-count longer-equal-count same-shortest")
    for j in (4, 16, 64):
        batch = [r for r in raw if r["age"] == j]
        c, old, new, sets = (Counter() for _ in range(4))
        for r in batch:
            m = r["length"]
            old[m] += 1
            c["live"] += m > 0
            new.update(a for x, a, b, d in r["choices"])
            sets.update({a for x, a, b, d in r["choices"]})
            matches = [(a, b, d) for x, a, b, d in r["choices"] if a == m and m > 0]
            good = [(a, b, d) for a, b, d in matches if d > 0]
            c["new"] += any(a > 0 for x, a, b, d in r["choices"])
            c["any"] += bool(matches)
            c["equiv"] += len(good) != len(matches)
            c["good"] += bool(good)
            c["long"] += bool(good) and m > 4
            c["count"] += any(b == r["ways"] for a, b, d in good)
            c["long_count"] += any(b == r["ways"] and a > 4 for a, b, d in good)
            c["same"] += any(d > m for a, b, d in good)
        print(j, *(c[k] for k in ("live", "new", "any", "equiv", "good", "long",
                                  "count", "long_count", "same")))
        p = c["good"]/n
        print("match fraction, SE", round(p, 4), round(sqrt(p*(1-p)/(n-1)), 4),
              "mean L", round(mean(r["length"] for r in batch if r["length"] > 0), 3))
        for key, bins in (("old", old), ("links", new), ("records", sets)):
            print(key, " ".join(f"{a}:{b}" for a, b in sorted(bins.items())))
    print("steps merges redraws", *(sum(x[k] for x in batch) for k in ("steps", "merges", "redraws")))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    survey(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
