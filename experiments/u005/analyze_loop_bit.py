"""Binary detection and two launches of the same instrument."""
import csv
from statistics import mean, stdev
from math import sqrt
from pathlib import Path
import sys


def run(path, first, count):
    data = {}
    with Path(path).open() as f:
        for line in csv.DictReader(f):
            x = {k: int(v) for k, v in line.items()}
            key = x["id"], x["age"]
            assert key not in data and x["start"] <= 512
            assert x["size"]*x["age"] == 1+x["steps"]-2*x["merges"]
            assert x["steps"]-x["start"] <= 8*256*x["size"]
            assert x["early"] in (0, 2, 3) and x["late"] in (0, 2, 3)
            assert x["late"] <= x["early"] and (x["kept"] or not x["early"])
            data[key] = x
    assert len(data) == 4*count
    print("age same kept early-edge early-broadcast late-edge late-broadcast")
    for j in (4, 16, 64, 256):
        batch = [data[i, j] for i in range(first, first+count)]
        for x in batch:
            if j > 4:
                old = data[x["id"], j//4]
                assert old["kept"] >= x["kept"] and old["same"] >= x["same"]
                assert old["size"] == x["size"]
                assert not x["kept"] or old["early"] <= x["early"]
        print(j, sum(x["same"] for x in batch), sum(x["kept"] for x in batch),
              *(sum(x[k] >= b for x in batch) for k in ("early", "late") for b in (3, 2)))
    print("size range, mean", min(x["size"] for x in batch), max(x["size"] for x in batch),
          mean(x["size"] for x in batch))

    def test(label, vals):
        a, e = mean(vals), stdev(vals)/sqrt(len(vals))
        print(label, "%.3f ± %.3f" % (100*a, 100*e), "pass" if a > 3*e else "miss")

    test("kept - .75", [x["kept"]-.75 for x in batch])
    test("early B - .5", [(x["early"] > 0)-.5 for x in batch])
    test("early B - E", [int(x["early"] == 2) for x in batch])
    test("early B at 4 - late B", [(data[x["id"], 4]["early"] > 0)-(x["late"] > 0) for x in batch])
    test(".1 - late B", [.1-(x["late"] > 0) for x in batch])
    print("steps merges redraws", *(sum(x[k] for x in batch) for k in ("steps", "merges", "redraws")))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
