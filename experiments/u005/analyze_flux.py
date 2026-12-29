"""Audit all U-005b.02 certificates and count whole-graph failures."""
from collections import Counter
from fractions import Fraction
import sys

import numpy as np


def analyze(path, first, count):
    data = np.genfromtxt(path, delimiter=",", names=True, dtype=np.int64).reshape(count, 2, 4)
    assert (data["id"] == np.arange(first, first+count)[:, None, None]).all()
    assert (data["pure"] == np.arange(2)[:, None]).all()
    assert (data["n"] == [127, 4096, 16384, 65536]).all()
    assert (data["n"] == 5+data["t"]-2*data["merges"]).all()
    assert data["t"].max() <= 8*65536 and (np.diff(data["t"], axis=-1)>0).all()
    assert (data[:, 1]["merges"] == 0).all() and (data[:, 1]["redraws"] == 0).all()
    assert (data["p"] >= 0).all() and (data["q"] > 0).all()
    assert (np.gcd(data["p"], data["q"]) == 1).all()
    assert ((data["p"] == 0) | ((data["boundary"] > 0) &
            (data["sites"] > 0) & (data["sites"] < data["n"]))).all()
    assert (data["boundary"] % data["q"] == 0).all()
    assert (data[:, 1]["p"] <= data[:, 1]["q"]).all()
    assert ((data["leaves"] == 0) | (data["p"] >= 3*data["q"])).all()
    for arm in range(2):
        print("pure", arm, "steps/redraws", *(data[:, arm, -1][f].sum() for f in ("t", "redraws")))
        for d in data[:, arm].T:
            failed = d["p"] > d["q"]
            bare = d["leaves"] == 0
            ratios = d["p"]/d["q"]
            lo = failed.mean()-3*failed.std(ddof=1)/np.sqrt(count)
            print(d["n"][0], "fail", failed.sum(), "no leaves", (failed & bare).sum(), "/", bare.sum(),
                  "median max", np.median(ratios), ratios.max(), "lower", lo, "pass", lo>.5 if not arm else
                  not failed.any())
        print(Counter(str(Fraction(int(r["p"]), int(r["q"]))) for r in data[:, arm, -1]))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    analyze(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
