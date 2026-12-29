"""U-002a.08. Exact rank lengths and graph-level forecasts."""
from collections import defaultdict
import csv
from math import sqrt
from pathlib import Path
from statistics import mean, stdev
import sys


def stats(x):
    return mean(x), stdev(x)/sqrt(len(x))


def show(x):
    return "%.6f ± %.6f" % stats(x)


def main(path, first, count):
    folder = Path(path)
    ids = list(range(first, first+count))
    assert sorted(int(p.name) for p in folder.iterdir() if p.is_dir()) == ids
    data = defaultdict(dict)
    ages = (1, 4, 16, 64, 256)
    for i in ids:
        assert (folder/str(i)/"done").is_dir()
        with open(folder/str(i)/"profile.csv") as f:
            rows = csv.reader(f)
            next(rows)
            for raw in rows:
                trial, age, n, steps, merges, redraws, diameter, distance, rank, *lengths = map(int, raw)
                assert i == trial and age in ages and i not in data[age]
                assert n == age*63 == 1+steps-2*merges and steps <= 8*16128
                assert lengths == sorted(lengths) and rank == len(lengths)
                assert not rank or (4 <= lengths[0] <= lengths[-1] <= 2*diameter+1)
                row = dict(rank=rank, steps=steps, merges=merges, redraws=redraws,
                           diameter=diameter, current=distance/(n*(n-1)))
                if rank:
                    row.update(low=lengths[0], half=lengths[(rank-1)//2], high=lengths[-1])
                data[age][i] = row
    for age in ages:
        current = data[age]
        assert sorted(current) == ids
        live = [i for i in ids if current[i]["rank"]]
        assert len(live) >= .95*count
        drops = 0
        if age > 1:
            for i in ids:
                last, now = data[age//4][i], current[i]
                assert last["rank"] >= now["rank"] and last["steps"] < now["steps"]
                if last["rank"] > now["rank"]:
                    drops += 1
                    assert now["merges"]-last["merges"] >= last["low"]-3
        print("age", age, "positive", len(live), "worlds losing rank", drops)
        for key in ("rank", "low", "half", "high", "current", "diameter"):
            print(key, show([current[i][key] for i in live if key in current[i]]))
    print("no final rank loss", drops == 0)
    for key, factor in (("low", 1), ("half", 1.486), ("current", 1.486)):
        diff = [data[256][i][key]-factor*data[64][i][key] for i in live]
        m, se = stats(diff)
        score = (abs(m)+3*se)/mean(data[256][i][key] for i in live)
        print("prediction", key, show(diff), "score", score,
              "pass", m > 3*se if key == "low" else score < .10)
    above = [float(data[256][i]["low"] > 8) for i in live]
    m, se = stats(above)
    print("minimum above 8", sum(above), show(above), "pass", m-3*se > .70)
    for key in ("steps", "merges", "redraws"):
        print(key, sum(row[key] for row in data[256].values()))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main(sys.argv[1], *map(int, sys.argv[2:]))
