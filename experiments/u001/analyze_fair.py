"""Audit paired fair proposals, preserving individual crossings and nonarrivals."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path

import numpy as np

from analyze_scale import MARKS, RADII, PROBES, dimension, longest, mean_se, raw


def counts(folder, arm, sizes):
    with (folder/"counts.csv").open() as f:
        rows = [(r.pop("kind"), {k: int(x) for k, x in r.items()}) for r in csv.DictReader(f)]
    hits = [r for kind, r in rows if kind == "hit"]
    assert [k for k, r in rows] == ["hit"] * len(hits) + ["stop", "fixed"]
    assert [r["n"] for r in hits] == sizes[:len(hits)]
    stop, fixed = rows[-2][1], rows[-1][1]
    assert fixed["attempts"] == 16384
    last = sizes[-1]
    assert stop["attempts"] <= last*8
    if len(hits) == len(sizes):
        assert stop == hits[-1]
    else:
        assert stop["attempts"] == last*8 and stop["n"] < sizes[len(hits)]
    prev = {"attempts": 0}
    for kind, r in rows:
        s, c = r["splits"], r["merges"]
        assert min(r.values()) >= 0 and r["n"] == 1+s-c > 0 and r["m"] >= s-c
        assert r["attempts"] == s+c+r["rejected"]+r["empty"]
        assert r["returns"] <= c and r["fallback"] <= s
        assert arm == "inverse" or r["rejected"] == 0
        if kind == "hit":
            assert all(r[k] >= prev[k] for k in prev if k != "m")
            assert r["attempts"] > prev["attempts"]
            prev = r
    return hits, stop, fixed


def geometry(folder, hits, start_size=1):
    """Yield a record at each first passage, including the initial marker graph."""
    if not hits:
        for name in ("stats", "markers", "balls"):
            with (folder/f"{name}.csv").open() as f:
                assert len(f.readlines()) == 1
        return
    k = len(hits)
    stats = raw(folder, "stats").reshape(k, 6)
    marks = raw(folder, "markers").reshape(k, MARKS, MARKS+3)
    probes = raw(folder, "balls")
    i, j = np.triu_indices(MARKS, k=1)
    pos = 0
    previous = None
    for row, mark, hit in zip(stats, marks, hits):
        n = hit["n"]
        assert list(row[:-1]) == [hit[x] for x in ("n", "attempts", "m", "splits", "fallback")]
        assert np.all(mark[:, 0] == n) and np.array_equal(mark[:, 1], np.arange(MARKS))
        sites, d = mark[:, 2], mark[:, 3:]
        assert sites.min() >= 0 and sites.max() < n
        assert np.array_equal(d, d.T) and 0 <= d.min() <= d.max() < n
        assert np.array_equal(d == 0, sites[:, None] == sites[None, :])
        if n == MARKS:
            assert np.array_equal(sites, np.arange(n)) and (d == 1).sum() == 2*hit["m"]
            check = np.where(d == 1, 1, n)
            np.fill_diagonal(check, 0)
            for h in range(n):
                check = np.minimum(check, check[:, [h]] + check[[h], :])
            assert np.array_equal(check, d)
            start = d[i, j]
            bins = np.floor(np.log2(start)).astype(int)
        pairs = d[i, j]
        count = min(n, PROBES)
        ball = probes[pos:pos+count]
        pos += count
        volumes, ecc = ball[:, 5:], ball[:, 3]
        assert volumes.shape == (count, len(RADII)+1)
        assert np.all(ball[:, 0] == n) and len(set(ball[:, 1])) == count
        assert ball[:, 1].min() >= 0 and ball[:, 1].max() < n
        assert np.all(volumes[:, 0] == ball[:, 2]+1) and ball[:, 2].max() <= row[-1] < n
        assert np.all(np.diff(volumes, axis=1) >= 0) and volumes.max() <= n
        assert np.array_equal(volumes[:, 1:] == n, ecc[:, None] <= 2*RADII)
        if n == MARKS:
            assert np.array_equal(ball[:, 4], d.sum(axis=1)[ball[:, 1]])
        s, c = hit["splits"], hit["merges"]
        total = pairs.sum()
        metrics = dict(**hit, accepted=s+c)
        if hit["attempts"]:
            metrics["gain_attempt"] = (n-start_size)/hit["attempts"]
        if s+c:
            metrics.update(gain_accepted=(n-start_size)/(s+c), split_fraction=s/(s+c))
        metrics.update(cycles=hit["m"]-n+1, max_degree=row[-1], D=total,
                       R=total/start.sum(), coincident=(pairs == 0).mean(),
                       current=ball[:, 4].mean()/(count-1))
        if previous is not None:
            metrics["late"] = total/previous if previous else np.nan
        previous = total
        for b in np.unique(bins):
            mask = (bins == b)
            metrics[f"bin{1<<b}"] = pairs[mask].sum()/start[mask].sum()
        yield n, metrics, volumes
    assert pos == len(probes)

def analyze(folder, first, count, power):
    sizes = [MARKS, *(1 << e for e in range(12, power+1, 2))]
    last = sizes[-1]
    arms = ("inverse", "unrestricted", "reference") if power == 16 else ("inverse", "reference")
    fixed, verdict = {}, {}
    with (folder/"summary.csv").open("w") as f, (folder/"trials.csv").open("w") as t, \
            (folder/"dimension.csv").open("w") as d, (folder/"stops.csv").open("w") as z:
        sw, tw, dw, zw = map(csv.writer, (f, t, d, z))
        sw.writerow("arm size metric count mean se min median max".split())
        tw.writerow("arm id size metric value".split())
        dw.writerow("arm size r filter count fraction q1 median q3 near3 trials mean_median se pass".split())
        zw.writerow("arm id kind n m attempts splits merges rejected empty returns fallback".split())
        for arm in arms:
            volumes, data, nonarrivals = defaultdict(list), defaultdict(list), []
            fixed[arm] = []
            sums = np.zeros(4, np.int64)
            for trial_id in range(first, first+count):
                base = folder/str(trial_id)
                assert (base/"done").is_dir()
                hits, stop, replay = counts(base/arm, arm, sizes)
                for which, row in (("stop", stop), ("fixed", replay)):
                    zw.writerow([arm, trial_id, which, *row.values()])
                fixed[arm].append(replay)
                sums += [stop[x] for x in ("attempts", "splits", "merges", "rejected")]
                if stop["n"] != last:
                    nonarrivals.append(stop["n"])
                for n, metrics, balls in geometry(base/arm, hits):
                    volumes[n].append(balls)
                    for key, value in metrics.items():
                        data[n, key].append(value)
                        tw.writerow([arm, trial_id, n, key, value])
            sizes_fixed = [r["n"] for r in fixed[arm]]
            print(arm, "attempts/splits/merges/rejected", *sums,
                  "fixed N %.3f ± %.3f" % mean_se(sizes_fixed))
            if nonarrivals:
                print("nonarrivals", len(nonarrivals), "min/median/max",
                      min(nonarrivals), np.median(nonarrivals), max(nonarrivals))
            stats = {}
            for (n, key), x in data.items():
                stats[n, key] = mean_se(x) if len(x) > 1 else (x[0], np.nan)
                sw.writerow([arm, n, key, len(x), *stats[n, key], min(x), np.median(x), max(x)])
            lengths = {}
            for n in sizes:
                if not volumes[n]:
                    print(n, 0)
                    continue
                radii = dimension(np.stack(volumes[n]), n, (arm,), dw)
                lengths[n] = longest(radii)
                print("%7d %3d R %.5f ± %.5f late %.5f ± %.5f" %
                      (n, len(volumes[n]), *stats[n, "R"], *stats.get((n, "late"), (1., 0.))),
                      "radii", sorted(radii))
            freq = len(volumes[last])/count
            if arm == "unrestricted":
                verdict[arm] = freq < .05
                continue
            tests = [(last//4, "R"), (last, "R"), (last, "late")]
            growth = all(key in stats and stats[key][0] - 3*stats[key][1] > 1 for key in tests)
            cycles = all(data[n, "cycles"] and min(data[n, "cycles"]) > 0 for n in sizes[1:])
            screen = (lengths.get(last, 0) >= 3 and lengths[last] > lengths[4096])
            late = data[last, "late"]
            declines = sum(v <= 1 for v in late)
            print("growth", growth, "cycles", cycles, "late nonincreases", declines,
                  "dimension", screen)
            verdict[arm] = freq >= .95 and growth and cycles
        for i in range(count):
            a = fixed["inverse"][i]["splits"]
            assert a <= fixed["reference"][i]["splits"]
            if "unrestricted" in fixed:
                assert a == fixed["unrestricted"][i]["splits"]
        print("decision", verdict)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O for validation")
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("first", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("power", type=int, choices=(16, 20))
    args = parser.parse_args()
    analyze(**vars(args))
