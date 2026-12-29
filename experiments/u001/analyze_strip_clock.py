"""U-001g.16. World-level tests at actual local tick crossings."""
import csv
import sys
from math import sqrt
from statistics import mean, stdev

READINGS = (1, 4, 16, 32, 64, 128)


def stats(a):
    return mean(a), stdev(a)/sqrt(len(a))


def fmt(a):
    return "%.6f ± %.6f" % stats(a)


def main(file, first, count):
    data = {j: {} for j in READINGS}
    ids = list(range(first, first+count))
    with open(file) as f:
        for row in csv.DictReader(f):
            r = {k: float(v) if k == "I" else int(v) for k, v in row.items()}
            i, j = r["id"], r["j"]
            assert first <= i < first+count and i not in data[j]
            assert r["n"] <= r["t"]+3 and r["t"] <= 32000000
            assert (r["n"]-3-r["t"]) % 2 == 0
            assert 2+r["r"]//2 <= r["D"] <= r["r"]+2
            assert 16 <= r["hops"] <= 16*r["D"]
            data[j][i] = r
    all_ok = True
    for j, group in data.items():
        arrivals = sum(r["x"] == j for r in group.values())
        print("ticks", j, "arrived", arrivals)
        if arrivals != count:
            raise SystemExit("Incomplete crossing")
        for key in ("n", "D", "r", "y", "I", "t"):
            a = [group[i][key] for i in ids]
            m, se = stats(a)
            if key == "n":
                test = 3+j+j*j/5-4*se <= m <= 3+4*j+j*j+4*se
            elif key == "D":
                test = 1+j/5-4*se <= m <= 3+2*j+4*se
            elif key in ("y", "I"):
                test = abs(m-j) <= 4*se
            else:
                test = True
            all_ok &= test
            print(key, fmt(a), test)
        hops = [group[i]["hops"]/16 for i in ids]
        print("hops", fmt(hops))
        sq = [(group[i]["y"]-j)**2 for i in ids]
        m, se = stats(sq)
        test = abs(m-2*j) <= 4*se
        print("square", fmt(sq), test)
        all_ok &= test
        if j <= 4:
            z = sum(group[i]["y"] == 0 for i in ids)
            p = 2.**(-j)
            test = abs(z-count*p) <= 4*sqrt(count*p*(1-p))
            print("silent", z, test)
            all_ok &= test
    final = data[128]
    for key, lo, hi in (("n", 3, 5), ("D", 1.5, 2.5)):
        for factor, sign in ((lo, 1), (hi, -1)):
            a = [sign*(final[i][key]-factor*data[64][i][key]) for i in ids]
            m, se = stats(a)
            print("growth", key, factor, fmt(a), m > 3*se)
            all_ok &= m > 3*se
    a = [final[i]["D"]/2-final[i]["hops"]/16 for i in ids]
    m, se = stats(a)
    print("half diameter minus random", fmt(a), m > 3*se)
    print("steps", sum(final[i]["t"] for i in ids), "max", max(final[i]["t"] for i in ids))
    print("histories returning to triangle", sum(final[i]["returns"] > 0 for i in ids))
    print("registered screens", all_ok, "additional distance forecast", m > 3*se)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main(sys.argv[1], *map(int, sys.argv[2:]))
