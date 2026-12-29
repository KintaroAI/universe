"""Regenerate the two small illustrations from the NAS experiment histories."""

import argparse
import math
from pathlib import Path
import sys

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"experiments/u004"))
from analyze_ring import CAL, smooth
from ring_field import CASES, ROUNDS, build, jobs, meters
from wave_cases import Q, add, links


BLUE, GOLD, INK, LIGHT = "#007d83", "#bf521c", "#162f45", "#dbe6eb"
mpl.rcParams.update({"text.color": INK, "axes.labelcolor": INK, "xtick.color": INK,
                     "ytick.color": INK, "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.spines.left": False,
                     "axes.edgecolor": LIGHT, "axes.titleweight": "bold",
                     "axes.titlecolor": INK, "axes.titlelocation": "left"})


def finish(fig, name):
    fig.savefig(HERE/name, dpi=148, bbox_inches="tight", pad_inches=.17)
    plt.close(fig)


def fields(folder):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 3.7), layout="constrained")
    rows = []
    for name, kind, stencil, path in jobs(CASES, folder):
        run, counts = build(name, kind, stencil, path.parent)
        samples = run.decode(path.read_bytes())
        origin = np.average(list(counts), weights=list(counts.values()), axis=0)
        unit = CAL*sum(counts.values())/(4*ROUNDS)
        times = np.arange(run.steps-191, run.steps+1)
        weight = smooth(len(times))
        for pos in meters():
            rvec = np.array(pos)-origin
            r = np.linalg.norm(rvec)
            if r < 16:
                continue
            curr = np.zeros((len(times), 3))
            for delta, coeff in links(stencil):
                near = add(pos, delta)
                diffs = [samples[t, near]-samples[t, pos] for t in times]
                curr += np.outer(diffs, delta)*float(coeff)/2
            mean = weight@curr
            err = np.linalg.norm(mean*r*r/unit+rvec/r)
            rows.append((r, -mean@rvec/r/unit, err))
    r, y, err = np.array(rows).T
    assert len(r) == 224 and .0087 < max(err) < .0088
    curve = np.linspace(min(r)-.35, max(r)+.3, 200)
    ax.plot(curve, 1000/curve**2, color=INK, lw=2, label="Fixed inverse-square prediction")
    ax.scatter(r, 1000*y, facecolors="white", edgecolors=BLUE, s=27, label="Measured mean")
    ax.legend(frameon=False, loc="upper right", fontsize=9)
    ax.set(title="Mean inward current", ylabel="Current / calibrated strength  (× 1,000)")
    bx.scatter(r, err*100, color=GOLD, s=18, alpha=.55, edgecolor="none")
    bx.set(title="Full vector error", ylabel="Error relative to prediction  (%)", ylim=(-.02, 1.04))
    bx.axhline(.878, lw=1, ls=":", color=GOLD)
    bx.text(max(r), .904, "Largest error  0.878%", ha="right", color=GOLD)
    for plot in (ax, bx):
        plot.set_xlabel("Distance from source center  (grid units)")
        plot.grid(axis="y", color=LIGHT)
        plot.set_axisbelow(True)
        plot.tick_params(length=0, pad=6)
    finish(fig, "crossing-field.png")


def network(folder):
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.6), layout="constrained")
    rows = [("40–96 Hz", "primary"), ("96–220 Hz", "reserve"),
            ("40–220 Hz", "total"), ("With band cut", "cut")]
    for i, ax in enumerate(axes, 1):
        for k, (label, name) in enumerate(rows):
            values = np.load(folder/(name+".npz"))["scores"][:, i]
            y = 3-k
            cloud = np.linspace(-.21, .21, len(values)-1)
            ax.scatter(values[:-1], y+cloud, color="#7092a8", s=9,
                       marker="o", linewidths=0, alpha=.43)
            ax.scatter(values[-1], y, marker="D", color=GOLD, s=46, edgecolor="white", zorder=5)
            pos = values[-1]+.23
            ax.text(pos, y+.25, f"{values[-1]:.2f}", color=GOLD, fontsize=10, fontweight="bold")
        if i == 1:
            ax.axvline(6, lw=1.1, ls="--", color=INK)
            ax.text(6.09, 3.63, "Threshold  6", fontsize=9)
        ax.set(xlim=(0, 9.6), ylim=(-.47, 3.95), yticks=[3, 2, 1, 0],
               yticklabels=[s for s, _ in rows] if i == 1 else [],
               title=["Outside the scalar line", "Outside the tensor plane"][i-1],
               xlabel="Normalized residual amplitude")
        ax.grid(axis="x", color=LIGHT)
        ax.axhline(1.5, lw=.8, color=LIGHT)
        ax.set_axisbelow(True)
        ax.tick_params(length=0, pad=6)
    finish(fig, "detector-residuals.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiments", type=Path)
    settings = parser.parse_args()
    fields(settings.experiments/"U-004c.01")
    network(settings.experiments/"U-007a.03")
