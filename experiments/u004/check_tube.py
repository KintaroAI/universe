"""U-004a.12. Irregular comoving impulses on a strip of the dispersion surface."""
import argparse
import cmath
import math

from check_radiation import H, eigen
from wave_cases import require


def center(speed):
    lo, hi = math.pi, 2*math.pi
    for _ in range(60):
        q = (lo+hi)/2
        transverse = 16*math.sin(speed*q/2)**2-4*math.sin(q/2)**2
        if transverse < .6:
            lo = q
        else:
            hi = q
    return (lo+hi)/2


def impulses(u, n, narrow):
    rows = []
    for t in range(n):
        if t and (t*t+7*t+2) % 13 < 4:
            continue
        x = round(u*t)
        if narrow:
            if abs(x-u*t) <= .125:
                rows.append((t, x, 0, 0, 1+(t % 2)))
        else:
            rows.append((t, x, t % 3-1, int(math.cos(t)*3), 1+math.sin(t)**2))
            if t % 11 == 4:
                rows.append((t, x+1, -1, -1, .25))
    require(0 < len(rows) < n, "sparse impulses")
    return rows


def inspect(u, rule, n, narrow):
    q0 = center(u)
    rows = impulses(u, n, narrow)
    total = sum(row[-1] for row in rows)
    discrepancies, levels = [], []
    for q in (q0-.001, q0, q0+.001):
        for b in (-.001, 0., .001):
            for delta in (-.125/n, 0., .125/n):
                omega = u*q+delta
                slope = 2 if rule == 7 else (2/3)*(1+math.cos(q)+math.cos(b))
                g = 1-(4*math.sin(omega/2)**2/H-eigen(rule, (q, b, 0)))/slope
                require(-1 < g < 1, "branches")
                for c in (math.acos(g), -math.acos(g)):
                    k = math.remainder(q, 2*math.pi)
                    real_w = 2*math.asin(math.sqrt(H*eigen(rule, (k, b, c)))/2)
                    require(abs(real_w-omega) < 1e-12, "shell")
                    a = sum(p*cmath.exp(1j*(t*real_w-k*x-b*y-c*z))
                            for t, x, y, z, p in rows)
                    d = sum(p*cmath.exp(1j*(delta*t-q*(x-u*t)-b*y-c*z))
                            for t, x, y, z, p in rows)
                    discrepancies.append(abs(a-d)/total)
                    levels.append(abs(a)/total)
    if narrow:
        require(min(levels) > .5, "sector")
    return len(levels), max(discrepancies), min(levels)


def main(extra):
    worst, floor, count = 0., 1., 0
    speeds = (.125, math.sqrt(2)/10, .2) if extra else (.125,)
    for u in speeds:
        q = center(u)
        print(f"u {u:.12g} q {q:.10g} omega {q*u:.10g}")
        for rule in (7, 19):
            for n in ((31, 239) if extra else (31,)):
                for narrow in (False, True):
                    length, err, level = inspect(u, rule, n, narrow)
                    count += length
                    worst = max(worst, err)
                    if narrow:
                        floor = min(floor, level)
    require(worst < 1e-10, "alias phase")
    print("strip comparisons", count, "worst", worst, "narrow minimum", floor)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    main(parser.parse_args().mode == "reserve")
