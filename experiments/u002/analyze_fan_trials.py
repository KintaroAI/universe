"""U-002a.12. Compare policies, surviving response rows and whole-family spread."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
from math import sqrt
from pathlib import Path
from statistics import mean, stdev
import sys


def load(path):
    with path.open() as src:
        return [{k: int(v) for k, v in r.items()} for r in csv.DictReader(src)]


def check(x):
    a, n = x["id"], x["age"]
    p, t, k = x["pieces"], x["total"], x["unique"]
    assert a >= 0 and x["n"] == 1+x["steps"]-2*x["merges"]
    assert t-2*p == 2+x["added"]-x["shorter"]-x["dropped"]
    assert 4*p <= t and x["longest"] <= k <= t and 0 <= x["new"] <= k
    assert 0 <= x["branches"] <= x["chords"]
    assert bool(x["stop"]) == bool(x["loss_at"])
    assert 0 <= x["sign"] <= x["initial"] <= x["rank"] <= x["old"]
    assert x["rank"] <= p-x["zero"] and x["all_long"] <= x["matches"] <= p-x["zero"]
    assert not x["matches"] or x["initial"]
    assert not x["all_long"] or x["initial"]
    x["original"] = int(not x["stop"])
    x["family"] = int(p > 0)
    x["all"] = int(p > 0 and k == x["new"])
    x["match"] = int(x["matches"] > 0)
    x["blank"] = int(x["zero"] > 0)
    assert x["original"] <= x["triangle"] <= x["family"]
    if x["triangle"]:
        assert p == 1 and not x["branches"]
    if x["original"]:
        assert not x["chords"] and x["initial"] == x["all_long"]
    if p:
        assert x["D"] > 0 and k >= 4
        assert k*(k-1)//2 <= x["pairs"] <= k*(k-1)//2*x["D"]
        x["fresh"] = x["new"]/k
    else:
        assert x["D"] == x["pairs"] == 0
    assert n > 1 or x["sign"] == x["initial"] == x["all_long"] == x["family"] == 1


def reference(folder, tag, first, end):
    checks = 0
    for i in range(first, end):
        old = load(folder/("control-"+tag)/str(i)/"perimeter.csv")
        new = load(folder/(tag+"-cpu")/str(i)/"fan.csv")
        assert len(old) == len(new) == (4 if tag == "small" else 6)
        for x, y in zip(old, new):
            check(y)
            for k in ("id", "age", "n", "steps", "merges", "redraws", "sign", "stop", "loss_at"):
                assert x[k] == y[k]
            if not x["stop"]:
                assert x["k"] == y["total"] and x["D"] == y["D"]
                assert x["total"] == y["pairs"] and x["new"] == y["new"]
                assert x["insert"] == y["added"] and x["contract"] == y["shorter"]
            checks += 1
    print(tag, checks, "comparisons passed")


def world(dirname):
    assert (dirname/"done").is_dir()
    rows = load(dirname/"fan.csv")
    out = {}
    for j, r in enumerate(rows):
        assert r["id"] == int(dirname.name) and r["age"] == 4**j
        assert r["n"] == rows[0]["n"]*4**j
        assert rows[0]["steps"] <= 512 and r["steps"]-rows[0]["steps"] <= 8*r["n"]
        check(r)
        if j:
            prev = rows[j-1]
            for key in ["sign", "initial", "old", "original", "triangle", "family"]:
                assert r[key] <= prev[key]
            for key in ["added", "shorter", "dropped", "chords", "branches"]:
                assert r[key] >= prev[key]
        out[r["age"]] = r
    return out


def stats(xs):
    return mean(xs), stdev(xs)/sqrt(len(xs)) if len(xs) > 1 else float("nan")


def analyze(folder, first, count, power):
    with ThreadPoolExecutor(16) as pool:
        data = list(pool.map(world, (folder/str(i) for i in range(first, first+count))))
    for w in data:
        assert sorted(w) == [4**j for j in range((power-6)//2+1)]
    with folder.with_suffix(".csv").open("w") as dst:
        fields = list(data[0][1])
        writer = csv.DictWriter(dst, fields)
        writer.writeheader()
        for w in data:
            writer.writerows(w.values())

    for age in data[0]:
        batch = [w[age] for w in data]
        active = [x for x in batch if x["family"]]
        pos = [x for x in batch if x["initial"]]
        many = [x for x in active if x["pieces"] > 1]
        print("age", age, "original triangle family all_new old_sign nonzero match longest",
              *[sum(x[k] for x in batch) for k in (
                  "original", "triangle", "family", "all", "sign", "initial", "match", "all_long")])
        print("  ever split, many, with blank, whole rank>1, max pieces, unique if all-new",
              sum(x["branches"] > 0 for x in batch), len(many), sum(x["blank"] for x in many),
              sum(x["rank"] > 1 for x in active), max(x["pieces"] for x in batch),
              sum(x["all"] and x["original"] for x in batch))
        print("  mean live", *(k+" %.5f ± %.5f" % stats([x[k] for x in active])
                               for k in ["pieces", "longest", "total", "unique", "fresh", "D"]))
        print("  counts", sorted(Counter(x["pieces"] for x in active).items()))
    print("steps merges redraws", *[sum(x[k] for x in batch) for k in ("steps", "merges", "redraws")])

    def test(name, xs, ref=None, multiple=False):
        threshold = 50 if multiple else .8*count
        if len(xs) < 2:
            print(name, "insufficient", len(xs))
            return
        avg, se = stats(xs)
        score = (abs(avg)+3*se)/ref if ref else avg-3*se
        ok = score < .1 if ref else score > 0
        state = "pass" if ok else "failed"
        if not se:
            state = "constant"
        if len(xs) < threshold:
            state = "undersized"
        print(name, len(xs), "%.7f ± %.7f score %.7f" % (avg, se, score), state)

    test("family", [x["family"]-.9 for x in batch])
    test("gain", [x["family"]-x["original"]-.2 for x in batch])
    test("triangle", [x["triangle"]-.8 for x in batch])
    test("extra", [x["family"]-x["triangle"] for x in batch])
    test("turnover", [x["all"]-.1 for x in batch])
    test("more", [x["all"]*(1-x["original"]) for x in batch])
    test("nonzero", [x["initial"]-.9 for x in batch])
    test("match", [x["match"]-.95 for x in pos])
    test("all longest", [x["all_long"]-.9 for x in pos])
    test("blank", [x["blank"]-.5 for x in many], multiple=True)
    for key in ("D", "total"):
        pairs = [(w[age//4][key], w[age][key]) for w in data if w[age]["family"]]
        if pairs:
            test(key, [1.486*x-y for x, y in pairs], mean(y for _, y in pairs))


if __name__ == "__main__":
    if sys.argv[1] == "check":
        reference(Path(sys.argv[2]), "small", 3634, 3642)
        reference(Path(sys.argv[2]), "full", 3642, 3646)
    else:
        analyze(Path(sys.argv[1]), *map(int, sys.argv[2:]))
