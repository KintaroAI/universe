"""U-005a.25. Paired observations by delay, deadline and shortest route count."""
from collections import Counter
from math import sqrt
from statistics import mean, stdev
import csv
import sys


def contrast(label, data, direction, minimum=500):
    if len(data) < 2:
        print(" ", label, "insufficient", len(data))
        return
    n = len(data)
    m, e = mean(data), stdev(data)/sqrt(n)
    if n < minimum:
        verdict = "undersized"
    elif direction:
        verdict = "pass" if m > 3*e else "opposite" if m < -3*e else "inconclusive"
    else:
        verdict = "within" if abs(m)+3*e < .05 else "outside" if abs(m)-3*e > .05 else "inconclusive"
    print(" ", label, n, "%+.3f ± %.3f" % (100*m, 100*e), verdict)


def shared(x):
    miss = x["diff"] if x["D"] == x["L"] else 0
    n = x["old"]+x["new"]-miss
    assert 0 <= n <= 2*min(x["old"], x["new"]) and not n % 4
    return n//2


def readouts(batch, window, delay):
    hit = [x for x in batch if x[window+"_hit"]]
    data = [x for x in hit if x[window+"_live"] == 7]
    a, b, c = [window+"_"+k for k in "abc"]
    for x in data:
        for mask in (1, 2):
            assert sum(bool(x[k] & mask) for k in [a, b, c]) != 1

    def diff(x):
        return (x[b] >= 2)-(x[a] >= 2)

    def counts(items):
        return [sum(x[k] >= threshold for x in items) for threshold in (3, 2) for k in (a, b)]

    print(window, "hit intact E-old E-new B-old B-new discordant both-B",
          len(hit), len(data), *counts(data), sum(bool(diff(x)) for x in data),
          sum(bool(x[a] and x[b]) for x in data))
    print("  including all matches, own sign live", len(batch), *counts(hit),
          "both-live failures", len(batch)-len(data))
    if not data:
        return
    print("  activity mean %.4f" % mean(x[window+"_activity"] for x in data),
          "live codes", dict(Counter(x[window+"_live"] for x in hit)))
    contrast("new-old", [diff(x) for x in data], False)
    if window == "watch":
        return
    same = [x for x in data if x["old"] == x["new"]]
    other = [x for x in data if x["old"] != x["new"]]
    contrast("equal-count", [diff(x) for x in same], False)
    contrast("more-fewer", [diff(x)*(1 if x["new"] > x["old"] else -1) for x in other], True)
    print("  shared shortest routes, n and B-discordances", end="")
    for name, items in [("none", [x for x in data if not shared(x)]),
                        ("part", [x for x in data if shared(x) and x["D"] == x["L"]]),
                        ("all", [x for x in data if x["D"] > x["L"]])]:
        print(" ", name, len(items), sum(bool(diff(x)) for x in items), end="")
    print()
    if window == "size":
        print("  by length, n B-old B-new")
        for l in sorted({x["L"] for x in data}):
            items = [x for x in data if x["L"] == l]
            print("  ", l, len(items), *counts(items)[-2:])


def run(path, first, n):
    samples = {i: [] for i in (4, 16, 64)}
    costs = [0, 0, 0]
    with open(path) as src:
        rows = csv.DictReader(src)
        for i in range(first, first+n):
            for age in samples:
                x = {k: int(v) for k, v in next(rows).items()}
                assert (x["id"], x["age"]) == (i, age)
                launch = x["size"]*age
                assert 1+x["base"]-2*x["erased"] == launch
                if age == 64:
                    for j, key in enumerate(("base", "erased", "redraws")):
                        costs[j] += x[key]
                if x["options"]:
                    assert x["D"] >= x["L"] >= 4 and x["size_hit"]
                    assert x["steps"]-2*x["losses"] == 7*launch
                    assert not x["watch_hit"] or x["watch_ticks"] == 1
                    assert not x["local_hit"] or x["local_activity"] == 4
                    assert x["old"] > 0 and x["new"] > 0 and x["diff"] > 0
                    shared(x)
                    for j, key in enumerate(("steps", "losses", "retries")):
                        costs[j] += x[key]
                    for prefix in ("size", "local", "watch"):
                        live = x[prefix+"_live"]
                        assert live in (0, 1, 2, 4, 7)
                        for j, k in enumerate("abc"):
                            flag = x[prefix+"_"+k]
                            assert flag in (0, 2, 3)
                            assert not flag or live & (1 << j)
                else:
                    assert x["steps"] == 0
                samples[age].append(x)
        assert next(rows, None) is None
    for delay, all_rows in samples.items():
        data = [x for x in all_rows if x["options"]]
        print("delay", delay, "launches live equivalent distinct longer",
              n, sum(x["L"] > 0 for x in all_rows), sum(x["eq"] for x in all_rows),
              len(data), sum(x["L"] > 4 for x in data))
        if len(data) < 800 or (delay == 64 and sum(x["L"] > 4 for x in data) < .90*len(data)):
            print("coverage below target")
        for window in ("size", "local", "watch"):
            readouts(data, window, delay)
    print("steps merges redraws", *costs)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
