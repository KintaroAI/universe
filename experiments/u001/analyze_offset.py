"""U-001e.02. Freeze the calibration before testing a second cohort."""
import csv
from itertools import product
from pathlib import Path
import sys

import numpy as np

from analyze_scale import initial_geometry, mean_se, SIZES


def read(path):
    data = {}
    with path.open() as file:
        for row in csv.DictReader(file):
            key = (row["shape"], int(row["p"]), int(row["size"]), row["metric"])
            data.setdefault(key, []).append(float(row["value"]))
    return data


def calibrate(folder):
    data = read(folder / "development" / "trials.csv")
    with (folder / "predictions.csv").open("w") as out:
        writer = csv.writer(out)
        writer.writerow("shape p lower d_mean a b offset_prediction far_prediction".split())
        for shape, p in product(("path", "tree"), (80, 95)):
            distances, _, _, bins, *_ = initial_geometry(shape)
            d = [np.mean(distances[bins == k]) for k in range(bins.max()+1)]
            adjacent = np.mean(data[shape, p, SIZES[-1], "bin1"])
            far = np.mean(data[shape, p, SIZES[-1], f"bin{1<<bins.max()}"])
            b = (adjacent - far)/(1/d[0] - 1/d[-1])
            a = adjacent - b/d[0]
            for k, m in enumerate(d):
                writer.writerow([shape, p, 1<<k, m, a, b, a + b/m, far])
            print(f"{shape} {p}: a={a:.5f}, b={b:.5f}, far={far:.5f}")


def test(folder):
    data = read(folder / "confirmation" / "trials.csv")
    with (folder / "predictions.csv").open() as file:
        predictions = list(csv.DictReader(file))
    with (folder / "residuals.csv").open("w") as file:
        writer = csv.writer(file)
        writer.writerow("shape p lower observed se prediction offset_error far_error late_factor".split())
        for shape, p in product(("path", "tree"), (80, 95)):
            effect, baseline, late = [], [], []
            for row in predictions:
                if row["shape"] != shape or int(row["p"]) != p:
                    continue
                key = "bin"+row["lower"]
                observed, se = mean_se(data[shape, p, SIZES[-1], key])
                previous = np.mean(data[shape, p, SIZES[-2], key])
                pred = float(row["offset_prediction"])
                e1 = pred / observed - 1
                e0 = float(row["far_prediction"]) / observed - 1
                effect.append(abs(e1))
                baseline.append(abs(e0))
                late.append(observed / previous)
                writer.writerow([shape, p, row["lower"], observed, se, pred, e1, e0, late[-1]])
            print(f"{shape} {p} offset mean error {np.mean(effect):.4f}, "
                  f"max {max(effect):.4f}, baseline mean {np.mean(baseline):.4f}, "
                  f"pass={np.mean(effect)<.05 and max(effect)<.1}")
            if p == 95:
                late.append(np.mean(data[shape, p, SIZES[-1], "current_distance"]) /
                            np.mean(data[shape, p, SIZES[-2], "current_distance"]))
                print(f"  late factors {min(late):.4f} to {max(late):.4f}, "
                      f"pass={all(abs(x/1.29 - 1)<.05 for x in late)}")
            else:
                ratio = np.mean(data[shape, p, SIZES[-1], "R"])
                gain = np.mean(data[shape, p, SIZES[-1], "gain"])
                hubs = (np.mean(data[shape, p, SIZES[-1], "degree_max"]) /
                        np.mean(data[shape, 95, SIZES[-1], "degree_max"]))
                print(f"  gain {gain:.4f}, R {ratio:.4f}, max degree ratio {hubs:.4f}, "
                      f"pass={gain<0 and (shape!='path' or ratio<1) and hubs>10}")


if __name__ == "__main__":
    {"calibrate": calibrate, "test": test}[sys.argv[1]](Path(sys.argv[2]))
