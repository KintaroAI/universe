"""Rebuild the held-out regime change comparison."""
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np

from analyze_switch import load_branches, moments


def plot(folder, output):
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.6, 4.0), layout="constrained")
    fig.suptitle("Same starting graph, different future split rates", weight="bold", fontsize=15)
    blue, orange, ink = "#1a6985", "#ad4312", "#192f3d"
    d = load_branches(folder, 128, 95)
    pct = d["future"][0, :, 0]
    p = pct/100
    h = (p*d["S"][:, :, 0]-(1-p)*d["M"][:, :, 0])/d["D"][:, :, 0]
    y = d["D"]/d["D"][:, :, :1]
    predicted = np.exp(h*d["ticks"][:, :, 2]/256)
    a.axhline(1, color="#777", ls=":", lw=1)
    a.plot(pct, predicted.mean(axis=0), color=ink, ls="--", lw=1.7, label="From initial links")
    mean, se = moments(y[:, :, 2])
    a.errorbar(pct, mean, 3*se, fmt="o", color=blue, capsize=4, label="Measured")
    a.set(title="After one mean tick", xticks=pct, xlabel="Future split probability (%)",
          ylabel="Distance / starting distance", ylim=(.93, 1.46))
    a.legend(frameon=False, loc="upper left")
    b.axhline(1, color="#777", ls=":", lw=1)
    x = np.linspace(0, 2, 100)
    b.plot(x, np.exp(h[:, 0, None]*x).mean(axis=0), color=ink, ls="--", lw=1.7,
           label="From initial links")
    mean, se = moments(y[:, 0, :])
    b.errorbar([0, .25, 1, 2], mean, 3*se, color=orange, marker="o", lw=1.9, capsize=4,
               label="Measured")
    b.set(title="Switching from 95% to 80%", xticks=[0,.25,1,2], xlabel="Mean contact ticks",
          ylabel="Distance / starting distance", ylim=(.915, 1.026))
    b.legend(frameon=False, loc="lower left")
    for ax in (a,b):
        ax.spines[["top","right"]].set_visible(False)
        ax.set_axisbelow(True)
        ax.grid(axis="y", alpha=.18)
    fig.savefig(output, dpi=145)


if __name__ == "__main__":
    plot(Path(sys.argv[1]),sys.argv[2])
