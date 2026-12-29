"""Compare the two predeclared dimension probes on the same confirmation graphs."""
import csv
from pathlib import Path
import sys

import matplotlib.pyplot as plt

INK, DIM = "#142e42", "#476477"
ARMS = [(61, "Original inverse", "#16558c", "o"), (62, "Matched neighbor", "#a8441a", "D"),
        (63, "Uniform legal", "#007765", "s"), (64, "Neutral", "#79519c", "^")]


def records(folder, name, arm):
    with (folder/name).open() as f:
        return [r for r in csv.DictReader(f) if int(r["p"]) == arm and int(r["size"]) == 1048576]


def plot(folder, filename):
    fig, (ball, walk) = plt.subplots(1, 2, figsize=(11.6, 5.4), sharey=True)
    fig.subplots_adjust(left=.068, right=.98, top=.724, bottom=.255, wspace=.095)
    fig.text(.024, .92, "Two ways to measure dimension on the same graphs",
             color=INK, fontsize=18, weight="bold")
    fig.text(.024, .856, "At 1,048,576 sites some neighborhood slopes cross three. The return slopes stay close to two.",
             color=DIM, fontsize=11)
    for j, (code, label, color, marker) in enumerate(ARMS):
        v = [r for r in records(folder, "volume.csv", code) if r["filter"] == "interior"
             and float(r["fraction"]) >= .9]
        d = [r for r in records(folder, "slopes.csv", code) if int(r["t"]) >= 16 and int(r["usable"])]
        assert all(not int(r["pass"]) for r in v) and all(not int(r["qualifies"]) for r in d)
        style = dict(label=label, color=color, marker=marker, markersize=5.6, lw=1.75)
        offset = 2**(.047*(j-1.5))
        ball.plot([int(r["r"])*offset for r in v], [float(r["median"]) for r in v], **style)
        walk.errorbar([int(r["t"])*offset for r in d], [float(r["slope"]) for r in d],
                      yerr=[2*float(r["se"]) for r in d], capsize=2, **style)
    for ax, title, var, ticks in [
            (ball, "Neighborhood growth", "Initial radius in hops", [1, 2, 4, 8, 16]),
            (walk, "Walk returns", "Initial steps", [16, 32, 64, 128, 256, 512, 1024, 2048])]:
        ax.set_xscale("log", base=2)
        ax.set_xticks(ticks, [f"{t:,}" for t in ticks])
        ax.set_yticks([1.5, 2, 2.5, 3, 3.5, 4])
        ax.set_ylim(1.38, 4.05)
        ax.grid(axis="y", color="#dbe5ea")
        ax.set_axisbelow(True)
        ax.axhspan(2.8, 3.2, color="#ddede4", zorder=-1)
        ax.axhline(3, color="#47755e", lw=1.2, ls="--")
        ax.set_title(title, loc="left", weight="bold", color=INK, pad=10, fontsize=13)
        ax.set_xlabel(var, color=DIM, labelpad=6)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, pad=6, colors=INK, labelsize=10)
    ball.set_ylabel("Estimated slope", color=DIM, labelpad=9)
    handles, names = ball.get_legend_handles_labels()
    fig.legend(handles, names, loc="lower center", bbox_to_anchor=(.5, .096), ncol=4,
               frameon=False, fontsize=10.7, labelcolor=INK)
    fig.text(.024, .067, "Shading marks 2.8–3.2. Left shows medians at ≥90% interior coverage. Right shows estimates ±2 graph standard errors.",
             color=DIM, fontsize=9.6)
    fig.text(.024, .024, "Each rule has 32 confirmation histories. Markers are offset horizontally to separate overlapping measurements.",
             color=DIM, fontsize=9.6)
    fig.savefig(filename, dpi=145, bbox_inches="tight", pad_inches=.18, facecolor="white")


if __name__ == "__main__":
    plot(Path(sys.argv[1]), sys.argv[2])
