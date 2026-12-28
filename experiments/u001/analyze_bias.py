"""Summarize the two cohorts of U-001g.10 separately."""
import sys
import numpy as np


def summarize(x):
    n = x["n"]
    b, c = x["B"], x["C"]
    k = 2*x["m"]/n
    deficit = 2*n-x["m"]
    assert np.array_equal(deficit, 3+x["F"]-x["H"])
    assert np.all(b + 28*deficit >= 10*c)
    p = b/(b+c)
    lower = (10-28*deficit/(b+c))/11
    assert np.all(p >= lower)
    for label, a in [
        ("mean degree", k), ("variance", x["square"]/n-k*k),
        ("leaves", x["leaves"]), ("active fraction", x["active"]/n),
        ("fallback returns", x["fallback_returns"]),
        ("births/site", b/n), ("deaths/site", c/n),
        ("F", x["F"]), ("H", x["H"]), ("deficit", deficit),
        ("split floor", lower), ("instantaneous p", p)
    ]:
        print(f"{label:<18} {a.mean():.9f} ± {a.std(ddof=1)/len(a)**.5:.9f} "
              f"range {a.min():.9f} {a.max():.9f}")
    print("legal actions", x["t"].sum())


if __name__ == "__main__":
    rows = np.genfromtxt(sys.argv[1], delimiter=",", names=True, dtype=np.int64)
    for first in (576, 640):
        sample = rows[(rows["n"] == 2**20) & (rows["id"]//64 == first//64)]
        assert np.array_equal(sample["id"], np.arange(first, first+64))
        summarize(sample)
