"""Exact finite Fourier control for lazy random walks on periodic grids."""
import csv
import sys
from math import log2, sqrt

import numpy as np


def expected(d):
    side = {1: 4096, 2: 256, 3: 128}[d]
    values = np.cos(2*np.pi*np.arange(side)/side)/(2*d)
    modes = np.array([.5])
    for _ in range(d):
        modes = (modes[:, None] + values[None, :]).ravel()
    for _ in range(13):
        yield modes.mean()
        modes *= modes


def audit(path):
    with open(path) as src:
        cases = list(csv.DictReader(src))
    assert [int(row["kind"]) for row in cases] == [1, 2, 3]
    for row in cases:
        d, walks = int(row["kind"]), int(row["walks"])
        prediction = list(expected(d))
        residuals = []
        for i, prob in enumerate(prediction):
            hits = int(row[f"t{1<<i}"])
            se = sqrt(walks*prob*(1-prob))
            error = abs(hits-walks*prob)
            if error > max(5*se, 5):
                raise ValueError((d, 1<<i, hits, prob, se))
            residuals.append(error/se)
        slopes = [-2*log2(prediction[j+1]/prediction[j]) for j in (4, 5, 6)]
        if max(abs(d-s) for s in slopes) > .2:
            raise ValueError((d, slopes))
        print(f"{d}D max residual / SE {max(residuals):.4f}, slopes",
              ", ".join(f"{s:.4f}" for s in slopes))


if __name__ == "__main__":
    audit(sys.argv[1])
