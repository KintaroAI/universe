"""U-002b.06. Paired recovery measurements with pre-intervention sampling."""
from collections import defaultdict
from statistics import mean, stdev
from math import sqrt
import csv
import sys


def stats(x):
    return mean(x), stdev(x)/sqrt(len(x))


def compare(a, b):
    diff = [x["healed"]-y["healed"] for x, y in zip(a, b)]
    m, se = stats(diff)
    print("difference %.7f ± %.7f" % (m, se), "positive", m > 3*se, "negative", m < -3*se)


def main(path, first, count):
    data = defaultdict(dict)
    seen = set()
    empty = set()
    for row in csv.DictReader(open(path)):
        point = row.pop("deadline")
        r = {k: int(v) for k, v in row.items()}
        i, p, d = r["id"], r["protect"], r["damage"]
        seen.add(i)
        if point == "none":
            empty.add(i)
            continue
        assert r["n"] == 2+r["pre"]+r["steps"]-2*r["merges"]
        assert r["pre"]+r["steps"] <= 131072
        assert not p or r["J"] == -d
        assert r["restored"] == r["original"] <= r["healed"] <= r["possible"]
        assert r["healed"]+r["coalesced"] <= 1
        assert r["undo"] <= r["original"] and not (d and r["undo"])
        assert point != "size" or r["n"] == 512
        assert point not in ("first", "fourth") or r["ticks"] == (1 if point == "first" else 4)
        assert i not in data[p, d, point]
        data[p, d, point][i] = r
    assert seen == set(range(first, first+count))
    ids = sorted(seen-empty)
    print("eligible", len(ids), "of", count, "cap misses", sum(len(data[p, d, "cap"])
          for p in range(2) for d in range(2)))
    stats_by_arm = {}
    for point in ("size", "first", "fourth"):
        for p in ((1, 0) if point == "size" else (1,)):
            for d in (0, 1):
                rows = [data[p, d, point][i] for i in ids if i in data[p, d, point]]
                print(p, d, point, "responses", len(rows), end=" ")
                if len(rows) >= 2:
                    m, se = stats([r["healed"] for r in rows])
                    print("rate %.7f ± %.7f" % (m, se),
                          *(sum(r[k] for r in rows) for k in
                            ("healed", "coalesced", "possible", "original", "undo", "steps")),
                          "mean n %.1f" % mean(r["n"] for r in rows))
                else:
                    print()
                stats_by_arm[p, d, point] = rows
    if len(ids) < .95*count or any(len(rows) != len(ids) for rows in stats_by_arm.values()):
        raise SystemExit("Incomplete comparison. Withhold pass.")
    for point in ("size", "first", "fourth"):
        print(point, "admitted minus external under protection")
        compare(stats_by_arm[1, 0, point], stats_by_arm[1, 1, point])
    for d in (0, 1):
        print("size protection minus baseline damage", d)
        compare(stats_by_arm[1, d, "size"], stats_by_arm[0, d, "size"])
    print("unique preparation changes", sum(r["pre"] for r in stats_by_arm[1, 0, "size"]))
    for p in (1, 0):
        for d in (0, 1):
            latest = [max((data[p, d, deadline][i] for deadline in ("size", "fourth")
                           if i in data[p, d, deadline]), key=lambda r: r["steps"]) for i in ids]
            print("path", p, d, "post steps, total erasures, redraws",
                  *(sum(r[k] for r in latest) for k in ("steps", "merges", "redraws")))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main(sys.argv[1], *map(int, sys.argv[2:]))
