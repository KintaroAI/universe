"""Finite return law, unconditional cell probabilities and movement checks."""
from pathlib import Path
import sys

import numpy as np

from analyze_forecast import moments, display


def prediction(limit=1024):
    # Pending mass outside the nine cells can never re-enter them.
    live = np.zeros((3, 3))
    live[0, 0] = 1
    done = np.zeros_like(live)
    pending = 1.
    for t in range(limit):
        m = 5+2*t
        done += live/m
        new = live*(1-3/m)
        new[1:, :] += live[:-1, :]/m
        new[:, 1:] += live[:, :-1]/m
        live = new
        pending *= 1-1/m
    return np.r_[done.ravel(), 1-pending-done.sum(), pending]


def main(path, first):
    expected = prediction()
    print("Returned cells 00,01,02,10,11,12,20,21,22,other,unfinished")
    print("probabilities", np.round(expected, 7))
    data = np.loadtxt(path, delimiter=",", skiprows=1, dtype=np.int64)
    n = 65536
    assert data.shape == (n*2, 6)
    bad = []
    for mobile in (0, 1):
        ids, _, stop, a, b, moves = data[data[:, 1] == mobile].T
        assert np.array_equal(ids, np.arange(first, first+n))
        assert np.all((stop >= 0) & (stop <= 1024))
        assert np.all(a+b <= np.where(stop, stop-1, 1024))
        assert mobile or not np.any(moves)
        if mobile and (moves > 0).mean() < .10:
            bad.append("insufficient motion")
        cells = np.where(stop == 0, 10, np.where((a < 3) & (b < 3), 3*a+b, 9))
        observed = np.bincount(cells, minlength=11)
        z = abs(observed-n*expected)/np.maximum(np.sqrt(n*expected*(1-expected)), 1)
        print("mobile", mobile, "counts", observed, "largest scaled deviation", round(z.max(), 4))
        print("A", display(a), "B", display(b), "A-B", display(a-b))
        print("moved", (moves > 0).sum(), "total hops", moves.sum(), "largest", moves.max())
        if mobile:
            print("A-B conditioned on movement", display((a-b)[moves > 0]),
                  "none", display((a-b)[moves == 0]))
        # Negative control. Two observers tracking the same contact as A
        # have identical readings. Their (0,1) cell must be empty.
        impossible = expected[1]
        print("conditional distinct readings among returns", np.mean(a[stop > 0] != b[stop > 0]),
              "shared A clocks 01 observed 0 vs", round(n*impossible, 2))
        assert n*impossible > 5*np.sqrt(n*impossible*(1-impossible))
        mean, se = moments(a-b)
        if abs(mean) > 5*se or z.max() > 5:
            bad.append(mobile)
    print("failed", bad)
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]), int(sys.argv[2])))
