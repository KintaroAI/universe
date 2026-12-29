"""Regenerate the two figures from the confirmation histories only."""
from collections import defaultdict
import csv
from pathlib import Path
from statistics import mean
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import Polygon


INK = "#162f42"
BLUE = "#20539e"
GREEN = "#007568"
RED = "#b44a23"
FINE = "#cfd9e1"
HERE = Path(__file__).resolve().parent
plt.rcParams.update({"text.color": INK, "axes.labelcolor": INK, "xtick.color": INK,
                     "ytick.color": INK, "font.size": 10, "axes.titleweight": "bold",
                     "axes.titlecolor": INK, "axes.titlepad": 13})


def read(path, key, keep=lambda r: True):
    result = defaultdict(list)
    with path.open() as src:
        for row in csv.DictReader(src):
            r = {k: int(v) for k, v in row.items()}
            if keep(r):
                result[r[key]].append(r)
    return result


def base(ax):
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#e3e9ed", lw=.9)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color(FINE)
    ax.tick_params(length=0, pad=6)


def loops(root):
    static = read(root/"U-002a.07/46256.csv", "age")
    returns = read(root/"U-005a.22/56512.csv", "age")
    ages = [1, 4, 16, 64, 256]
    fig, axes = plt.subplots(1, 2, figsize=(10.8, 4.35))
    fig.subplots_adjust(left=.065, right=.985, top=.81, bottom=.3, wspace=.26)
    fig.text(.035, .935, "What fraction of the original loop information can be read?",
             fontsize=15, weight="bold")
    for ax, data, title, lines in [
        (axes[0], static, "A snapshot of the whole graph", [
            ("D", "All surviving information", INK, "o"),
            ("new", "Using only new sites", GREEN, "s"),
            ("all8", "Using at most eight links", RED, "^")]),
        (axes[1], returns, "Messages launched at 63 sites", [
            ("anybroad", "Broadcast, pooled across sites", INK, "o"),
            ("broad", "Broadcast back to source", GREEN, "s"),
            ("edge", "Selected links back to source", RED, "^")])]:
        base(ax)
        ax.set_title(title, loc="left")
        assert sorted(data) == ages
        for key, label, color, marker in lines:
            y = [100*mean(r[key]/r["initial"] for r in data[j]) for j in ages]
            ax.plot(range(5), y, marker=marker, color=color, lw=2.35, markersize=5.5,
                    label=label)
            dy = 4 if key == "D" else -5 if key == "new" else 0
            ax.text(4.16, y[-1]+dy, f"{y[-1]:.1f}%", ha="left", va="center",
                    color=color, fontsize=10, weight="bold")
        ax.set_xticks(range(5), [f"{v}×" for v in ages])
        ax.set_yticks(range(0, 101, 25), [f"{v}%" for v in range(0, 101, 25)])
        ax.set(xlim=(-.12, 5.06), ylim=(-4, 107), xlabel="Size relative to placement")
        ax.legend(loc="upper left", bbox_to_anchor=(-.025, -.26), frameon=False,
                  fontsize=9.4, labelspacing=.35, borderpad=0)
    fig.savefig(HERE/"loop-information.png", dpi=144, facecolor="white")


def strip(root):
    data = read(root/"U-001g.17/50048.csv", "j", lambda r: not r["alt"])
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.8, 3.9), gridspec_kw={"width_ratios": [1.35, 1]})
    fig.subplots_adjust(left=.045, right=.973, top=.76, bottom=.19, wspace=.21)
    fig.text(.035, .916, "The strip grows while old neighbors stay close", fontsize=15, weight="bold")
    a.set_title("One possible interior of the strip", loc="left")
    a.set_xlim(-.7, 10.7)
    a.set_ylim(-1.75, 1.8)
    a.axis("off")
    xy = [(i, .57*(-1)**i) for i in range(11)]
    a.add_patch(Polygon(xy[4:7], fc="#f5e3ce", ec="none"))
    for i in range(10):
        pts = [xy[i], xy[i+1]]
        a.plot(*zip(*pts), color=RED if i == 4 else "#9cabb6", lw=3 if i == 4 else 1.25, zorder=1)
    for i in (0, 1):
        a.plot(*zip(*xy[i::2]), color=GREEN, lw=2.7, zorder=2)
        for side in (-1, 1):
            x, y = xy[i::2][0 if side == -1 else -1]
            a.plot([x, x+side], [y, y], color=GREEN, ls=":", lw=2)
    a.scatter(*zip(*xy), s=80, color="white", edgecolor=GREEN, lw=1.6, zorder=3)
    for i, label, color in [(4, "Sender", INK), (5, "Receiver", RED)]:
        x, y = xy[i]
        a.scatter(x, y, s=115, color=color, zorder=4)
        a.text(x, 1.67*y, label, color=color, ha="center", va="center", weight="bold")
    a.text(5, 1.46, "A selected relay follows the perimeter.", ha="center", color=GREEN)
    a.text(5, -1.54, "A broadcast can cross the shaded face.", ha="center", color=INK)
    base(b)
    b.set_title("Mean separation in links", loc="left")
    for key, label, color in (("diameter", "Current diameter", INK), ("hops", "Same old pair", GREEN)):
        x = [32, 64, 128]
        y = [mean(r[key] for r in data[j]) for j in x]
        b.plot(x, y, marker="o", color=color, lw=2.3)
        b.text(134, y[-1], f"{y[-1]:.1f}", ha="left", va="center", color=color, weight="bold")
        b.text(60, y[1]+40 if key == "diameter" else y[1]+12, label, color=color, ha="center", fontsize=9.8)
    b.set(xticks=x, yticks=[0, 40, 80, 120, 160], xlim=(27, 154), ylim=(0, 170),
          xlabel="Ticks at the boundary")
    fig.savefig(HERE/"growing-strip.png", dpi=144, facecolor="white")


if __name__ == "__main__":
    loops(Path(sys.argv[1]))
    strip(Path(sys.argv[1]))
