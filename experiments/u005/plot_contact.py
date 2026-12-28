"""Rebuild the late growth and clock dispersion figure."""
import csv
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np

from analyze_contact import KAPPA


def plot(folder, output):
    with (folder/"metrics.csv").open() as src:
        metrics = list(csv.DictReader(src))

    def series(p, metric, field="mean"):
        return [float(r[field]) for r in metrics if r["p"] == str(p) and r["metric"] == metric]

    fig, (a,b) = plt.subplots(1,2,figsize=(10,3.85), layout="constrained")
    fig.suptitle("Mean expansion and individual contact clocks", weight="bold", fontsize=15)
    x = np.linspace(0,2,101)
    for p,color in [(95,"#1a6985"),(80,"#ad4312")]:
        a.errorbar(series(p,"C"), series(p,"R0"), 3*np.array(series(p,"R0","se")),
                   color=color, marker="o", capsize=3, lw=2, label=f"{p}% splitting")
    a.plot(x,np.exp(KAPPA*x),color="#182a33",ls="--",lw=1.6,label="95% forecast")
    a.axhline(1,color="#666",lw=1,ls=":")
    a.set(xlabel="Mean ticks of 256 timekeepers",ylabel="Distance / starting distance",
          xticks=[0,.5,1,1.5,2],ylim=(.7,2.12))
    a.legend(frameon=False, loc="upper left")
    hist=np.zeros(9)
    for i in range(128,256):
        data=np.loadtxt(folder/f"95-{i}"/"clock.csv",delimiter=",", skiprows=1)
        hist+=np.bincount(np.minimum(8,data[-256:,4].astype(int)),minlength=9)
    perc=100*hist/hist.sum()
    b.bar(np.arange(9),perc,color=["#ad4312"]+["#1a6985"]*8,width=.76)
    b.set_xticks(np.arange(9),[*map(str,range(8)),"8+"])
    b.set(xlabel="Ticks on a comparison clock at 95% splitting",ylabel="Observers (%)",ylim=(0,36))
    b.text(0,perc[0]+1.2,f"{perc[0]:.1f}%",ha="center",color="#953d10",weight="bold")
    b.text(8.3,33,"When timekeepers average two ticks",ha="right",fontsize=10)
    for ax in (a,b):
        ax.spines[["top","right"]].set_visible(False)
        ax.set_axisbelow(True)
        ax.grid(axis="y",alpha=.2)
    fig.savefig(output,dpi=150)


if __name__ == "__main__":
    plot(Path(sys.argv[1]),sys.argv[2])
