"""Validate the matched U-001d screen and apply the frozen decision rules."""

import argparse
import csv
import math
import statistics as stats
from collections import defaultdict
from itertools import product
from pathlib import Path


def records(folder, table):
    with (folder / (table + ".csv")).open() as source:
        for row in csv.DictReader(source):
            key = row.pop("rule"), int(row.pop("p")), row.pop("shape"), int(row.pop("n"))
            yield key, int(row.pop("id")), int(row.pop("t")), {k: int(v) for k, v in row.items()}


def estimate(values):
    values = list(values)
    return stats.mean(values), stats.stdev(values) / math.sqrt(len(values))


def measure(row):
    return (row["current"] / row["initial"],
            (row["edges"] - row["vertices"] + 1) / row["vertices"],
            row["coincident"] / row["pairs"],
            row["fallback"] / row["splits"])


def evaluate(folder, first, rules, probs):
    expected = set(product(rules, probs, ("path", "tree"), (127, 511)))
    data, events = defaultdict(dict), {}
    for key, i, t, row in records(folder, "summary"):
        rule, p, shape, n = key
        assert key in expected and (i, t) not in data[key]
        assert row["pairs"] == n * (n - 1) // 2
        v, m = row["vertices"], row["edges"]
        if v == 1:
            raise ValueError(f"Stalled series {key} {i} at {t} (screen fails)")
        assert v == n + 2 * row["splits"] - t * n
        assert events.setdefault((p, shape, n, i, t), v) == v
        assert m >= v - 1 and (rule not in ("leaf", "transfer") or m == v - 1)
        data[key][i, t] = row
    assert set(data) == expected
    print("rule      p   seed   n   R1     R4    R16    SE16    gain   SEgain    b4    b16   coal%  miss%  pass")
    passed = defaultdict(int)
    max_z = 0
    with (folder / "estimates.csv").open("w") as out:
        writer = csv.writer(out)
        writer.writerow(["rule", "p", "shape", "n", "metric", "mean", "se"])
        for key, group in sorted(data.items()):
            rule, p, shape, n = key
            ids = range(first, first + 64)
            assert set(group) == set(product(ids, (1, 4, 16)))
            series = {}
            for t in (1, 4, 16):
                columns = zip(*(measure(group[i, t]) for i in ids))
                for label, values in zip(("R", "b", "coincident", "fallback"), columns):
                    series[label + str(t)] = values
                if rule in ("leaf", "share"):
                    prev = series.get("R" + str(t//4), [1] * 64)
                    assert all(x <= y for x, y in zip(series[f"R{t}"], prev))
                if rule == "transfer":
                    residual = [r - (group[i, t]["vertices"] - 1)/(n-1)
                                for i, r in zip(ids, series[f"R{t}"])]
                    series[f"residual{t}"] = residual
                    mean, se = estimate(residual)
                    max_z = max(max_z, abs(mean) / se)
            series["gain"] = [x - y for x, y in zip(series["R16"], series["R4"])]
            results = {k: estimate(v) for k, v in series.items()}
            for k, (mean, se) in results.items():
                writer.writerow([*key, k, mean, se])
            ok = all(results[k][0] - 3*results[k][1] > lower for k, lower in
                     (("R16", 1), ("gain", 0), ("b4", 0.05), ("b16", 0.05)))
            passed[rule, p] += int(ok)
            print(f"{rule:8} {p} {shape:>6} {n} " +
                  " ".join(f"{x:6.3f}" for x in (results["R1"][0], results["R4"][0],
                           *results["R16"], *results["gain"], results["b4"][0],
                           results["b16"][0])) +
                  f" {100*results['coincident16'][0]:6.2f} {100*results['fallback16'][0]:6.2f} {ok}")
    print(f"Largest absolute transfer residual / SE = {max_z:.3f}")
    print("All four cells pass for", sorted(k for k, v in passed.items() if v == 4))
    if max_z > 4:
        raise ValueError("Investigate transfer residual")
    return data


def diagnostics(folder, data):
    sizes = defaultdict(lambda: [0, 0])
    for key, i, t, row in records(folder, "degrees"):
        counts = sizes[key, i, t]
        counts[0] += row["frequency"]
        counts[1] += row["degree"] * row["frequency"]
    rates, totals = defaultdict(list), defaultdict(lambda: [0]*4)
    cols = ["pairs", "coincident", "initial", "current"]
    for key, i, t, row in records(folder, "bins"):
        rates[key, t, row["lower"]].append(row["current"] / row["initial"])
        for j, field in enumerate(cols):
            totals[key, i, t][j] += row[field]
    with (folder / "separation.csv").open("w") as out:
        writer = csv.writer(out)
        writer.writerow(["rule", "p", "shape", "n", "t", "lower", "mean", "se"])
        for (key, t, lower), values in sorted(rates.items()):
            assert len(values) == 64
            writer.writerow([*key, t, lower, *estimate(values)])
    origins = defaultdict(set)
    slopes = defaultdict(list)
    skipped = defaultdict(int)
    for key, i, t, row in records(folder, "balls"):
        seen = origins[key, i, t]
        assert row["origin"] not in seen
        seen.add(row["origin"])
        n = data[key][i, t]["vertices"]
        for power in range(7):
            r = 1 << power
            a, b = row[f"B{r}"], row[f"B{2*r}"]
            assert 1 <= a <= b <= n and (b == n) == (row["ecc"] <= 2*r)
            if b == n:
                skipped[key, t, r] += 1
            else:
                slopes[key, t, r].append(math.log2(b/a))
    for key, rows in data.items():
        for (i, t), row in rows.items():
            assert sizes[key, i, t] == [row["vertices"], 2 * row["edges"]]
            assert totals[key, i, t] == [row[k] for k in cols]
            assert len(origins[key, i, t]) == min(32, row["vertices"])
    with (folder / "slopes.csv").open("w") as out:
        writer = csv.writer(out)
        writer.writerow(["rule", "p", "shape", "n", "t", "r", "missing", "usable", "q1", "median", "q3"])
        for k in sorted(set(slopes) | set(skipped)):
            key, t, r = k
            values = slopes[k]
            q = stats.quantiles(values, n=4, method="inclusive") if len(values) > 1 else values * 3
            writer.writerow([*key, t, r, skipped[k], len(values), *q])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("first", type=int)
    args = parser.parse_args()
    if not __debug__:
        parser.error("Validation requires running without -O")
    data = evaluate(args.folder, args.first, ("leaf", "share", "transfer", "both"), (60, 80, 95))
    diagnostics(args.folder, data)


if __name__ == "__main__":
    main()
