"""Check echo partitions, common prefixes, receipt and the two ruler tests."""
from pathlib import Path
from math import exp, sqrt
import sys

import numpy as np


def load(path, first, count):
    data = np.genfromtxt(path, names=True, delimiter=",", dtype=None, encoding="utf8")
    data = data.reshape(count, 4)
    assert np.all(data["id"] == np.arange(first, first+count)[:, None])
    assert np.all(data["d"] == [1, 2, 4, 6])
    assert np.all(data["received"] <= data["attempts"])
    assert np.all(data["end"] <= data["attempts"])
    complete = data["end"] > 0
    joined = data["joined"] == 1
    assert np.all(data["received"][complete] > 0)
    assert np.all(data["end"][complete & ~joined] > data["received"][complete & ~joined])
    assert np.all(data["A"] >= data["K"]) and np.all((data["K"] >= 0) == complete)
    assert np.all(data["merge"][joined] == 1) and np.all(complete[joined])
    assert not data["received"][data["eligible"] == 0].any()
    return data


def compare(short, long):
    a = short[:len(long)]
    assert np.array_equal(a["eligible"], long["eligible"])
    assert np.array_equal(a["prep"], long["prep"])
    assert np.all(a["attempts"] <= long["attempts"])
    for k in ("received", "end"):
        expected = np.where(long[k] <= a["attempts"], long[k], 0)
        assert np.array_equal(expected, a[k])
    done = a["end"] > 0
    for k in ("K", "A", "joined", "merge"):
        assert np.array_equal(a[k][done], long[k][done])


def analyze(data, horizon):
    print("H", horizon, "caps", data["cap"][:, 0].sum(), "attempts incl prep",
          (data["attempts"]+data["prep"])[:, 0].sum(), "accepted", data["accepted"][:, 0].sum())
    open_mask = (data["eligible"] == 1) & (data["end"] == 0)
    assert np.all(data["H"][open_mask & (data["cap"] == 0)] >= horizon)
    print("d eligible arrived joined distinct via_merge open zero_K zero_A K/2 se pass A/2 se pass")
    for column in data.T:
        d = column["d"][0]
        x = column[column["eligible"] == 1]
        n = len(x)
        received = (x["received"] > 0).sum()
        joined = x["joined"].sum()
        finished = x[(x["end"] > 0) & (x["joined"] == 0)]
        c = len(finished)
        values = [d, n, received, joined, c, finished["merge"].sum(), n-c-joined,
                  (finished["K"] == 0).sum(), (finished["A"] == 0).sum()]
        for k in ("K", "A"):
            avg = se = float("nan")
            if c >= 2:
                avg = finished[k].mean()/2
                se = finished[k].std(ddof=1)/(2*sqrt(c))
            passed = c >= 128 and c >= .9*n and (abs(avg-d)+3*se)/d < .2
            values.extend([f"{avg:.5f}", f"{se:.5f}", passed])
        print(*values)
        if d == 4 and horizon == 3:
            tree = 1-2.5/exp(1)
            for k, limit, sign in [(received, tree, 1), (c, .5, -1)]:
                p = k/n
                se = sqrt(p*(1-p)/(n-1))
                print("contrast", p, se, limit, sign*(p-limit) > 3*se)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    root, first = Path(sys.argv[1]), int(sys.argv[2])
    validation = first == 20000
    short = load(root/f"{first}-3.csv", first, 4 if validation else 8192)
    long = load(root/f"{first}-5.csv", first, 4 if validation else 1024)
    compare(short, long)
    for data, horizon in ((short, 3), (long, 5)):
        analyze(data, horizon)
