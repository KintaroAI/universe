"""Compare finite exposure with both a paired control and its infinite limit."""
from fractions import Fraction as F
from pathlib import Path
import sys

import numpy as np

from analyze_forecast import moments, display
from check_signal import eventual


def load(path, first):
    raw = np.loadtxt(path, dtype=np.int32, delimiter=",", skiprows=1)
    assert raw.shape == (8192*12, 14)
    print("incomplete", raw[:, 7].sum(), "max attempts", raw[:, 4].max())
    if raw[:, 7].sum():
        raise ValueError("Incomplete diagnostic horizon")
    assert np.all((raw[:, 8::2] >= 0) & (raw[:, 8::2] <= 3))
    assert np.all((raw[:, 9::2] == 0) | (raw[:, 8::2] > 0))
    result = {}
    for shape in (0, 1):
        for pct in (80, 95, 100):
            for share in (0, 1):
                cell = raw[(raw[:, 1] == shape) & (raw[:, 2] == pct) & (raw[:, 3] == share)]
                assert np.array_equal(cell[:, 0], np.arange(first, first+8192))
                result[shape, pct, share] = cell
    return result


def main(path, first):
    data = load(path, first)
    print("shape p d tree_limit transfer(H=1,2,3) sharing(H=1,2,3) paired difference, nonmerge")
    failed = []
    for shape in (0, 1):
        for pct in (80, 95, 100):
            for d in (2, 4, 6):
                limit = eventual(F(pct, 100), d)
                arrivals = []
                values = []
                for rule in (0, 1):
                    cell = data[shape, pct, rule]
                    t = cell[:, d+6]
                    values.extend(f"{np.mean((t > 0) & (t <= h)):.5f}" for h in [1, 2, 3])
                    arrivals.append((t > 0).astype(float))
                plain, shared = arrivals
                paired = shared-plain
                nonmerge = shared-data[shape, pct, 1][:, d+7]
                print(shape, pct, d, f"{limit:.6f}", *values, display(paired), display(nonmerge))
                a, sa = moments(plain)
                b, sb = moments(shared)
                delta, sd = moments(paired)
                if a-limit > 5*max(sa, 1/len(plain)):
                    failed.append(("control", shape, pct, d))
                if pct == 95 and d == 4:
                    if not (b-limit > 3*sb and delta > 3*sd):
                        failed.append(("primary", shape))
                    print("primary", shape, display(plain), display(shared),
                          "excess SE", round((b-limit)/sb, 2), "paired SE", round(delta/sd, 2))
    print("Failed checks", failed)
    return bool(failed)


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]), int(sys.argv[2])))
