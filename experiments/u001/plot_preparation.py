"""One-site mechanism and five prepared controls from confirmation records."""
from pathlib import Path
import csv
import sys

import matplotlib.pyplot as plt

INK, DIM, TEAL, ORANGE = "#142e42", "#476477", "#007969", "#b34523"
GRAY, GRID = "#99acb8", "#dbe5ea"


def read(root, relative, key):
    with (root/relative/"metrics.csv").open() as f:
        return {(row[key], row["metric"]): (float(row["mean"]), float(row["se"]))
                for row in csv.DictReader(f) if row["size"] == "1048576"}


def plot(root, filename):
    data = read(root, "U-001g.11/864", "shape")
    baseline = read(root, "U-001g.09/640", "arm")
    order = ["star", "uniform", "tree", "ring", "cycle", "path"]
    labels = ["Star", "One site", "Binary tree", "Ring ±1, ±2", "Cycle", "Path"]
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 5.4), gridspec_kw={"width_ratios": [1.02, 1.15]})
    fig.subplots_adjust(left=.126, right=.97, top=.73, bottom=.205, wspace=.32)
    fig.text(.022,.919,"Similar split fractions, sixfold difference in distance",
             fontsize=18, weight="bold", color=INK)
    fig.text(.022,.852, "Uniform legal moves at 1,048,576 sites. Each row uses a different starting graph.",
             fontsize=11, color=DIM)
    for ax, metric in zip(axes, ["split_fraction", "current"]):
        pct = metric == "split_fraction"
        ax.set_ylim(-.53,5.53)
        ax.set_xlim((95.10,95.365) if pct else (0,354))
        ax.set_title("Splits among all graph changes" if pct else "Mean distance between current sites",
                     loc="left", fontsize=12, weight="bold", color=INK, pad=14)
        ax.set_yticks(range(6), labels if pct else [""]*6, color=INK, fontsize=11)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, pad=7)
        ax.tick_params(axis="x", colors=DIM)
        if pct:
            ax.axvspan(95.12,95.22, color="#def1eb")
            ax.axvline(95.17, lw=1.1, ls="--", color=TEAL)
            ticks = [95.10,95.15,95.20,95.25,95.30,95.35]
            ax.set_xticks(ticks, [f"{p:.2f}%" for p in ticks], fontsize=8.6)
        else:
            ax.set_xticks([0, 50, 100, 150, 200, 250, 300])
        for y in range(6):
            ax.axhline(y, lw=.8, color=GRID, zorder=1)
        for y, name in enumerate(order):
            m, err = (baseline if name=="uniform" else data)[name,metric]
            color = ORANGE if name=="star" else INK if name=="uniform" else TEAL
            if pct:
                m, err = m*100, err*100
            else:
                ax.plot([0,m],[y,y], lw=3, color=color, alpha=.40)
            ax.errorbar(m, y, xerr=3*err, color=color, fmt="D" if name=="uniform" else "o",
                        ecolor=color, capsize=4, ms=6.5, lw=1.6, zorder=3)
            ax.annotate(f"{m:.3f}%" if pct else f"{m:.1f}", (m+3*err,y),
                        xytext=(7,0), textcoords="offset points", color=color,
                        weight="bold", fontsize=9.7, va="center", bbox={"facecolor":"white","alpha":.8,"pad":1,"edgecolor":"none"})
    fig.text(.022, .079, "Bars span ±3 graph standard errors. Shading marks the 95.17% ± 0.05 percentage point prediction.",
             fontsize=10, color=DIM)
    fig.text(.022, .031, "Each prepared start has 127 sites and 32 histories. The one-site control has 64 histories. Distance is in hops.",
             fontsize=10, color=DIM)
    fig.savefig(filename, bbox_inches="tight", pad_inches=.16, dpi=145, facecolor="white")


if __name__ == "__main__":
    plot(Path(sys.argv[1]),sys.argv[2])
