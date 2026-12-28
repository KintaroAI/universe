"""Regenerate the two-panel U-001d confirmation figure from analyzed rows."""

import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt


def read(folder, table):
    with (folder / f"{table}.csv").open() as source:
        return [row for row in csv.DictReader(source)
                if (row["rule"], row["p"], row["n"], row["t"]) == ("both", "95", "511", "16")]


def main(folder, target):
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.85), layout="constrained")
    fig.suptitle("Equal split rates, different starting graphs", fontsize=15, weight="bold")
    left, right = axes
    rates, slopes = read(folder, "separation"), read(folder, "slopes")
    for shape, label, color, marker in (("path", "Path", "#1a6985", "o"),
                                        ("tree", "Binary tree", "#ad4312", "s")):
        rows = [r for r in rates if r["shape"] == shape]
        left.errorbar([int(r["lower"]) for r in rows], [float(r["mean"]) for r in rows],
                      yerr=[3*float(r["se"]) for r in rows], color=color, marker=marker,
                      label=label, capsize=3)
        rows = [r for r in slopes if r["shape"] == shape and int(r["usable"])]
        x = [int(r["r"]) for r in rows]
        right.fill_between(x, [float(r["q1"]) for r in rows], [float(r["q3"]) for r in rows],
                           color=color, alpha=.17)
        right.plot(x, [float(r["median"]) for r in rows], color=color, marker=marker, label=label)

    for axis, max_power in zip(axes, [8, 6]):
        axis.spines[["top", "right"]].set_visible(False)
        axis.set_xscale("log", base=2)
        ticks = [2**i for i in range(max_power + 1)]
        axis.set_xticks(ticks, ticks)
        axis.grid(axis="y", alpha=.2)
    left.set(xlabel="Initial separation bin, lower limit (hops)",
             ylabel="Final / initial distance", ylim=(.9, 3.25))
    left.axhline(1, ls=":", color="#565656", lw=1.3)
    left.legend(frameon=False, loc="upper right")
    right.set(xlabel="Radius (hops)", ylabel="Ball growth slope", ylim=(.55, 3.8))
    right.axhline(3, ls=":", color="#565656", lw=1.3)
    right.text(1, 3.09, "3D reference", color="#494949")
    right.annotate("All tree origins\nsaturate by here", xy=(32, 2.85), xytext=(32, 2.0),
                   va="center", ha="center", fontsize=9, color="#90370e",
                   arrowprops={"arrowstyle": "->", "color": "#90370e"})
    fig.savefig(target, dpi=155)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
