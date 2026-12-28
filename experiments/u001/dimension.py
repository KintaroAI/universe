"""U-001c. Measure ball growth from adjacency and calibrate on known graphs."""

import argparse
import csv
from math import comb, log2


def ball_counts(neighbors, origin, last):
    """Number of distinct reachable sites up to each hop, including the origin."""
    if last < 0:
        raise ValueError("negative search radius")
    seen = {origin}
    frontier = [origin]
    counts = [1]
    for _ in range(last):
        following = []
        for v in frontier:
            for w in neighbors(v):
                if w not in seen:
                    seen.add(w)
                    following.append(w)
        counts.append(len(seen))
        frontier = following
    return counts


def slope(counts, r):
    """Return the doubling slope or None if the component ends by radius 2r."""
    if r < 1 or len(counts) < 2 * r + 2:
        raise ValueError("need a positive radius and counts through 2r + 1")
    if counts[2 * r + 1] == counts[2 * r]:
        return None
    return log2(counts[2 * r] / counts[r])


def grid_neighbors(side):
    """Periodic axis neighbors, generated on demand without a whole lattice."""
    def adjacent(point):
        for i, x in enumerate(point):
            for step in (-1, 1):
                yield point[:i] + ((x + step) % side,) + point[i + 1:]
    return adjacent


def grid_volume(d, q):
    """Exact independent control in the absence of wraparound collisions."""
    return sum(2**k * comb(d, k) * comb(q, k) for k in range(d + 1))


def calibrate(side, radii, file):
    rows = csv.writer(file, lineterminator="\n")
    rows.writerow(["control", "side", "dimension", "q", "count", "expected",
                   "count_2q", "slope_at_q", "status"])
    last = 2 * max(radii)
    if 2 * last >= side:
        raise ValueError("test radius permits wraparound collisions")
    ok = True
    print("side  dim    r     B(r)    B(2r)        slope  max count error")
    for d in (1, 2, 3):
        counts = ball_counts(grid_neighbors(side), (0,) * d, last + 1)
        reference = [grid_volume(d, q) for q in range(last + 1)]
        for q, expected in enumerate(reference):
            actual = counts[q]
            passed = actual == expected
            value = ""
            doubled = ""
            if q in radii:
                doubled = counts[2 * q]
                estimate = slope(counts, q)
                passed &= estimate is not None and abs(estimate - d) <= 0.20
                value = "insufficient" if estimate is None else f"{estimate:.9f}"
                error = max(abs(counts[i] - reference[i]) for i in range(2 * q + 1))
                print(f"{side:4}  {d:3}  {q:3}  {actual:7}  {doubled:7}  "
                      f"{value:>11}  {error}")
            rows.writerow(["grid", side, d, q, actual, expected, doubled, value,
                           "pass" if passed else "fail"])
            ok &= passed

    complete = ball_counts(lambda x: (i for i in range(64) if i != x), 0, last + 1)
    for q in radii:
        passed = slope(complete, q) is None and complete[q] == 64
        rows.writerow(["complete", "", "", q, complete[q], 64, complete[2 * q],
                       "insufficient" if passed else "unexpected", "pass" if passed else "fail"])
        ok &= passed
    print("K64", ["insufficient" if slope(complete, q) is None else slope(complete, q)
                  for q in radii])
    return ok


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("side", type=int, choices=(80, 160))
    parser.add_argument("output", help="CSV of all integer counts and prespecified slopes")
    args = parser.parse_args()
    with open(args.output, "x", newline="") as stream:
        success = calibrate(args.side, (8, 12, 16) if args.side == 80 else (16, 24, 32), stream)
    raise SystemExit(0 if success else 1)
