"""Forecast from the preparation only. Use independent graph-level comparisons."""
from pathlib import Path
import sys

import numpy as np

from analyze_forecast import display, moments, read


def load_branches(folder, first, prep):
    samples = []
    for i in range(first, first+128):
        rows = read(folder / f"{prep}-{i}.csv")
        if len(rows) != 16:
            raise ValueError(f"Incomplete branches {prep}-{i}")
        cols = {k: np.array([r[k] for r in rows]).reshape(4, 4) for k in rows[0]}
        assert np.all(cols["target"] == [0, 64, 256, 512])
        assert np.all(cols["future"].T == [80, 85, 90, 95])
        assert np.all(cols["ticks"] >= cols["target"])
        for k in cols.keys() - {"future"}:
            assert np.all(cols[k][:, 0] == cols[k][0, 0])
        assert cols["sites"][0, 0] == 4096 and cols["ticks"][0, 0] == 0
        assert np.all(cols["D"] > 0) and np.all(cols["S"] <= cols["D"])
        assert np.all(cols["M"] >= cols["D"]) and np.all(cols["S"] >= 0)
        samples.append(cols)
    return {k: np.array([e[k] for e in samples]) for k in samples[0]}


def rms(x):
    return np.sqrt(np.mean(x**2))


def bound(x):
    mean, se = moments(x)
    return abs(mean)+3*se


def summarize(d, prep):
    p = d["future"]/100
    h = (p*d["S"]-(1-p)*d["M"])/d["D"]
    c = d["ticks"]/256
    r = d["D"]/d["D"][:, :, :1]
    pred = np.exp(h[:, :, :1]*c)
    idx = 0 if prep == 80 else 3
    old = np.exp(h[:, idx:idx+1, :1]*c)
    print("preparation", prep, "max overshoot in individual ticks",
          (d["ticks"]-d["target"]).max(), "max sites", d["sites"].max())
    print("p C h_start h_end observed ± SE prediction err ± SE bound rms old_rms flat_rms")
    for k, future in enumerate([80, 85, 90, 95]):
        for j, reading in enumerate([0, .25, 1, 2]):
            if j == 0:
                continue
            y, forecast = r[:, k, j], pred[:, k, j]
            error, persist = y/forecast-1, y/old[:, k, j]-1
            passed = bound(error) < .10
            if abs(prep-future) == 15:
                passed &= rms(error) < rms(persist)
            result = ("PASS" if passed else "FAIL") if j == 2 else ""
            print(future, reading, f"{h[:, k, 0].mean():.5f} {h[:, k, j].mean():.5f}",
                  display(y), f"{forecast.mean():.5f}", display(error),
                  f"{bound(error):.5f} {rms(error):.5f} {rms(persist):.5f} {rms(y-1):.5f}",
                  result)
    expected = ((d["S"]+d["M"])/d["D"])[:, 0, 0]
    measured = np.log(r[:, -1, 2]/r[:, 0, 2])/.15
    error = measured/expected-1
    print("slope predicted", display(expected), "measured", display(measured),
          "error", display(error), "bound", round(bound(error), 5),
          "PASS" if bound(error) < .15 else "FAIL")


if __name__ == "__main__":
    for prep in (80, 95):
        summarize(load_branches(Path(sys.argv[1]), int(sys.argv[2]), prep), prep)
