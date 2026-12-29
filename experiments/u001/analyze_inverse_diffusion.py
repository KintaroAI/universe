"""Apply the U-001e.05 walk and ball tests to U-001e.06."""
from pathlib import Path
import sys

import numpy as np

from analyze_diffusion import load_trials, mean_se, score


def analyze(folder, first):
    configurations = [(p, 1 << k) for p in range(61, 65) for k in (16, 18, 20)]
    data = load_trials(folder, first, configurations)
    totals = np.zeros((4, 3), dtype=np.int64)
    for trial in range(first, first+32):
        rows = np.loadtxt(folder/str(trial)/"ledger.csv", delimiter=",", skiprows=1, dtype=np.int64)
        assert rows.shape == (12, 7)
        for (code, n), row in zip(configurations, rows):
            arm, i, size, steps, splits, merges, redraws = row
            assert (arm, i, size) == (code, trial, n)
            assert (5 if code == 64 else 1)+splits-merges == n
            assert splits+merges <= steps <= 8*(1 << 20)
            assert (code < 63 and not redraws) or (code >= 63 and steps == splits+merges)
            if n == 1 << 20:
                totals[code-61] += (steps, splits+merges, redraws)
    _, p = score(folder, data)
    for i in p:
        print(i, "steps accepted redraws", *totals[i-61], "return64", *mean_se(p[i]))
    d, e = mean_se(p[63]-p[61])
    print("uniform minus original", d, e, d > 3*e)
    d, e = mean_se(p[64]-p[63])
    diff = (abs(d)+3*e)/p[63].mean()
    print("neutral minus uniform", d, e, "relative score", diff, diff < .05)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    analyze(Path(sys.argv[1]), int(sys.argv[2]))
