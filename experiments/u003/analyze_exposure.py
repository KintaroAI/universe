"""Evaluate paired radius-three predictions on new graphs."""
import sys

import numpy as np


def report(path, first):
    data = np.genfromtxt(path, delimiter=",", names=True).reshape(4096,2)
    assert np.all(data["id"] == np.arange(first, first+4096)[:, None])
    assert np.all(data["supported"] == [1,0])
    assert np.all(data["exposure"]>0)
    print("metric           support   control    change     SE    test")
    values = {key:data[key] for key in ("initial","exposure","source")}
    values["residual"] = data["source"] - .90*data["exposure"]
    for key, x in values.items():
        diff = x[:, 0]-x[:, 1]
        se = diff.std(ddof=1)/np.sqrt(len(x))
        ok = abs(diff.mean())<=4*se if key=="residual" else diff.mean()+3*se<0
        print(f"{key:13} {x[:,0].mean():9.4f} {x[:,1].mean():9.4f} "
              f"{diff.mean():8.4f} {se:7.4f} {ok}")


if __name__ == "__main__":
    report(sys.argv[1], int(sys.argv[2]))
