"""Frozen comparisons at graph level. Distances include every original pair."""
import csv
from math import exp
from pathlib import Path
import sys

import numpy as np


KAPPA = 0.332783
PREDICT = np.array([
    exp(-3), exp(KAPPA), (1-KAPPA*exp(-3*(1-KAPPA)))/(1-KAPPA),
    (1-exp(-3*(1-KAPPA)))/((1-KAPPA)*(1-exp(-3))),
])


def read(path):
    with path.open() as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def load_trials(folder, first, pct):
    scores, epochs = [], []
    for i in range(first, first+128):
        path = folder / f"{pct}-{i}"
        rows = read(path / "epochs.csv")
        if len(rows) != 4:
            raise ValueError(f"Capped run {pct}-{i}, {len(rows)} recorded readings")
        col = {k: np.array([r[k] for r in rows]) for k in rows[0]}
        assert np.array_equal(col["reading"], np.arange(4))
        assert col["sites"][0] == 4096 and col["ticks"][0] == 0
        assert np.all(col["ticks"] >= 256*np.arange(4))
        assert np.all(np.diff(col["attempts"]) > 0) and np.all(col["D"] > 0)
        assert np.all(col["S"] >= 0) and np.all(col["S"] <= col["D"])
        assert np.all(col["M"] >= col["D"])
        epochs.append(col)
        hits = read(path / "hits.csv")
        if pct != 95:
            assert not hits
            continue
        assert len(set(r["peer"] for r in hits)) == len(hits) > 0
        assert all(r["peer"] in range(64) for r in hits)
        assert all(col["attempts"][0] < r["attempts"] <= col["attempts"][-1]
                   and 0 <= r["ticks"] <= col["ticks"][-1] for r in hits)
        d = col["D"]
        total = sum(r["D"] for r in hits)
        missing = 64-len(hits)
        scores.append([missing/64, d[1]/d[0], (total+missing*d[3])/(64*d[0]),
                       total/(len(hits)*d[0])])
    return {k: np.array([e[k] for e in epochs]) for k in epochs[0]}, np.array(scores)


def moments(a):
    return a.mean(axis=0), a.std(axis=0, ddof=1)/np.sqrt(len(a))


def display(a):
    x, se = moments(a)
    return f"{x:.6f} ± {se:.6f}"


def clocks(scores):
    mean, se = moments(scores)
    passed = abs(mean[0]-PREDICT[0]) <= .01
    passed &= np.all(abs(mean[1:]/PREDICT[1:]-1) <= .05)
    for j, name in enumerate(("missing", "ensemble", "capped", "completed")):
        print(name, f"prediction {PREDICT[j]:.6f}", display(scores[:, j]))
    for a, b, name in [(2, 1, "cap-ensemble"), (1, 3, "ensemble-completed")]:
        diff = scores[:, a]-scores[:, b]
        print(name, display(diff), f"positive in {sum(diff > 0)}/{len(diff)} trials")
        mean, se = moments(diff)
        passed &= mean > 3*se
    print("clock test", "PASS" if passed else "FAIL")


def rates(data, pct):
    p = pct/100
    d = data["D"]
    h = (p*data["S"]-(1-p)*data["M"])/d
    dc = np.diff(data["ticks"], axis=1)/256
    actual = d[:, 1:]/d[:, :-1]
    forecast = np.exp(h[:, :-1]*dc)
    return h, dc, actual, forecast


def report(data, pct):
    h, dc, actual, forecast = rates(data, pct)
    print("p", pct, "largest overshoot (total ticks)",
          int((data["ticks"]-256*np.arange(4)).max()))
    print("site count means", data["sites"].mean(axis=0), "max", data["sites"].max())
    print("h, actual, forecast, fractional error, |mean|+3SE, rms, rms_flat, rms_fit, wrong_sign")
    for j in range(3):
        def rms(pred):
            return np.sqrt(np.mean((actual[:, j]/pred-1)**2))
        pred = forecast[:, j]
        error = actual[:, j]/pred-1
        mean, se = moments(error)
        bound = abs(mean)+3*se
        fit = f"{rms(np.exp(KAPPA*dc[:, j])):.5f}" if pct == 95 else "-"
        wrong = np.sum((actual[:, j]-1)*(pred-1) <= 0)
        print(j, display(h[:, j]), display(actual[:, j]), display(pred), display(error),
              f"{bound:.6f} {rms(pred):.5f} {rms(1):.5f}", fit, wrong,
              "PASS" if bound < .10 else "FAIL")
    print("final h", display(h[:, 3]))


def main(folder, first):
    for p in (80, 95):
        data, scores = load_trials(folder, first, p)
        if p == 95:
            clocks(scores)
        report(data, p)


if __name__ == "__main__":
    main(Path(sys.argv[1]), int(sys.argv[2]))
