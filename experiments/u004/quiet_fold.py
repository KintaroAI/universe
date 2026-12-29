"""U-004c.03. Check a prediction of bounded energy after local redistribution."""

from concurrent.futures import ProcessPoolExecutor
from functools import partial

import numpy as np

from analyze_tail import energy, field, offset, samples
from check_quiet_fold import FILTER, UP, ZERO, convolve
from lattice_reference import Reference
from wave_cases import require


def run():
    # One count per unit time. Rate 2 in one of two half-steps.
    base = ({ZERO: 2}, {UP: 2})
    kernel = {x: value/8 for x, value in FILTER.items()}
    filtered = tuple(convolve(row, kernel) for row in base)
    sites = [ZERO, UP, (6, 5, 4), (12, 12, 12)]
    inputs = sorted(set(filtered[0]) | set(filtered[1]))
    order = sorted({offset(x, y) for x in inputs for y in sites+inputs})
    print("offsets", len(order), flush=True)
    with ProcessPoolExecutor(max_workers=6) as pool:
        bank = dict(zip(order, map(np.array, pool.map(
            partial(samples, count=3076), order))))
    worst, stat = 0., 0.
    ref = Reference(7, 96)
    for x in sites:
        p = field(base, x, bank)
        measured = field(filtered, x, bank)
        original = np.zeros(len(p))
        for u, row in zip([0, 2], base):
            original[u::4] = row.get(x, 0)
        expected = .5*(p[:3072]+p[2:3074])-original[1:3073]/8
        worst = max(worst, np.max(abs(measured[1:3073]-expected)))
        if x in (ZERO, UP):
            continue
        def value(h):
            return sum(v*ref.potential(offset(t, x))/4 for row in h for t, v in row.items())
        stat = max(stat, abs(float(value(filtered)/value(base)-1)))
    print("wave identity", worst, "static exterior", stat)
    require(worst < 1e-9 and stat < 1e-9, "identity")
    for history, lo, hi in [(base, 1.9, 2.1), (filtered, .98, 1.02)]:
        result = energy(history, bank)
        ratio = result[3071]/result[1535]
        print("energy", *(float(result[t-1]) for t in (384, 768, 1536, 3072)),
              "final ratio", ratio)
        require(lo <= ratio <= hi, "work")


if __name__ == "__main__":
    run()
