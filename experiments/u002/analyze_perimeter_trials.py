"""U-002a.10. One paired observation per world, including all losses."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
from math import sqrt
from pathlib import Path
from statistics import mean, stdev
import sys

AGES = (1, 4, 16, 64, 256, 1024)


def read(path):
    assert (path/"done").is_dir()
    rows = {}
    with (path/"perimeter.csv").open() as src:
        reader = csv.DictReader(src)
        for a in AGES:
            x = rows[a] = {k: int(v) for k, v in next(reader).items()}
            assert (x["id"], x["age"]) == (int(path.name), a)
            assert x["n"] == a*rows[1]["n"] == 1+x["steps"]-2*x["merges"]
            assert rows[1]["steps"] <= 512 and x["steps"]-rows[1]["steps"] <= 8*x["n"]
            k = x["k"]
            assert x["peak"] >= max(4, k) and x["back16"] <= x["back8"]
            assert not x["back16"] or x["peak"] >= 16
            assert not x["back8"] or x["peak"] >= 8
            assert x["stop"] in range(4) and bool(k) == (not x["stop"]) == (not x["loss_at"])
            if k:
                assert 4 <= k == 4+x["insert"]-x["contract"]
                assert x["founders"] in range(5) and x["founders"]+x["new"] <= k
                assert x["L"] <= 2*x["D"]+1 <= k+1
                assert x["L"] >= 4 if x["sign"] else x["L"] == 0
                for d, total in [("D", "total"), ("U", "uniform"), ("B", "ball")]:
                    assert k*(k-1)//2 <= x[total] <= k*(k-1)//2*x[d]
                x["frac"] = x["new"]/k
                x["none"] = int(x["founders"] == 0)
                x["all"] = int(x["new"] == k)
                x["ratio"] = 2*x["D"]/k
            else:
                assert rows[1]["steps"] < x["loss_at"] <= x["steps"]
                assert not (x["L"] or x["D"] or x["U"] or x["B"])
            if a > 1:
                prev = rows[a//4]
                assert x["sign"] <= prev["sign"]
                if prev["stop"]:
                    assert x["stop"] == prev["stop"] and x["loss_at"] == prev["loss_at"]
                for key in ["steps", "merges", "redraws", "peak", "insert", "slide", "contract",
                            "sub", "back8", "back16"]:
                    assert x[key] >= prev[key]
        assert next(reader, None) is None
    return rows


def estimate(xs):
    return mean(xs), stdev(xs)/sqrt(len(xs)) if len(xs) > 1 else float("nan")


def run(folder, first, count):
    with ThreadPoolExecutor(12) as pool:
        data = list(pool.map(read, (folder/str(i) for i in range(first, first+count))))
    for a in AGES:
        current = [w[a] for w in data]
        alive = [r for r in current if r["k"]]
        both = [r for r in alive if r["sign"]]
        print("age", a, "tracks, signs, both, neither", len(alive), sum(r["sign"] for r in current),
              len(both), sum(not r["sign"] and not r["k"] for r in current))
        print("stop", sorted(Counter(r["stop"] for r in current).items()))
        if not alive:
            continue
        for key in ("k", "D", "ratio", "B", "U", "frac", "none", "all", "insert",
                    "contract", "slide", "sub"):
            print(key, "%.7f ± %.7f" % estimate([r[key] for r in alive]))
        for metric in ("total", "uniform", "ball"):
            print(metric, "%.6f" % mean(2*r[metric]/r["k"]/(r["k"]-1) for r in alive))
        if both:
            print("L", "%.6f ± %.6f" % estimate([r["L"] for r in both]))
    last = [w[1024] for w in data]
    final = [x for x in last if x["k"]]
    for level in (8, 16):
        print("hit, loss without hit, return", level, sum(r["peak"] >= level for r in last),
              sum(bool(r["stop"]) and r["peak"] < level for r in last),
              sum(r["back"+str(level)] for r in last))
    print("changes merges redraws", *[sum(r[k] for r in last) for k in ["steps", "merges", "redraws"]])

    def test(name, xs, ref=None):
        if len(xs) < 2:
            print(name, "no coverage")
            return
        m, se = estimate(xs)
        score = (abs(m)+3*se)/ref if ref else m-3*se
        ok = score < .10 if ref else score > 0
        print(name, len(xs), "%.7f ± %.7f score %.7f" % (m, se, score),
              "undersized" if 2*len(xs) < count else "pass" if ok else "failed")

    test("survival", [bool(x["k"])-.5 for x in last])
    test("sign-track", [x["sign"]-bool(x["k"]) for x in last])
    test("some founder", [.5-x["none"] for x in final])
    test("new majority", [x["frac"]-.5 for x in final])
    test("D-B", [x["D"]-x["B"] for x in final])
    test("U-D", [x["U"]-x["D"] for x in final])
    pairs = [(w[256], w[1024]) for w in data if w[1024]["k"]]
    test("D rise", [y["D"]-x["D"] for x, y in pairs])
    test("ratio fall", [x["ratio"]-y["ratio"] for x, y in pairs])
    if pairs:
        for key in ["D", "k"]:
            test("forecast "+key, [1.486*x[key]-y[key] for x, y in pairs],
                 mean(y[key] for x, y in pairs))


if __name__ == "__main__":
    run(Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
