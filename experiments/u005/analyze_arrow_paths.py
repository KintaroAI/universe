"""Static reachability among all sites and after excluding zero indegree."""
import sys
import numpy as np


def analyze(path, first, count, power):
    sizes = np.array([127, *(2**p for p in range(12, power+1, 2))])
    rows = np.genfromtxt(path, names=True, delimiter=",", dtype=np.int64).reshape(count, 2, -1)
    assert (rows["id"] == np.arange(first, first+count)[:, None, None]).all()
    assert (rows["pure"] == np.arange(2)[:, None]).all() and (rows["n"] == sizes).all()
    assert (5+rows["t"]-2*rows["merges"] == rows["n"]).all()
    assert rows["t"].max() <= 8*sizes[-1] and not rows[:, 1]["merges"].any()
    for arm in (0, 1):
        print("pure", arm, "steps/redraws", *(rows[:, arm, -1][k].sum() for k in ("t", "redraws")))
        for r in rows[:, arm].T:
            n, z, largest, pairs = (r[k] for k in ("n", "zero", "largest", "pairs"))
            assert (pairs >= largest*(largest-1)).all()
            assert (pairs <= (n-z)*(n-z-1)).all()
            assert (r["components"] > z).all()
            assert (largest+z <= n).all()
            missing = 1-pairs/(n*(n-1))
            extra = 1-pairs/((n-z)*(n-z-1))
            if arm:
                assert not (missing.any() or extra.any())
                continue
            print(n[0], "lost, excluding zero", (missing > 0).sum(), (extra > 0).sum())
            for label, values in [("zero", z/n), ("largest", largest/n), ("lost", missing),
                                  ("extra", extra), ("components", r["components"])]:
                print(label, "%.9g ± %.5g" % (values.mean(), values.std(ddof=1)/count**.5))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    analyze(sys.argv[1], *map(int, sys.argv[2:]))
