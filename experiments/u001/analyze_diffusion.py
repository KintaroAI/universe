"""Spectral slopes, finite-size coverage and probe distances for U-001e.05."""
from collections import Counter
import csv
from pathlib import Path
import sys

import numpy as np

from analyze_scale import dimension, mean_se


def jackknife(num, den, transform):
    """Paired ratio of cohort means with one whole graph deleted per replicate."""
    ratios = (num.sum()-num) / (den.sum()-den)
    x = transform(ratios)
    se = np.sqrt((len(x)-1)*np.mean((x - x.mean())**2))
    return transform(num.sum()/den.sum()), se


def load_trials(folder, first, configurations=None):
    devices, samples = Counter(), {}
    if configurations is None:
        configurations = [(p, 1<<k) for p in (80, 95, 100)
                          for k in (16, 18, 20, 22) if k<22 or p==95]
    length = len(configurations)
    for i in range(first, first+32):
        path = folder/str(i)
        assert (path/"done").exists()
        devices[(path/"device.txt").read_text().strip()] += 1
        hits = np.loadtxt(path/"walks.csv", skiprows=1, delimiter=",", dtype=np.int64)
        rows = np.loadtxt(path/"balls.csv", skiprows=1, delimiter=",", dtype=np.int64)
        assert hits.shape == (length,17) and rows.shape == (256*length,20)
        for row, (p, n), probes in zip(hits, configurations, rows.reshape(length,256,20)):
            count = 1<<25 if n==1<<22 else 1<<23
            assert np.array_equal(row[:4], (p,i,n,count))
            assert np.all((0<=row[4:]) & (row[4:] <= count))
            assert np.all(probes[:, :3] == (p,i,n))
            assert len(np.unique(probes[:, 4])) == 256
            assert np.all(probes[:, 7:] <= n) and np.all(np.diff(probes[:, 7:]) >= 0)
            assert np.all((probes[:, 7:] == n) == (probes[:, [6]] <= 2**np.arange(13)))
            mean_distance = probes[:, 5].mean()/255
            samples.setdefault((p,n), []).append((row[4:], count, probes[:, 7:], mean_distance))
    print("Trial assignments", dict(devices))
    return samples


def score(folder, samples):
    eligible, distance, return64 = {}, {}, {}
    with (folder/"slopes.csv").open("w") as out, (folder/"volume.csv").open("w") as volume, \
            (folder/"distance.csv").open("w") as dist:
        sw, vw, dw = csv.writer(out), csv.writer(volume), csv.writer(dist)
        sw.writerow("p size t P_t P_2t hits_2t slope se usable qualifies".split())
        vw.writerow("model p size r filter count fraction q1 median q3 near3 trials mean_median se pass".split())
        dw.writerow("p size mean se".split())
        for (p,n), trials in samples.items():
            hits, counts, balls, d = map(np.asarray, zip(*trials))
            probs = hits / counts[:, None]
            if n == 1<<20:
                return64[p] = probs[:, 6]
            distance[p,n] = d
            dw.writerow([p,n,*mean_se(d)])
            radii = dimension(balls, n, ("one", p), vw)
            allowed = set()
            for j in range(12):
                t = 1<<j
                a, b = probs[:, j], probs[:, j+1]
                usable = b.mean() >= 10/n and hits[:,j+1].sum() >= 2000
                if np.count_nonzero(a) >= 2 and np.count_nonzero(b) >= 2:
                    slope, se = jackknife(b, a, lambda x: -2*np.log2(x))
                else:
                    slope = se = np.nan
                ok = usable and t>=16 and abs(slope-3)+2*se <= .2
                sw.writerow([p,n,t,a.mean(),b.mean(),hits[:,j+1].sum(),slope,se,int(usable),int(ok)])
                if ok:
                    allowed.add(t)
            eligible[p,n] = allowed
            print(f"{p:3} N={n:7}  mean distance {d.mean():.3f}  "
                  f"walk times {sorted(allowed)}  ball radii {sorted(radii)}")
    for p in sorted(return64):
        common = eligible[p,1<<18] & eligible[p,1<<20]
        starts = sorted(t for t in common if {2*t,4*t} <= common)
        print("common three-time runs", p, starts)
    return distance, return64


def analyze(folder, first):
    distance, return64 = score(folder, load_trials(folder, first))
    d, se = jackknife(distance[95,1<<22], distance[95,1<<20], lambda x: x)
    print(f"95% distance ratio {d:.5f} SE {se:.5f}, within 5% of 1.29: {abs(d/1.29-1)<.05}")
    a, ea = mean_se(return64[80])
    b, eb = mean_se(return64[95])
    error = np.hypot(ea, eb)
    print(f"P64 at 80% {a:.7f}, 95% {b:.7f}, diff {a-b:.7f} SE {error:.7f}, pass={a+3*error<b}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to check raw rows")
    analyze(Path(sys.argv[1]), int(sys.argv[2]))
