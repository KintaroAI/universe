"""Matched first receipt and exposure at the same nominated tick."""
import csv
from math import sqrt
from pathlib import Path
import sys


def analyze(path, first, n):
    results = {}
    with Path(path).open() as f:
        for line in csv.DictReader(f):
            x = {k: int(v) for k, v in line.items()}
            key = x["id"], x["depth"], x["deadline"]
            assert key not in results
            assert x["exposed"] in (0, 1)
            assert x["exposed"] or x["ticks"] == x["deadline"]
            assert x["n"] == 2*x["depth"]+5+x["steps"]-2*x["merges"]
            assert not x["edge"] or (0 < x["ear"] < x["edge"] and
                                     0 < x["broad"] <= x["edge"])
            results[key] = x
    assert len(results) == 15*n
    print("depth tick exposed intact-ear intact-selected intact-broadcast silent-both-ways")
    totals = [0]*3
    for depth in (2, 16, 240):
        for j in (1, 2, 4, 8, 16):
            data = [results[i, depth, j] for i in range(first, first+n)]
            full = [x for x in data if not x["exposed"]]
            ear, edge, broad = (sum(bool(x[k]) for x in full) for k in ("ear", "edge", "broad"))
            silent = len(full)-broad
            print(depth, j, n-len(full), ear, edge, broad, silent)
            p = 3**(-j)
            if silent > n*p+4*sqrt(n*p*(1-p)):
                print("missed broadcast bound tolerance", depth, j)
            if j == 16:
                for index, k in enumerate(("steps", "merges", "redraws")):
                    totals[index] += sum(x[k] for x in data)
                a = edge/n
                b = (len(full)-edge)/n
                print("selected joint % and SE", round(100*a, 3), round(100*sqrt(a*(1-a)/(n-1)), 3))
                good = (a > .1 if depth == 2 else b > .95 if depth == 16 else b > .99)
                if not good:
                    print("missed selected forecast", depth)
                if depth >= 16 and broad-edge <= .95*n:
                    print("missed matched margin", depth)
    print("steps merges redraws", *totals)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    analyze(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
