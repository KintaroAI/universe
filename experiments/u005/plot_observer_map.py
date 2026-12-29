"""Plot the two U-005a.26 groups. Requires matplotlib."""
import csv
from pathlib import Path
from statistics import mean
from sys import argv

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter


def read(root, first):
    with (root/f"{first}.csv").open() as src:
        data = list(csv.DictReader(src))
    groups = [[row for row in data if int(row["age"]) == a] for a in ages]
    assert len(groups[0]) == 512
    return [[len(g)/512 for g in groups]] + [
        [mean(float(r[key]) for r in g) for g in groups]
        for key in ("any_read", "home_read", "g", "homeL", "avgL")]


ages = [1, 4, 16, 64, 256]
x = list(range(5))
series = [read(Path(argv[1]), first) for first in (136000, 136512)]
ink, green, red = "#182d44", "#00786a", "#c44220"
fig, axs = plt.subplots(1, 2, figsize=(9.4, 4.3))
fig.subplots_adjust(left=.08, bottom=.25, right=.975, top=.79, wspace=.22)
fig.text(.05, .925, "An old loop can survive while every observer misses it",
         color=ink, size=15, weight="bold")
fig.text(.05, .86, "Two groups of 512 worlds each.  Filled circles show the second group.",
         color=ink, size=10)
for j, (ax, title, names) in enumerate(zip(
        axs, ["Worlds at launch", "Shortest odd return in links"],
        [("Sign survives", "Any reader", "Original record reads"),
         ("Best site", "Original record", "Mean over all sites")])):
    ax.set_title(title, loc="left", color=ink, fontsize=11, weight="bold")
    for i, name in enumerate(names):
        color = (ink, green, red)[i]
        for k, data in enumerate(series):
            ax.plot(x, data[3*j+i], color=color, lw=2 if k else 1, ls="-" if k else ":",
                    marker="o", ms=4 if k else 7, mfc=color if k else "white",
                    label=name if k else None)
    ax.set_xticks(x, [f"{a}×" for a in ages])
    ax.set_xlabel("Launch size relative to detection", color=ink)
    ax.spines[:].set_visible(False)
    ax.tick_params(axis="both", length=0, pad=5, colors=ink)
    ax.grid(axis="y", color="#e0e5eb", lw=.8)
    ax.set_axisbelow(True)
    ax.legend(fontsize=8.5, frameon=False, loc="upper right" if not j else "upper left",
              bbox_to_anchor=(1, .885) if not j else (0, 1.02), labelcolor=ink)
axs[0].yaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
axs[0].set_ylim(-.035, 1.04)
axs[1].set_ylim(0, 48)
fig.text(.05, .065, "Survival uses all worlds. Readout and lengths use worlds with a surviving sign at launch.",
         color=ink, size=9)
fig.text(.05, .025, "Each site starts a fresh broadcast and has until the next quadrupling to hear both parities.",
         color=ink, size=9)
fig.savefig(argv[2], dpi=155, facecolor="white")
