"""Rerun the earlier C++ solver with a dense request at the final step."""

import argparse
from io import BytesIO
from pathlib import Path
import subprocess
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"u004"))
from run_waves import GROUPS, load
from wave_cases import Run, require

JOBS = ("A-19-walk", "A-7-walk", "B-19-walk")
HALF = 84
SIDE = 2*HALF+1


def read_cube(folder, job):
    p = np.fromfile(folder/(job+".bin"), dtype=np.float64).reshape((SIDE,)*3).T
    require(np.isfinite(p).all(), "finite")
    return p


def generate(binary, folder, job):
    key, rule, _ = job.split("-")
    g = GROUPS[key]
    r = Run(g.wall, g.steps, int(rule))
    r.emit("walk", g.center, g.strength, g.rise)
    margin = 2*g.wall-max(max(map(abs, p)) for _, p in r.source)
    margin -= max(map(abs, g.center))+HALF+g.steps
    require(margin > 0, "reflected signal")
    print(job, "margin", margin, "samples", SIDE**3, flush=True)
    header, sources = r.encode().split(b"\n", 1)
    require(header.endswith(b" 0"), "request header")
    buf = BytesIO()
    buf.write(header[:-1]+str(SIDE**3).encode()+b"\n"+sources)
    x0, y0, z0 = g.center
    for z in range(z0-HALF, z0+HALF+1):
        for y in range(y0-HALF, y0+HALF+1):
            buf.write("".join(f"{r.steps} {x} {y} {z}\n"
                              for x in range(x0-HALF, x0+HALF+1)).encode())
    raw = subprocess.run([str(binary.resolve())], input=buf.getvalue(),
                         stdout=subprocess.PIPE, check=True).stdout
    require(len(raw) == SIDE**3*8, "cube size")
    with (folder/(job+".bin")).open("xb") as out:
        out.write(raw)


def compare(folder, ref, job):
    p = read_cube(folder, job)
    center = GROUPS[job.split("-")[0]].center
    r, sparse = load(ref, job)
    n = 0
    for (t, xyz), value in sparse.items():
        idx = tuple(a-b+HALF for a, b in zip(xyz, center))
        if t == r.steps and min(idx) >= 0 and max(idx) < SIDE:
            require(p[idx].tobytes() == np.float64(value).tobytes(), f"overlap {xyz}")
            n += 1
    require(n > 100, "coverage")
    print(job, "identical sparse samples", n, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("ref", type=Path)
    parser.add_argument("--binary", type=Path, help="omit for check only")
    parser.add_argument("jobs", nargs="*")
    args = parser.parse_args()
    for job in args.jobs or JOBS:
        require(job in JOBS, job)
        if args.binary:
            generate(args.binary, args.folder, job)
        compare(args.folder, args.ref, job)
