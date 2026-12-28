"""Test U-003a.02 source residuals on individual shells and balances on balls."""
import csv
from pathlib import Path
import sys

import numpy as np


def estimate(values):
    return values.mean(), values.std(ddof=1)/np.sqrt(len(values))


def read(folder, arm, first):
    raw = np.genfromtxt(folder / f"{arm}.csv", names=True, delimiter=",", dtype=int).reshape(1024, 2, 4)
    assert np.all(raw["id"] == np.arange(first, first+1024)[:, None, None])
    assert np.all(raw["support"] == np.array([1, 0])[None, :, None])
    assert np.all(raw["steps"] == raw["steps"][:, :1, :1])
    assert np.all(raw["r"] == np.arange(4))
    assert np.all(raw["initial"][:, 0, 1] == raw["initial"][:, 1, 1])
    assert np.all(raw["initial"][:, :, 0] == 1) and np.all(raw["final"][:, :, 0] == 1)
    assert np.all(raw["birth2"] % 2 == 0)
    assert np.all((raw["death2"]-raw["merge_cross"]) % 2 == 0)
    assert np.all(raw["death2"] >= raw["merge_cross"])
    return raw


def analyze(folder, first):
    with (folder/"estimates.csv").open("w") as file:
        writer = csv.writer(file)
        writer.writerow("arm group r metric mean se".split())
        schedules = []
        for arm in ("uniform", "weighted"):
            data = read(folder, arm, first)
            schedules.append(data["steps"])
            for r in range(4):
                rows = data[:, :, r]

                def shell(key):
                    return (rows[key] - (data[key][:, :, r-1] if r else 0))/2

                births, losses = shell("birth2"), shell("death2")
                assert np.all(births>=0) and np.all(losses>=0)
                shell_delta = 2*(shell("final")-shell("initial"))
                assert np.all(shell_delta == births-losses+shell("in2")-shell("out2"))
                source = (rows["birth2"]-rows["death2"])/2
                change = rows["final"]-rows["initial"]
                assert np.all(change == source+(rows["in2"]-rows["out2"])/2)
                measures = dict(shell_births=births, shell_losses=losses, shell_source=births-losses,
                                residual=births-.95*(births+losses), shell_change=shell_delta,
                                source=source, change=change, initial=rows["initial"], final=rows["final"],
                                entries=rows["in2"]/2, exits=rows["out2"]/2,
                                split_cross=rows["split_cross"], merge_cross=rows["merge_cross"],
                                shrank=((source>0)&(change<0)).astype(int),
                                half_gap=.5*source-change)
                for k, x in measures.items():
                    for label, v in zip(("support", "isolated", "paired"),
                                        (x[:, 0], x[:, 1], x[:, 0]-x[:, 1])):
                        writer.writerow([arm, label, r, k, *estimate(v)])
                for j, label in enumerate(("support", "isolated")):
                    rate = births[:, j].sum()/(births[:, j]+losses[:, j]).sum()
                    error, se = estimate(measures["residual"][:, j])
                    mean, d = estimate(measures["shell_source"][:, j])
                    gap, sigma = estimate(measures["half_gap"][:, j])
                    fields = [source, change, measures["entries"], measures["exits"], measures["shrank"]]
                    print(f"{arm} {label} r={r} shell p={rate:.5f} z={error/se:.2f} "
                          f"ball source, change, in, out, shrink_prob:",
                          " ".join(f"{x[:,j].mean():.4f}" for x in fields))
                    if abs(error)>4*se or mean<=3*d:
                        print("FLAG residual or nonpositive production", arm, label, r)
                    if r == 1:
                        print(f"  half gap {gap:.5f} SE {sigma:.5f} pass={gap>3*sigma}")
        assert np.array_equal(*schedules)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to check raw rows")
    analyze(Path(sys.argv[1]), int(sys.argv[2]))
