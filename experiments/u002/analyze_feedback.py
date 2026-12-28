"""Compare support effects by matched growth schedule, including ablation."""
import csv
from pathlib import Path
import sys

from analyze_tracks import compare, estimate


def analyze(folder, first):
    print("Uniform arm")
    baseline = compare(folder/"uniform.csv", first, 1024)
    print("Local weight")
    changed = compare(folder/"weighted.csv", first, 1024)
    with (folder/"ablation.csv").open("w") as out:
        writer = csv.writer(out)
        writer.writerow(["metric", "change", "se", "pass"])
        passed = []
        for metric, v in changed.items():
            gain, se = estimate(v - baseline[metric])
            delta, error = estimate(v)
            ok = gain > 3*se and delta > 3*error
            writer.writerow([metric, gain, se, int(ok)])
            passed.append(ok)
            print(f"{metric} effect of feedback {gain:+.6f} SE {se:.6f} pass={ok}")
        print("All three ablations pass:", all(passed))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O for integrity checks")
    analyze(Path(sys.argv[1]), int(sys.argv[2]))
