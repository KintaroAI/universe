"""World-level paired measurements of old distances and degree fluctuations."""
from collections import defaultdict
import csv
from math import exp, fsum, lgamma, log, log1p, sqrt
from statistics import mean, stdev
import sys


def stats(values):
    return mean(values), stdev(values)/sqrt(len(values))


def show(x):
    return "%.7f ± %.7f" % stats(x)


def integral(j, steps):
    # Independent step sizes in the middle of a rapidly decaying gamma density.
    h = 512/steps
    def term(t):
        return exp((j-1)*log(t)-t-lgamma(j)-j*log1p(1/t))
    return h*fsum(term((i+.5)*h) for i in range(steps))


def main(path, first, count):
    records = defaultdict(dict)
    ids = list(range(first, first+count))
    with open(path) as stream:
        for row in csv.DictReader(stream):
            r = {k: int(v) for k, v in row.items()}
            i, mode, j = r["id"], r["alt"], r["j"]
            assert i in range(first, first+count) and i not in records[mode, j]
            assert j == r["ticks"] and r["steps"] <= 32000000
            assert (r["hops"] > 0) == (r["buffer"] > 0 and not r["lost"])
            assert r["k"] != 0
            records[mode, j][i] = r
    for mode, schedule in ((0, (32, 64, 128)), (1, (0, 16, 64))):
        start = records[mode, schedule[0]]
        assert sorted(start) == ids
        eligible = [i for i in ids if start[i]["buffer"]]
        risk = mean(2*.6**start[i]["buffer"] for i in eligible)
        print(mode, "eligible", len(eligible), "of", count, "risk bound", risk)
        if mode:
            assert len(eligible) == count and all(r["hops"] == 8 and r["k"] == 1 for r in start.values())
        for j in schedule:
            group = records[mode, j]
            assert sorted(group) == ids
            intact = [i for i in eligible if not group[i]["lost"]]
            failure = [group[i]["lost"] for i in eligible]
            print(j, "D", show([group[i]["diameter"] for i in ids]), "lost", sum(failure),
                  "old hops", show([group[i]["hops"] for i in intact]),
                  "steps", sum(group[i]["steps"] for i in ids))
            if mode and j:
                tail = [int(group[i]["k"] > j) for i in eligible]
                p = integral(j, 32768)
                assert abs(p-integral(j, 65536)) < 1e-10
                m, se = stats(tail)
                fail, err = stats(failure)
                print("tail", show(tail), "predicted", p, "pass", abs(m-p) <= risk+4*se,
                      "risk pass", fail <= risk+4*err)
                lengths = [group[i]["k"] for i in intact]
                print("mean K", show(lengths), "SD", stdev(lengths))
        if mode:
            m, se = stats([group[i]["hops"] for i in intact])
            print("above 14", m-3*se > 14)
        else:
            print("coverage", len(eligible) > .95*count)
            m, se = stats(failure)
            print("protected", m+3*se < .05)
            wide = [group[i]["diameter"]-3*start[i]["diameter"] for i in ids]
            old = [1.5*start[i]["hops"]-group[i]["hops"] for i in intact]
            for tag, diff in (("diameter", wide), ("old", old)):
                m, se = stats(diff)
                print(tag, "margin", show(diff), m > 3*se)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main(sys.argv[1], *map(int, sys.argv[2:]))
