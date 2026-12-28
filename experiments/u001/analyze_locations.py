"""U-001g.07. Paired contrasts, one observation per history."""
import argparse
import csv
from pathlib import Path
import numpy as np
from analyze_scale import mean_se


def read(path, sham):
    assert (path/"done").is_dir()
    n, t, s, c, j, e = map(int, (path/"stop.txt").read_text().split())
    assert t == s+c+j+e and n == 1+s-c
    if n != 65536:
        raise ValueError(f"Incomplete arrival at {path}, N={n}, attempts={t}")
    with (path/"paired.csv").open() as f:
        rows = [{k: (v if k == "arm" else float(v) if v else None) for k, v in r.items()}
                for r in csv.DictReader(f)]
    assert len(rows) == 8
    prev = None
    for a, b, size in zip(rows[::2], rows[1::2], (127, 4096, 16384, 65536)):
        assert a["arm"] == "inverse" and b["arm"] == "replay"
        assert all(a[k] == b[k] for k in ("n", "t", "splits", "merges"))
        assert a["n"] == size == 1+a["splits"]-a["merges"]
        if sham or size == 127:
            assert all(a[k] == b[k] for k in ("D", "m", "max_degree", "coincident"))
        if size == 127:
            assert not a["coincident"]
            start = a["D"]
        if size == 65536:
            assert (a["t"], a["splits"], a["merges"]) == (t, s, c)
        d, da = a["D"], b["D"]
        assert d > 0 and da >= 0
        r, u, h = a["allowed"]/(2*a["m"]), a["twice_U"]/2, a["twice_C"]/2
        split, uniform = a["S"], r*a["M"]
        assert 0 <= h <= u and h <= split+1e-7 and 0 < r <= 2/3
        values = dict(R=d/start, replay=da/start, difference=(d-da)/start,
                      degree=a["max_degree"], replay_degree=b["max_degree"],
                      log_degree=np.log(b["max_degree"]/a["max_degree"]),
                      coincident=a["coincident"]/8001, replay_coincident=b["coincident"]/8001,
                      r=r, mandatory=(split-h)/d, optional=(u-h)/d, inverse=(split-u)/d,
                      random=(split-uniform)/d, advantage=(uniform-u)/d, protection=u/uniform,
                      negative=a["negative"]/8001)
        if prev is not None:
            assert prev[0] > 0 and prev[1] > 0, "zero late denominator"
            values.update(late=d/prev[0], replay_late=da/prev[1],
                          late_difference=d/prev[0]-da/prev[1])
        yield size, values
        prev = d, da


def analyze(folder, first, count, sham):
    trials = [dict(read(folder/str(i), sham)) for i in range(first, first+count)]
    with (folder/"metrics.csv").open("w") as f:
        w = csv.writer(f)
        w.writerow("n metric mean se min max negative".split())
        for n in trials[0]:
            scores = {}
            for k in trials[0][n]:
                x = np.array([trial[n][k] for trial in trials])
                assert np.all(np.isfinite(x))
                scores[k] = mean_se(x)
                w.writerow([n, k, *scores[k], x.min(), x.max(), (x < -1e-10).sum()])
            print(n, " ".join("%s %.5f ± %.5f" % (k, *scores[k]) for k in
                  ("R", "replay", "inverse", "random", "protection")))
    if not sham:
        for k, threshold, direction in [("difference", .5, 1), ("late_difference", .1, 1),
                                        ("log_degree", np.log(2), 1), ("advantage", 0, 1),
                                        ("protection", .8, -1)]:
            avg, se = scores[k]
            print(k, avg, se, direction*(avg-threshold) > 3*se)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("first", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--sham", action="store_true")
    analyze(**vars(parser.parse_args()))
