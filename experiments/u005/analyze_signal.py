"""Score all full graph histories, including trials still waiting at cutoff."""
from fractions import Fraction as F
from math import comb, sqrt
from pathlib import Path
import sys

import numpy as np

from check_signal import finite


def main(path, first):
    data = np.loadtxt(path, delimiter=",", skiprows=1, dtype=np.int32)
    n = 16384
    assert data.shape == (50*n, 7)
    worst = {True: 0, False: 0}
    failed = []
    print("shape p d forecast score se z delivered pending merged lower upper")
    for shape in (0, 1):
        for pct in (0, 50, 80, 95, 100):
            for d in (1, 2, 3, 4, 6):
                mask = (data[:, 1] == shape) & (data[:, 2] == pct) & (data[:, 3] == d)
                cell = data[mask]
                assert np.array_equal(cell[:, 0], np.arange(first, first+n))
                time, final, merge = cell[:, 4:].T
                assert np.all(time > 0) and np.all((merge == 0) | (final == 0))
                delivered = (final == 0).sum()
                if pct:
                    assert np.all((0 <= final) & (final <= 12) & (time <= 1024))
                    pending = (final > 0) & (final < 12)
                    assert np.all(time[pending] == 1024)
                    f = np.array(finite(F(pct, 100), 12), dtype=float)
                    expected = f[d]
                    values = f[final]
                    actual = values.mean()
                    se = values.std(ddof=1)/sqrt(n)
                else:
                    assert np.all((final == 0) | ((final == -1) & (time == 64)))
                    assert np.all(time <= 64) and merge.sum() == 0
                    pending = np.zeros(n, dtype=bool)
                    expected = sum(comb(64, j)*13**(64-j) for j in range(d, 65))/14**64
                    actual = delivered/n
                    se = sqrt(expected*(1-expected)/n)
                z = abs(expected-actual)/max(se, 1/n)
                worst[bool(pct)] = max(worst[bool(pct)], z)
                if z > 5:
                    failed.append((shape, pct, d))
                print(shape, pct, d, f"{expected:.7f} {actual:.7f} {se:.7f} {z:.3f}",
                      delivered, pending.sum(), merge.sum(),
                      f"{delivered/n:.6f} {(delivered+pending.sum())/n:.6f}")
    print("Worst scaled deviations, evolving and frozen",
          round(worst[True], 4), round(worst[False], 4))
    print("Failed cells", failed)
    return bool(failed)


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]), int(sys.argv[2])))
