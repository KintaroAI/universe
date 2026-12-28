"""Exact first-passage distribution and U-001f.01 boundary simulations."""
import csv
from fractions import Fraction
from itertools import product
from math import sqrt
from pathlib import Path
import sys

K, BUDGET, COUNT = 127, 512, 16384


def passage(start, percent, repair, goal=K, budget=BUDGET):
    """Integer probability mass in units of 100**(-t), with absorbing boundaries."""
    q = 100-percent
    state = [0]*(goal+1)
    state[start] = 1
    first = [0]
    for t in range(1, budget+1):
        following = [0]*(goal+1)
        for i in range(2, goal):
            following[i+1] += percent*state[i]
            following[i-1] += q*state[i]
        if repair:
            following[2] += percent*state[1]
            following[1] += q*state[1]
        else:
            following[1] += 100*state[1]
        first.append(following[goal] * 100**(budget-t))
        following[goal] += 100*state[goal]
        state = following
    assert sum(first) == state[goal] and sum(state) == 100**budget
    success = Fraction(state[goal], 100**budget)
    if not success:
        return success, None, None
    mean = Fraction(sum(i*w for i, w in enumerate(first)), state[goal])
    var = Fraction(sum(i*i*w for i, w in enumerate(first)), state[goal]) - mean*mean
    return success, mean, var


def simulate(start, percent, repair, first, budget=BUDGET):
    import numpy as np
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([start, percent, repair, first])))
    size = np.full(COUNT, start)
    times = np.zeros(COUNT, dtype=int)
    returns = np.zeros_like(times)
    for step in range(1, budget+1):
        split = rng.integers(0, 100, size=COUNT) < percent
        active = (size < K) & ((size > 1) | bool(repair))
        returns += (size == 2) & ~split
        size += (active & split)
        size -= (active & ~split & (size > 1))
        times[active & (size == K)] = step
    reached = times > 0
    assert np.array_equal(reached, size == K)
    stuck = 0 if repair else np.count_nonzero(size == 1)
    return times, stuck, returns


def test(first, folder):
    import numpy as np
    with (folder / f"passage-{first}.csv").open("w") as out, \
            (folder / f"counts-{first}.csv").open("w") as hist:
        writer, bins = csv.writer(out), csv.writer(hist)
        writer.writerow("start percent repair hit stuck active returned expected mean predicted z_hit z_time pass".split())
        bins.writerow("start percent repair arrival count".split())
        for start, p, repair in product((1, 2), (80, 95), (0, 1)):
            prob, expected, var = passage(start, p, repair)
            times, stuck, returns = simulate(start, p, repair, first)
            hits = times[times > 0]
            count = hits.size
            active = COUNT - count - stuck
            bins.writerows([start, p, repair, t, freq] for t, freq in enumerate(np.bincount(times)) if freq)
            error = float(Fraction(count, COUNT) - prob)
            se = sqrt(float(prob * (1-prob) / COUNT))
            z = error / se if se else (0 if not error else float("inf"))
            observed = hits.mean() if count else 0
            z_time = (observed - float(expected))/sqrt(float(var)/count) if count else 0
            ok = abs(z) <= 4 and abs(z_time) <= 4
            writer.writerow([start, p, repair, count, stuck, active, np.count_nonzero(returns),
                             float(prob), observed if count else "", float(expected) if expected else "",
                             z, z_time, int(ok)])
            print(f"{start} {p} {repair} {count:5} {stuck:5} {active:4} {np.count_nonzero(returns):5} "
                  f"{float(prob):.5f} {observed:7.3f} {float(expected or 0):7.3f} "
                  f"{z:6.2f} {z_time:6.2f} {ok}")


if __name__ == "__main__":
    print("start p rule hits stuck live returns P_hit time E_time z_hit z_time pass")
    test(int(sys.argv[1]), Path(sys.argv[2]))
