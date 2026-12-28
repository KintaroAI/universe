"""Report eligible and censored counts before any complete-case estimate."""
from pathlib import Path
import sys

import numpy as np

from analyze_forecast import display, moments


def load(path, first):
    data = np.loadtxt(path, delimiter=",", skiprows=1, dtype=np.int64)
    assert data.shape == (8192*3*4, 11)
    print("capped graph counts", data[:, 5].sum()//4)
    assert not np.any(data[:, 5])
    results = {}
    for p in [0, 80, 95]:
        for d in [1, 2, 4, 6]:
            cell = data[(data[:, 1] == p) & (data[:, 2] == d)]
            assert np.array_equal(cell[:, 0], np.arange(first, first+8192))
            eligible, steps, _, arrival, end, ticks, merged, via = cell[:, 3:].T
            assert np.all((arrival == 0) | (eligible == 1))
            assert np.all((arrival <= steps) & (end <= steps))
            assert np.all((end == 0) == (ticks == -1))
            assert np.all((end == 0) | ((arrival > 0) & (end >= arrival)))
            assert np.all((end == 0) | (end > arrival) | (merged == 1))
            assert np.all((merged <= via) & (via <= (end > 0)))
            results[p, d] = cell[eligible == 1]
    return results


def main(path, first):
    cells = load(path, first)
    for d in (1, 2, 4, 6):
        ctl = cells[0, d]
        assert len(ctl) == 8192 and np.all(ctl[:, 7] > 0)
        print("calibration", d, "events", display(ctl[:, 7]), "ticks", display(ctl[:, 8]))
        for col, prediction in [(7, 28*d), (8, 2*d)]:
            estimate, se = moments(ctl[:, col])
            assert abs(estimate-prediction) <= 5*se
    print("p d eligible missing arrivals coalesced echoes open via_merge zero half_ticks ruler")
    for p in (80, 95):
        for d in (1, 2, 4, 6):
            cell = cells[p, d]
            received = cell[:, 6] > 0
            merged = cell[:, 9] == 1
            echo = (cell[:, 7] > 0) & ~merged
            via = (cell[:, 10] == 1) & echo
            ticks = cell[echo, 8]
            if len(ticks) >= 2:
                reading = display(ticks/2)
                mean, se = moments(ticks/(2*d))
                passed = (echo.mean() >= .90 and len(ticks) >= 128
                          and abs(mean-1)+3*se < .20)
            else:
                reading, passed = "-", False
            print(p, d, len(cell), 8192-len(cell), received.sum(), merged.sum(),
                  echo.sum(), (cell[:, 7] == 0).sum(), via.sum(), (ticks == 0).sum(),
                  reading, "PASS" if passed else "FAIL")
            if p == 95 and d == 4:
                a, sa = moments(received)
                b, sb = moments(echo)
                print("one-way", display(received), "return", display(echo),
                      "PASS" if a-3*sa > .11801 and b+3*sb < .50 else "FAIL")


if __name__ == "__main__":
    main(Path(sys.argv[1]), int(sys.argv[2]))
