"""Summarize U-005a.26 with one row per live world at each launch."""
import csv
from concurrent.futures import ProcessPoolExecutor
from math import sqrt
from pathlib import Path
from statistics import mean, stdev
import sys


def site_summary(rows, n, age, end):
    data = [list(map(int, next(rows))) for _ in range(n)]
    g = min(s[5] for s in data)
    home = [s for s in data if s[2]]
    assert len(home) == 1 and len(set(s[1] for s in data)) == n
    core = [s for s in data if not s[7]]
    assert len(core) >= g >= 4
    k = len(core)
    for a, i, h, new, degree, l, w, d, j, read, same in data:
        assert a == age and degree > 0 and i >= 0
        assert {h, new, same} <= {0, 1} and (age > 1 or not new)
        assert 0 <= d and g <= l <= g+2*d and (d == 0) == (l == g)
        assert w > 0 and 0 <= j <= w and not (w % 2 or j % 2)
        assert d or j == w
        assert read in (0, 2, 3) and (end or not read)

    b = sum(s[9] >= 2 for s in data)
    cb = sum(s[9] >= 2 for s in core)
    cs = sum(s[9] == 3 for s in core)
    off = (b-cb)/(n-k) if k < n else None
    return dict(n=n, g=g, C=k, Cfrac=k/n, Cnew=sum(s[3] for s in core)/k,
                homeC=int(not home[0][7]), homeL=home[0][5], avgL=sum(s[5] for s in data)/n,
                bound=sum(s[5] == g+2*s[7] for s in data)/n,
                residual=sum(s[8] > 0 for s in data)/n,
                both=sum(0 < s[8] < s[6] for s in data)/n,
                same=sum(s[10] for s in data)/n, maxW=max(s[6] for s in data),
                selected=sum(s[9] == 3 for s in data)/n,
                broadcast=b/n, Cselected=cs/k, Cbroadcast=cb/k, outside=off,
                advantage=(cb/k-off if off is not None else None),
                extra=(cb-cs)/k, any_read=int(b > 0), any_C=int(cb > 0),
                home_read=int(home[0][9] >= 2), readers=b, Creaders=cb)


def observe(path):
    assert (path/"done").is_dir()
    out = {}
    with (path/"sites.csv").open() as src, (path/"history.csv").open() as log:
        rows, events = csv.reader(src), csv.reader(log)
        next(rows)
        next(events)
        prev, intact = None, 1
        for age in (1, 4, 16, 64, 256):
            i, a, n, start, live, end, t, m, redraws = map(int, next(events))
            if age == 1:
                seed, base = n, start
                # The detector is armed at 63. Erasures can precede the hit.
                assert 63 <= base <= 512 and 4 <= n <= 1+base and (1+base-n) % 2 == 0
            assert i == int(path.name) and a == age and n == seed*age
            assert (prev is None or start == prev) and start < t <= base+32*n
            assert 1+t-2*m == 4*n and redraws >= 0
            assert live == intact and 0 <= end <= live
            if live:
                out[age] = dict(id=i, age=a, end=end, **site_summary(rows, n, age, end))
            prev, intact = t, end
        assert next(rows, None) is None and next(events, None) is None
    return out


def estimate(vals):
    return mean(vals), stdev(vals)/sqrt(len(vals)) if len(vals) > 1 else float("nan")


def run(folder, first, count):
    with ProcessPoolExecutor(max_workers=12) as pool:
        all_worlds = list(pool.map(observe, (folder/str(i) for i in range(first, first+count))))
    with folder.with_suffix(".csv").open("w") as dst:
        writer = csv.DictWriter(dst, fieldnames=list(all_worlds[0][1]))
        writer.writeheader()
        for r in all_worlds:
            writer.writerows(r.values())
    groups = {}
    for a in (1, 4, 16, 64, 256):
        batch = groups[a] = [w[a] for w in all_worlds if a in w]
        print("age", a, "worlds start, end", len(batch), sum(r["end"] for r in batch),
              "sites, reads, in C, worlds with reads, max W", sum(r["n"] for r in batch),
              sum(r["readers"] for r in batch), sum(r["Creaders"] for r in batch),
              sum(r["any_read"] for r in batch), max((r["maxW"] for r in batch), default=0))
        if not batch:
            continue
        for k in list(batch[0])[3:]:
            v = [r[k] for r in batch if r[k] is not None]
            if v:
                print(k, len(v), "%.8f ± %.8f" % estimate(v))

    def contrast(name, xs):
        if len(xs)*5 < count*4 or len(xs) < 2:
            print(name, "undersized", len(xs))
            return
        m, e = estimate(xs)
        status = "pass" if m > 3*e else "opposite" if m < -3*e else "unresolved"
        if not e:
            status = "constant sample"
        print(name, len(xs), "%.8f ± %.8f" % (m, e), status)

    last = groups[256]
    print("contrasts in predicted direction")
    for k, sign in [("g", 1), ("C", 1), ("Cfrac", -1)]:
        contrast(k, [sign*(w[256][k]-w[4][k]) for w in all_worlds if 256 in w])
    for k in ("Cnew", "bound", "any_read"):
        contrast(k, [w[k]-.5 for w in last])
    for k in ("advantage", "extra"):
        contrast(k, [w[k] for w in groups[4] if w[k] is not None])
    contrast("under 1%", [.01-w["broadcast"] for w in last])
    if last and all(not w["any_read"] for w in last):
        print("one-sided 95% upper on any receipt", 1-.05**(1/len(last)))


if __name__ == "__main__":
    run(Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
