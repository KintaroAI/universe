"""Replay every all-new success and final four-link recovery with slow checks."""
import csv
from pathlib import Path
import subprocess
import sys

folder = Path(sys.argv[1])
for start in (157000, 222536):
    trials = []
    with (folder/f"{start}.csv").open() as src:
        for r in csv.DictReader(src):
            if any(int(r[arm+k]) for arm in "es"
                   for k in ("new2", "new4", "new16", "new64", "now64")):
                trials.append(r)
    total = 0
    for r in trials:
        i = int(r["id"])
        cmd = [str(folder/"bin"/"stretch_trials"), str(i), str(i+1), "validate"]
        row, = csv.DictReader(subprocess.check_output(cmd, text=True).splitlines())
        assert row == r
        if r["enew64"] == "1" or r["snew64"] == "1":
            print("new at 64", i, r["enew64"], r["snew64"])
            total += 1
    print(start, "replayed", len(trials), "new at 64", total)
    assert total and len(trials) > 20
