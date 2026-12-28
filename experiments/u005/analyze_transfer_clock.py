"""Compare renewal policies and forecast distances for U-005a.11."""
from collections import defaultdict
from pathlib import Path
import csv
import sys

import numpy as np


def read(path):
    assert (path/"done").is_dir()
    r, n, t, s, c, j, e = map(int, (path/"stop.txt").read_text().split())
    assert n == 1+s-c and t == s+c+j+e
    if r != 5:
        raise ValueError(f"{path}: incomplete clocks at {r}, n={n}, t={t}")
    epoch = np.loadtxt(path/"epochs.csv", delimiter=",", skiprows=1)
    assert epoch.shape == (5, 12)
    for row in epoch:
        assert row[2] == sum(row[3:7]) and row[7] == 1+row[3]-row[4] and row[8] >= row[7]-1
    assert epoch[0, 7] == 16384 and epoch[-1, 7] == n and epoch[-1, 2] == t
    assert np.array_equal(epoch[:, 0], np.arange(5)) and np.all(epoch[:, 11] == epoch[0, 11])
    clocks = np.loadtxt(path/"clock.csv", delimiter=",", skiprows=1, dtype=np.int64)
    clocks = clocks.reshape(5, 256, 3, 6)
    assert np.all(clocks[:, :, :, 0] == np.arange(5)[:, None, None])
    assert np.all(clocks[:, :, :, 1] == np.arange(256)[:, None])
    assert np.all(clocks[:, :, :, 2] == np.arange(3))
    degree = clocks[0, :, 0, 3]
    assert np.all(clocks[:, :, :, 3] == degree[:, None])
    assert np.all(clocks[0, :, :, 4:] == 0) and np.all(np.diff(clocks[:, :, :, 4:], axis=0) >= 0)
    k, m = clocks[:, :, :, 4], clocks[:, :, :, 5]
    assert np.array_equal(k[:, :, 0].sum(axis=1), epoch[:, 1])
    assert np.all(epoch[:, 1] >= 128*np.arange(5))
    rank = np.argsort(degree, kind="stable")
    values = dict(exposure=epoch[:, 10], n=epoch[:, 7], D=epoch[:, 9], rate=epoch[:, 11])
    for metric, data in (("A", k+m), ("K", k), ("M", m)):
        means = data.mean(axis=1)
        for i, policy in enumerate(("uniform", "min", "max")):
            values[metric+"_"+policy] = means[:, i]
        values[metric+"_policy"] = means[:, 2]-means[:, 1]
        values[metric+"_degree"] = (data[:, rank[-64:], 0].mean(axis=1)
                                    - data[:, rank[:64], 0].mean(axis=1))
    values["unread"] = (k[:, :, 0] == 0).mean(axis=1)
    values["K_residual"] = values["K_uniform"]-values["exposure"]
    values["R"] = epoch[:, 9]/epoch[0, 9]
    assert np.all(values["R"] > 0)
    for name, coeff in (("frozen", .32), ("initial", values["rate"])):
        err = np.exp(coeff*values["K_uniform"])/values["R"]-1
        values[name] = err
        values[name+"_abs"] = np.abs(err)
    return values, np.array([t, s+c, j, e])


def analyze(path, first, count):
    data = defaultdict(list)
    totals = np.zeros(4, dtype=np.int64)
    for i in range(first, first+count):
        values, ledger = read(path/str(i))
        totals += ledger
        for k, v in values.items():
            data[k].append(v)
    print("attempts/accepted/invalid/empty", *totals, "complete", count)
    with (path/"metrics.csv").open("w") as f:
        w = csv.writer(f)
        w.writerow("metric reading mean se median min max".split())
        for k, rows in data.items():
            x = np.stack(rows)
            assert np.isfinite(x).all()
            avg, se = x.mean(axis=0), x.std(ddof=1, axis=0)/np.sqrt(count)
            for j in range(5):
                w.writerow([k, j/2, avg[j], se[j], np.median(x[:, j]), x[:, j].min(), x[:, j].max()])
            if k in ("K_policy", "K_degree", "K_residual", "A_policy"):
                test = avg[-1] > 3*se[-1] if k == "A_policy" else abs(avg[-1]) <= 4*se[-1]
                print(k, avg[-1], se[-1], test)
            if k in ("initial", "frozen"):
                error = np.abs(avg[1:])+3*se[1:]
                print(k, "abs mean + 3se", error, (error < .05).all())
            if k == "initial_abs":
                med = np.median(x[:, 1:], axis=0)
                print(k, "medians", med, (med < .10).all())


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    analyze(Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
