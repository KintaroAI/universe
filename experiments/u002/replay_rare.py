"""Repeat rare GPU cases on the CPU and compare every output byte."""
from concurrent.futures import ThreadPoolExecutor
import csv
from pathlib import Path
import subprocess
from sys import argv
from tempfile import TemporaryDirectory


def cases(root):
    for name, tag, groups in (("fan", "12", (143000, 147096)), ("ball", "15", (152000, 154048))):
        folder = root/("U-002a."+tag)
        for first in groups:
            with (folder/f"{first}.csv").open() as src:
                for row in csv.DictReader(src):
                    if int(row["age"]) != 1024:
                        continue
                    if name == "fan":
                        rare = int(row["initial"]) and not int(row["match"])
                    else:
                        rare = int(row["sign"]) and (not int(row["fresh"]) or int(row["r"]) <= 4)
                    if rare:
                        yield folder, first, int(row["id"]), name


def replay(job):
    folder, first, i, name = job
    old = folder/str(first)/str(i)/(name+".csv")
    with TemporaryDirectory(dir=folder/"validation") as temp:
        command = [folder/"bin"/(name+"_trials"), str(i), str(i+1), "16", temp, "cpu"]
        subprocess.run(command, stdout=subprocess.PIPE, check=True)
        new = Path(temp)/str(i)/(name+".csv")
        if old.read_bytes() != new.read_bytes():
            raise ValueError(f"Changed output for {name} ID {i}")
    return first


if __name__ == "__main__":
    from collections import Counter
    with ThreadPoolExecutor(12) as workers:
        counts = Counter(workers.map(replay, cases(Path(argv[1]))))
    print(counts)
    assert counts == {143000: 2, 147096: 2, 152000: 20, 154048: 29}
