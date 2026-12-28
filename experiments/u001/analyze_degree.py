"""Finite expectation, asymptote and trial errors for U-001e.04."""
import csv
import sys
from math import comb, prod, sqrt
from statistics import mean, stdev


def theory(n):
    hist = [0, 0, n] + [0]*8
    degree = 2.
    for i in range(262144):
        denom = 2*n + 4*i
        degree *= 1+1/denom
        for k in range(10, 1, -1):
            hist[k] += ((k-1)*hist[k-1] - k*hist[k])/denom + int(k == 3)
        if i+1 in (4096, 65536, 262144):
            yield i+1, {"degree": degree, **{f"k{k}": hist[k]/(n+i+1) for k in range(2, 11)}}


def prob_zero(n, t):
    return sum((-1)**j * comb(n, j) * prod(1-j/(n+2*i) for i in range(t))
               for j in range(n+1))**128


def analyze(source):
    with open(source) as file:
        rows = [{k: int(v) for k, v in row.items()} for row in csv.DictReader(file)]
    writer = csv.writer(sys.stdout)
    writer.writerow("n t metric mean se theory abs_z limit deviation pass".split())
    for n in (3, 4):
        for t, expected in theory(n):
            subset = [r for r in rows if r["n"] == n and r["t"] == t]
            assert len(subset) == len(set(r["id"] for r in subset)) == 128
            print("n", n, "t", t, "Pr(all zero k2)", prob_zero(n, t), file=sys.stderr)
            for key, exact in expected.items():
                freq = key.startswith("k")
                values = [r[key]/(n+t) if freq else r[key] for r in subset]
                avg = mean(values)
                se = stdev(values)/sqrt(len(subset))
                difference = abs(avg - exact)
                z = difference/se if se else (0 if difference == 0 else float("inf"))
                limit = deviation = ""
                ok = difference <= 4*se
                if freq:
                    k = int(key[1:])
                    limit = 1440/prod(range(k, k+5)) if k >= 3 else 0
                    deviation = abs(avg-limit)
                    if t == 262144:
                        ok &= deviation < .001
                writer.writerow([n, t, key, avg, se, exact, z, limit, deviation, int(ok)])


if __name__ == "__main__":
    analyze(sys.argv[1])
