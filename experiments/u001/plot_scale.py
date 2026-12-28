"""U-001e. Plot independent confirmation data only."""
import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from analyze_scale import SIZES


def render(folder, output):
    with (folder / "metrics.csv").open() as src:
        metrics = list(csv.DictReader(src))
    with (folder / "dimension.csv").open() as src:
        dimensions = list(csv.DictReader(src))
    fig, panels = plt.subplots(1, 3, figsize=(11.6, 3.7), layout="constrained")
    fig.suptitle("Old pairs and local neighborhoods as the graph grows", weight="bold", fontsize=15)
    for idx, p in enumerate(("80", "95")):
        panel = panels[idx]
        panel.set_title(f"{p}% splitting")
        panel.set_xscale("log", base=2)
        panel.set_xticks(SIZES, [f"$2^{{{x}}}$" for x in range(12, 21, 2)])
        panel.set_xlabel("Current sites")
        panel.set_ylabel("Final / initial distance")
        panel.axhline(1, ls="--", color="#666", lw=1)
        for shape, color, label in [("path", "#1a6985", "Path"), ("tree", "#ad4312", "Tree")]:
            rows = [r for r in metrics if r["shape"] == shape and r["p"] == p and r["metric"] == "R"]
            panel.errorbar(SIZES, [float(x["mean"]) for x in rows],
                           yerr=[3*float(x["se"]) for x in rows], color=color, label=label,
                           marker="o" if shape == "path" else "s", capsize=3, lw=1.8)
            if idx == 1:
                rows = [r for r in dimensions if r["shape"] == shape and r["p"] == p
                        and r["size"] == str(SIZES[-1]) and r["filter"] == "interior"
                        and float(r["fraction"]) >= .9]
                x = np.array([int(r["r"]) for r in rows])
                panels[2].fill_between(x, [float(r["q1"]) for r in rows],
                                      [float(r["q3"]) for r in rows], color=color, alpha=.14)
                panels[2].plot(x, [float(r["median"]) for r in rows], color=color, label=label,
                               marker="o" if shape == "path" else "s",
                               linestyle="-" if shape == "path" else "--")
    panels[0].legend(loc="upper right", frameon=False, ncols=2)
    panels[2].set(title="95% splitting at $2^{20}$ sites", xlabel="Radius (hops)",
                  ylabel="Ball growth slope", ylim=(.8, 4.5))
    panels[2].axhspan(2.8, 3.2, color="#888", alpha=.15)
    panels[2].set_xscale("log", base=2)
    ticks = [1, 2, 4, 8, 16, 32]
    panels[2].set_xticks(ticks, ticks)
    for axis in panels:
        axis.spines[["top", "right"]].set_visible(False)
        axis.grid(axis="y", alpha=.16)
    fig.savefig(output, dpi=150)


if __name__ == "__main__":
    render(Path(sys.argv[1]), sys.argv[2])
