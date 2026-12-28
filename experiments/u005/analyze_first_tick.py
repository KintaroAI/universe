"""Check finite-horizon moment identities including all unfinished trajectories."""
from itertools import product
from math import prod, sqrt
from pathlib import Path
import sys

import numpy as np


def analyze(path,first):
    data=np.loadtxt(path,dtype=int,delimiter=",",skiprows=1).reshape(16384,16,7)
    assert np.all(data[:,:,0]==np.arange(first,first+len(data))[:,None])
    worst=count_worst=0
    print("shape p k unfinished score se hits_only_mean")
    for j,(s,p,k) in enumerate(product((0,1),(60,80,95,100),(1,4))):
        rows=data[:,j,:]
        assert np.all(rows[:,1:4]==[s,p,k])
        hit=rows[:,4].astype(bool)
        assert np.all(rows[~hit,5]==256) and np.all(rows[:,5]<=256)
        d=rows[:,6]
        alpha=(2*p-100)/100
        score=d*(1-hit*alpha/k)
        se=score.std(ddof=1)/sqrt(len(rows))
        z=abs(score.mean()-4)/se
        worst=max(worst,z)
        assert z<=5, (s,p,k,z)
        unfinished=(~hit).sum()
        if p==100:
            prob=prod(1-k/(14+t) for t in range(256))
            error=abs(unfinished-len(rows)*prob)
            sigma=sqrt(len(rows)*prob*(1-prob))
            assert error<=max(5*sigma,5)
            count_worst=max(count_worst,error/sigma)
        print(f"{s} {p:3} {k} {unfinished:5} {score.mean():.4f} {se:.4f} {d[hit].mean():.4f}")
    print(f"max abs residual / SE: score {worst:.4f} count {count_worst:.4f}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    analyze(Path(sys.argv[1]),int(sys.argv[2]))
