"""Paired first returns, competing losses and differences in short access."""
from collections import Counter
import csv
from math import sqrt
from statistics import mean, stdev
import sys


def summarize(xs):
    return mean(xs), stdev(xs)/sqrt(len(xs))


def load(path, first, count):
    good = []
    tally = Counter()
    with open(path) as f:
        i = -1
        for i, r in enumerate(csv.DictReader(f)):
            assert None not in r
            x = {k: int(v) for k, v in r.items()}
            assert x["id"] == first+i and x["steps"] <= 512
            assert x["n"] == 1+x["steps"]-2*x["merges"]
            for k in ("steps", "merges", "redraws"):
                tally[k] += x[k]
            if not x["options"]:
                assert not any(val for k, val in x.items() if k.startswith(("sH", "eH", "sham")))
                continue
            assert x["sham"] in (-1, 1) and x["sH"] >= x["eH"]+1
            for a in "es":
                assert 0 <= x[a+"H"] <= x[a+"Z"]
                x[a+"p"] = x[a+"H"]/x[a+"Z"]
                assert 0 <= x[a+"cause"] <= 3
                assert bool(x[a+"cause"]) == bool(x[a+"repair"]) == bool(x[a+"ever64"])
                assert bool(x[a+"loss"]) != bool(x[a+"live64"])
                assert not x[a+"loss"] or 0 < x[a+"repair"] < x[a+"loss"] <= x[a+"steps"]
                assert x[a+"steps"]-2*x[a+"merges"] == 63*(x["n"]+1)
                assert x[a+"steps"] <= 512*(x["n"]+1)
                for k in ("steps", "merges", "redraws"):
                    tally[a+k] += x[a+k]
                seen, alive = 0, 1
                for j in ("2", "4", "16", "64"):
                    now, new, live, ever = [x[a+k+j] for k in ("now", "new", "live", "ever")]
                    assert 0 <= new <= now <= live <= alive and seen <= ever <= 1
                    assert now <= ever and ever+live >= 1
                    seen, alive = ever, live
                    x[a+"direct"+j] = ever*(x[a+"cause"] == 1)
                    x[a+"other"+j] = ever*(x[a+"cause"] != 1)
                    x[a+"swap"+j] = ever*(x[a+"cause"] == 2)
                    x[a+"else"+j] = ever*(x[a+"cause"] == 3)
            good.append(x)
        assert i+1 == count
    print("placed eligible", count, len(good), "steps", dict(tally))
    for k in ("steps", "merges", "redraws"):
        print("natural", k, tally[k]+tally["e"+k]+tally["s"+k])
    return good


def run(path, first, count, validate=False):
    sample = load(path, first, count)
    assert validate or (len(sample) >= max(2000, count//2))

    def contrast(k):
        return [x["s"+k]-x["e"+k] for x in sample]

    def test(name, xs, threshold=0):
        avg, se = summarize(xs)
        lo = avg-3*se
        status = "pass" if lo > threshold else "failed"
        if not se:
            status = "constant"
        print(name, "%.8f ± %.8f low %.8f" % (avg, se, lo), status)

    for k in ("H", "Z", "p"):
        print("means", k, *[mean(x[a+k] for x in sample) for a in "es"])
    print("per-change reversals", sum(t < 0 for t in contrast("p")))
    for j in ("2", "4", "16", "64"):
        print("age", j, "ever direct erase-inserted-other erase-else current new live")
        for a in "es":
            print(a, *[sum(x[a+k+j] for x in sample)
                       for k in ("ever", "direct", "swap", "else", "now", "new", "live")])
    test("initial probability", contrast("p"))
    test("repair four", contrast("ever4"), .05)
    test("direct", contrast("direct4"))
    test("direct excess", [a-b/2 for a, b in zip(contrast("direct4"), contrast("ever4"))])
    test("other", contrast("other4"))
    test("repair final", contrast("ever64"), .05)
    test("survival reduction", [-x for x in contrast("live64")])
    test("current", contrast("now64"))
    test("new", contrast("new64"))
    null, se = summarize([t*x["sham"] for t, x in zip(contrast("ever4"), sample)])
    print("sham %.8f ± %.8f" % (null, se), "flag" if abs(null) > 4*se else "ok")


if __name__ == "__main__":
    run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), len(sys.argv) == 5)
