"""Graph-level statistics for U-002a.09. No subgroup exclusions."""
import csv
from math import sqrt
from statistics import mean, stdev
import sys


def score(key, values, cutoff=0, limit=False):
    m, se = mean(values), stdev(values)/sqrt(len(values))
    good = abs(m)+3*se < cutoff if limit else m-3*se > cutoff
    print(key, "%.7f ± %.7f" % (m, se), "pass" if good else "failed")


def analyze(path, first, count):
    with open(path) as src:
        reader = csv.DictReader(src)
        groups = {n: [] for n in (256, 1024, 4096, 16384)}
        for i in range(first, first+count):
            for n in groups:
                x = {k: int(v) for k, v in next(reader).items()}
                assert (x["id"], x["n"]) == (i, n)
                assert x["steps"] <= 8*16384 and 1+x["steps"]-2*x["merges"] == n
                assert 0 <= x["bare"] <= x["visible"] <= x["b"] <= x["m"]-n+1
                assert x["m"]-n+1-x["b"] <= x["T"]
                assert 0 <= x["four"] <= x["square"] <= x["short8"] <= x["multiple"] <= n
                assert x["four"] <= x["eight"] <= x["short8"]
                groups[n].append(x)
        assert next(reader, None) is None

    def ratios(n, k, den="n"):
        return [r[k]/r[den] for r in groups[n]]

    def delta(left, right):
        return [a-b for a, b in zip(left, right)]

    print("n zeros, part misses, max part / bare deficit, means b/n, multiple, 4, 8, bare 4, bare 8")
    for n, rows in groups.items():
        print(n, sum(x["b"] == 0 for x in rows), sum(x["visible"] < x["b"] for x in rows),
              *[max(x["b"]-x[k] for x in rows) for k in ["visible", "bare"]],
              *["%.6f" % mean(ratios(n, k)) for k in ["b", "multiple", "square", "short8", "four", "eight"]])
    assert all(x["b"] for x in groups[n])
    a, b = [ratios(n, k, "b") for k in ("visible", "bare")]
    score("rank share", a, .99)
    score("rank gain", delta(a, b))
    score("square", ratios(n, "square"), .25)
    score("eight", ratios(n, "short8"), .50)
    score("square gain", delta(ratios(n, "square"), ratios(n, "four")))
    score("change", delta(ratios(n, "square"), ratios(n//4, "square")), .02, True)
    print("steps merges redraws", *[sum(x[k] for x in groups[n]) for k in ["steps", "merges", "redraws"]])


if __name__ == "__main__":
    analyze(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
