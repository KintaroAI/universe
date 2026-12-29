"""U-002a.15. Verify crossings, paired losses on exclusion, and spatial forecasts."""
from concurrent.futures import ThreadPoolExecutor
import csv
from math import sqrt
from pathlib import Path
from statistics import mean, stdev
import sys


def read(path):
    with path.open() as f:
        return [{k: int(v) for k, v in r.items()} for r in csv.DictReader(f)]


def reference(base):
    checks = live = 0
    for tag, start, end, m in [("small", 3646, 3654, 4), ("full", 3654, 3658, 6)]:
        for i in range(start, end):
            control = read(base/("control-"+tag)/str(i)/"fan.csv")
            test = read(base/(tag+"-cpu")/str(i)/"ball.csv")
            assert len(test) == len(control) == m
            for x, y in zip(test, control):
                for key in ("id", "age", "n", "steps", "merges", "redraws", "sign"):
                    assert x[key] == y[key]
                if x["sign"]:
                    assert x["unique"] == y["unique"] and x["D"] == y["D"]
                    assert x["all"] == (y["new"] == y["unique"])
                    live += 1
                checks += 1
            print(i, test[-1]["marks"], test[-1]["unique"], test[-1]["n"])
    print("control", checks, "live", live)


def world(path):
    assert (path/"done").is_dir()
    rows = read(path/"ball.csv")
    assert rows[0]["sign"] and rows[0]["steps"] <= 512
    for j, x in enumerate(rows):
        n, g, r, h = (x[k] for k in ("n", "g", "r", "h"))
        assert x["id"] == int(path.name)
        assert n == 1+x["steps"]-2*x["merges"] == rows[0]["n"]*4**j
        assert x["steps"]-rows[0]["steps"] <= 8*n and x["age"] == 4**j
        assert not j or rows[j-1]["sign"] >= x["sign"]
        if not x["sign"]:
            assert not g and not x["marks"]
            continue
        assert x["marks"] > 0 and 0 <= x["old"] <= rows[0]["n"]
        assert 4 <= g <= x["best"] <= x["at"] <= h <= x["more"] <= n
        assert r == g//2 and r <= x["D"] < n and r <= x["home"]
        assert (r <= 4) == bool(x["four"]) and (r <= 8) == bool(x["eight"])
        assert x["at"] == (h if g % 2 == 0 else x["best"])
        assert x["four"] <= x["eight"] <= n
        assert not x["all"] or x["fresh"]
        assert j or (x["old"] == n and not x["fresh"] and not x["random"] and g == 4)
        for key in ("fresh", "random"):
            assert not x[key] or g <= x[key] <= n
    return rows


def stats(x):
    return mean(x), stdev(x)/sqrt(len(x)) if len(x) > 1 else 0


def run(folder, start, count, power):
    with ThreadPoolExecutor(16) as pool:
        rows = list(pool.map(world, (folder/str(i) for i in range(start, start+count))))
    assert all(len(x) == (power-6)//2+1 for x in rows)
    with folder.with_suffix(".csv").open("w") as dst:
        out = csv.DictWriter(dst, list(rows[0][0]))
        out.writeheader()
        for w in rows:
            out.writerows(w)
    for j in range(len(rows[0])):
        sample = [w[j] for w in rows if w[j]["sign"]]
        print("age", 4**j, "live", len(sample), "sites", sum(x["n"] for x in sample),
              "max marks", max(x["marks"] for x in sample))
        for keys in ["g r home D h best", "at more four eight old"]:
            print(*[k+" %.6f ± %.6f" % stats([x[k] for x in sample]) for k in keys.split()])
        print("all turnover, radius <=4, <=8", sum(x["all"] for x in sample),
              sum(x["r"] <= 4 for x in sample), sum(x["r"] <= 8 for x in sample))
        for k in ("fresh", "random"):
            yes = [x[k]-x["g"] for x in sample if x[k]]
            print(k, len(yes), "equal", yes.count(0), "extra length",
                  "%.6f ± %.6f" % stats(yes) if yes else "NA")
    print("steps merges redraws", *[sum(w[-1][k] for w in rows) for k in ("steps", "merges", "redraws")])

    def check(name, x, ref=None):
        avg, se = stats(x)
        score = (abs(avg)+3*se)/ref if ref else avg-3*se
        ok = score < .1 if ref else score > 0
        flag = "pass" if ok else "failed"
        if not se:
            flag = "constant"
        if len(x) < .8*count:
            flag = "coverage"
        print(name, len(x), "%.7f ± %.7f score %.7f" % (avg, se, score), flag)

    check("live", [w[-1]["sign"]-.9 for w in rows])
    check("no radius four", [(x["r"] > 4)-.9 for x in sample])
    check("home penalty", [x["home"]-x["r"] for x in sample])
    check("diameter", [.75*x["D"]-x["r"] for x in sample])
    pairs = [(w[-2], w[-1]) for w in rows if w[-1]["sign"]]
    for k in ("g", "h"):
        check("rise "+k, [y[k]-x[k] for x, y in pairs])
    check("fall fraction", [x["h"]/x["n"]-y["h"]/y["n"] for x, y in pairs])
    for k in ("g", "r", "home", "h"):
        check("forecast "+k, [1.486*x[k]-y[k] for x, y in pairs], mean(y[k] for _, y in pairs))
    check("new", [bool(x["fresh"])-.8 for x in sample])
    check("gain", [bool(x["fresh"])-x["all"]-.2 for x in sample])
    check("new-optimal", [(x["fresh"] == x["g"])-.5 for x in sample])
    check("excess misses", [(x["random"] == x["g"])-(x["fresh"] == x["g"]) for x in sample])


if __name__ == "__main__":
    if sys.argv[1] == "check":
        reference(Path(sys.argv[2]))
    else:
        run(Path(sys.argv[1]), *map(int, sys.argv[2:]))
