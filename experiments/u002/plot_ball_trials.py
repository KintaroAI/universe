"""Plot the paired ball and exclusion results. Requires matplotlib."""
import csv
from pathlib import Path
from statistics import mean
from sys import argv

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter


def summary(root, start):
    with (root/f"{start}.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 2048*len(ages)
    by_age = [[r for r in rows if int(r["age"]) == age and int(r["sign"])] for age in ages]
    actions = (lambda x: int(x["fresh"]) > 0, lambda x: int(x["r"]) <= 4,
               lambda x: int(x["all"]), lambda x: int(x["D"]),
               lambda x: int(x["home"]), lambda x: int(x["r"]))
    return [[mean(f(x) for x in group) for group in by_age] for f in actions]


ages = [1, 4, 16, 64, 256, 1024]
x = range(len(ages))
trials = [summary(Path(argv[1]), first) for first in (152000, 154048)]
ink, teal, rust, gray = "#172f47", "#007970", "#bd4524", "#4b5d74"
fig, panels = plt.subplots(1, 2, figsize=(10.2, 5.1))
fig.subplots_adjust(left=.08, bottom=.23, right=.96, top=.68, wspace=.25)
fig.text(.045, .915, "New sites can carry a reading that no small region can see",
         size=15, weight="bold", color=ink)
fig.text(.045, .848, "Each point uses worlds with a surviving sign.  Open and filled circles show independent groups.",
         size=10, color=gray)
for i, (ax, labels, title) in enumerate(zip(
        panels,
        [("Read on new sites alone", "Read within four links", "Entire family new"),
         ("Family diameter", "Radius at original record", "Best possible radius")],
        ["Share of surviving worlds", "Mean distance in links"])):
    ax.set_title(title, loc="left", size=11, color=ink, weight="bold", pad=15)
    for j, name in enumerate(labels):
        color = ((teal, rust, ink), (ink, rust, teal))[i][j]
        for k, data in enumerate(trials):
            ax.plot(x, data[3*i+j], lw=1.8 if k else 1.1, color=color,
                    marker="o", ms=4 if k else 7, mfc=color if k else "white",
                    ls="-" if k else ":", label=name if k else None)
    ax.set_xticks(x, [f"{a:,}×" for a in ages])
    ax.spines[:].set_visible(False)
    ax.tick_params(colors=ink, labelsize=9, length=0, pad=5)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#dde6eb", lw=.8)
    ax.legend(frameon=False, fontsize=8.5, labelcolor=ink, loc="lower left",
              bbox_to_anchor=(-.025, -.37), ncol=2, columnspacing=1, handlelength=1.6)
panels[0].yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
panels[0].set_ylim(-.03, 1.03)
panels[1].set_ylim(0, 24)
fig.text(.045, .025, "Horizontal axis shows graph size relative to detection.  Each group began with 2,048 worlds.",
         size=9, color=gray)
fig.savefig(argv[2], dpi=155, facecolor="white")
