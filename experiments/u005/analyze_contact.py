"""Compare clocks and predict distance growth at internally specified readings."""
from collections import defaultdict
import csv
from pathlib import Path
import sys

import numpy as np

KAPPA = .90*2.013*np.log(1.29)/np.log(4)


def estimate(x):
    return x.mean(), x.std(ddof=1)/np.sqrt(len(x))


def trial(path):
    stop = np.loadtxt(path/"checkpoints.csv", delimiter=",", skiprows=1, dtype=np.int64, ndmin=2)
    if len(stop) < 5:
        return None
    assert np.array_equal(stop[:, 0], np.arange(5))
    assert np.all(np.diff(stop[:, 2]) > 0) and stop[0, 3] == 16384
    readings = np.loadtxt(path/"clock.csv", delimiter=",", skiprows=1).reshape(5,512,7)
    assert np.all(readings[:, :, 1] == np.arange(512))
    assert np.all(np.diff(readings[:, :, 4:], axis=0)>=0)
    ticks = readings[:, :256, 4].sum(axis=1)
    assert np.array_equal(ticks, stop[:, 1]) and np.all(ticks >= 128*np.arange(5))
    c = ticks/256
    values = {"C":c, "population":stop[:, 3], "attempts":stop[:, 2]-stop[0, 2]}
    assert np.all(readings[:,:,2] == readings[0,:,2])
    assert readings[0,256:384,2].max() <= readings[0,384:,2].min()
    for metric, col in (("A",4), ("B",5), ("W",6), ("degree",3)):
        high = readings[:,384:,col].mean(axis=1)
        low = readings[:,256:384,col].mean(axis=1)
        values[metric+"high"], values[metric+"low"] = high, low
        values[metric+"diff"] = high-low
    values["zero"] = (readings[:,256:,4]==0).mean(axis=1)
    values["A_sd"] = readings[:,256:,4].std(axis=1)
    values["A_vs_C"] = readings[:,256:,4].mean(axis=1)-c
    values["W_vs_C"] = readings[:,256:,6].mean(axis=1)-c

    matrices = np.loadtxt(path/"distances.csv", delimiter=",", dtype=np.int64).reshape(5,127,127)
    assert matrices.min()>=0 and np.count_nonzero(np.diagonal(matrices, axis1=1, axis2=2))==0
    assert np.all(matrices == matrices.transpose(0,2,1))
    i,j = np.triu_indices(127,1)
    d = matrices[:,i,j]
    assert np.all(d[:,d[0]==0]==0)
    positive = np.flatnonzero(d[0]>0)
    if len(positive)<4:
        raise ValueError(f"Too few distinct pairs in {path}")
    order = positive[np.argsort(d[0,positive], kind="stable")]
    for k,group in enumerate([positive,*np.array_split(order,4)]):
        ratio = d[:,group].sum(axis=1) / d[0,group].sum()
        values[f"R{k}"] = ratio
        values[f"err{k}"] = ratio/np.exp(KAPPA*c)-1
        values[f"linear{k}"] = ratio/(1+KAPPA*c)-1
    return values


def analyze(folder, first, count):
    with (folder/"metrics.csv").open("w") as out, (folder/"trial_means.csv").open("w") as raw:
        writer, details = csv.writer(out), csv.writer(raw)
        writer.writerow(["p","reading","metric","n","mean","se","sd"])
        details.writerow(["p","id","reading","metric","value"])
        for p in (80,95):
            results, missing = defaultdict(list), []
            for i in range(first,first+count):
                values=trial(folder/f"{p}-{i}")
                if values is None:
                    missing.append(i)
                    continue
                for metric, x in values.items():
                    results[metric].append(x)
                    details.writerows([p,i,h,metric,v] for h,v in enumerate(x))
            print(f"{p}% incomplete IDs {missing}")
            if count-len(missing)<2:
                raise ValueError("too few complete histories")
            data = {k:np.array(x) for k,x in results.items()}
            for k,arr in data.items():
                for h,x in enumerate(arr.T):
                    writer.writerow([p,h,k,len(x),*estimate(x),x.std(ddof=1)])
            for k in ("A","B","W"):
                m,se = estimate(data[k+"diff"][:,-1])
                ok = m>3*se if k=="B" else abs(m)<=4*se
                print(f"{k}: low {data[k+'low'][:,-1].mean():.4f} high {data[k+'high'][:,-1].mean():.4f}"
                      f" difference {m:.4f} SE {se:.4f} expected={ok}")
            print(f"final mean reading {data['C'][:,-1].mean():.4f}, "
                  f"zero ticks {data['zero'][:,-1].mean():.4f}, "
                  f"mean final N {data['population'][:,-1].mean():.1f}")
            if p==95:
                bounds = np.array([[abs(m)+3*se for h in range(1,5)
                                    for m,se in [estimate(data[f"err{k}"][:,h])]] for k in range(5)])
                print(f"kappa={KAPPA:.6f}, max |error|+3SE: overall {bounds[0].max():.5f}, "
                      f"quartiles {bounds[1:].max():.5f}, pass={not missing and bounds.max()<.10}")
                print("mean ratios by reading", np.round(data["R0"].mean(axis=0),4))
            else:
                m,se=estimate(data["R0"][:,-1])
                print(f"final R {m:.4f} SE {se:.4f}, pass={not missing and m+3*se<1}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Validation requires running without -O")
    analyze(Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv)>3 else 128)
