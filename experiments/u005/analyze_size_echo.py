"""Use population crossings for U-005a.14. Retain all eligible receivers."""
import csv
from pathlib import Path
import sys

import numpy as np

from analyze_fair_echo import compare, load


def stats(x):
    if len(x) < 2:
        return np.nan, np.nan
    return x.mean(), x.std(ddof=1)/np.sqrt(len(x))


def score(data, arm, horizon, writer):
    row = data[:, 0]
    total = row["attempts"]+row["prep"]
    assert np.all(total <= 8*horizon)
    assert np.all(row["accepted"] <= total)
    assert np.all(row["H"] <= horizon)
    assert np.all((row["H"]-(5 if arm == 64 else 1)-row["accepted"]) % 2 == 0)
    open_mask = (data["eligible"] == 1) & (data["end"] == 0) & (data["cap"] == 0)
    assert np.all(data["H"][open_mask] == horizon)
    assert np.array_equal(data["W"] < 0, data["end"] == 0)
    assert np.array_equal(data["W"] == 0, data["K"] == 0)
    if arm < 63:
        assert np.all(data["W"] == data["K"]) and not row["redraws"].any()
    else:
        assert np.array_equal(row["accepted"], total)
    print(arm, horizon, "caps attempts accepted redraws", row["cap"].sum(),
          total.sum(), row["accepted"].sum(), row["redraws"].sum())
    for col in data.T:
        d = col["d"][0]
        x = col[col["eligible"] == 1]
        finished = x[(x["end"] > 0) & (x["joined"] == 0)]
        n, c = len(x), len(finished)
        result = [arm, horizon, d, n, (x["received"] > 0).sum(), x["joined"].sum(), c,
                  (finished["K"] == 0).sum(), (finished["A"] == 0).sum()]
        for name in ("K", "W"):
            m, se = stats(finished[name]/2)
            passed = not row["cap"].any() and c >= 128 and c >= .9*n and (abs(m-d)+3*se)/d < .2
            result.extend([m, se, int(passed)])
        writer.writerow(result)
        if d == 4:
            print("eligible received joined distinct zero", *result[3:8])


def analyze(folder, first):
    short = {}
    with (folder/f"results-{first}.csv").open("w") as output:
        writer = csv.writer(output)
        writer.writerow("arm target d eligible received joined distinct zeroK zeroA K2 Kse Kpass W2 Wse Wpass".split())
        for arm in (61, 62, 63, 64):
            prefix = folder/f"{arm}-{first}"
            a = load(str(prefix)+"-16384.csv", first, 4 if first == 3040 else 4096)
            b = load(str(prefix)+"-65536.csv", first, 4 if first == 3040 else 1024)
            compare(a, b)
            done = a["end"][:len(b)] > 0
            assert np.array_equal(a["W"][:len(b)][done], b["W"][done])
            score(a, arm, 16384, writer)
            score(b, arm, 65536, writer)
            short[arm] = a[:, 2]
    for arm in (61, 64):
        a, b = short[arm], short[63]
        both = (a["eligible"] == 1) & (b["eligible"] == 1)
        delta = (a["received"] > 0).astype(int)-(b["received"] > 0)
        avg, se = stats(delta[both])
        print(arm, "minus uniform", both.sum(), avg, se,
              avg > 3*se if arm == 61 else abs(avg)+3*se < .05)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    analyze(Path(sys.argv[1]), int(sys.argv[2]))
