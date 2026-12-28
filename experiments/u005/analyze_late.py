"""Match exposures by trial ID, keeping coalesced and open cases in the denominator."""
from pathlib import Path
import sys

import numpy as np

from analyze_forecast import moments, display


def load(path, first):
    a = np.loadtxt(path, delimiter=",", skiprows=1, dtype=np.int64)
    if a.shape != (1024*12, 11):
        raise ValueError("incomplete cohort")
    assert np.array_equal(a[:, 0], np.repeat(np.arange(first, first+1024), 12))
    assert np.all(a[:, 5] == 0), "exposure cap"
    assert np.all(a[:, 6] <= a[:, 4]) and np.all(a[:, 7] <= a[:, 4])
    return a


def main(folder, cohort, first):
    a, b = [load(folder/f"{cohort}-{h}.csv", first) for h in (3, 5)]
    assert np.array_equal(a[:, :4], b[:, :4])
    assert np.all(a[:, 4] <= b[:, 4])
    resolved = a[:, 7] > 0
    assert np.array_equal(a[resolved, 6:], b[resolved, 6:])
    sent = a[:, 6] > 0
    assert np.array_equal(a[sent, 6], b[sent, 6])
    assert np.array_equal(a[a[:, 1] == 0], b[b[:, 1] == 0])
    print("Caps 0. Maximum attempts", a[:, 4].max(), b[:, 4].max())
    print("p d eligible echoes3 echoes5 merged5 open5 mean3 mean5 late_only ruler5")
    for p in (80, 95):
        for d in (1, 2, 4, 6):
            use = (a[:, 1] == p) & (a[:, 2] == d) & (a[:, 3] == 1)
            s, t = a[use], b[use]
            small = (s[:, 7] > 0) & (s[:, 9] == 0)
            large = (t[:, 7] > 0) & (t[:, 9] == 0)
            late = large & ~small
            assert np.all(small <= large)
            early, full, extra = s[small, 8]/2, t[large, 8]/2, t[late, 8]/2
            def show(x):
                return display(x) if len(x) >= 2 else str(x.tolist())
            passed = False
            if len(full) >= 128:
                value, se = moments(full/d)
                passed = large.mean() >= .9 and abs(value-1)+3*se < .20
            print(p, d, len(s), len(early), len(full), t[:, 9].sum(), (t[:, 7] == 0).sum(),
                  show(early), show(full), show(extra), "PASS" if passed else "FAIL")
            if d == 4:
                increase, error = moments(late)
                frac, se = moments(large)
                passed = increase > 3*error and full.mean() > early.mean()
                if p == 95:
                    passed &= frac+3*se < .5
                print("primary", p, "paired increase", display(late),
                      "final", display(large), "PASS" if passed else "FAIL")


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2], int(sys.argv[3]))
