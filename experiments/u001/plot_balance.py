"""Draw the independently enumerated probability cycle and its controls."""
from math import prod
import sys
import matplotlib.pyplot as plt
from check_cycle import graphs, probability

NAVY, TEAL, RED = "#142e42", "#007969", "#ab4426"
POSITIONS = [
    [(-.29, 0), (.57, .61), (.57, -.61), (-.96, 0)],
    [(-.31, 0), (.17, .72), (.17, -.72), (.9, 0), (-1.02, 0)],
    [(-.6, .44), (.13, .65), (.53, -.4), (-.29, -.4), (1., .36), (-1., -.38)],
    [(-.24, 0), (.7, 0), (.22, .72), (.22, -.72), (-1., 0)],
]


def plot(filename):
    fig, ax = plt.subplots(figsize=(12, 4.15), layout="constrained")
    ax.set(xlim=(-1.55, 17.55), ylim=(-2.9, 3.15), aspect="equal")
    ax.axis("off")
    ax.text(-1.32, 2.5, "Four moves return to the same graph", color=NAVY,
            fontsize=19, weight="bold", va="center")
    ax.text(-1.32, 1.9, "Arrows give the total probability of each transition under the fair inverse rule.",
            fontsize=11, color=NAVY)
    forward, backward = [], []
    for i, key in enumerate("ABCDA"):
        j = i % 4
        center = i*4
        xy = [(center+x, y) for x, y in POSITIONS[j]]
        for a, b in sorted(graphs[j]):
            ax.plot(*zip(xy[a], xy[b]), lw=2.1, color=NAVY, zorder=1)
        ax.scatter(*zip(*xy), s=140, color=NAVY, edgecolor="white", lw=1.1, zorder=2)
        ax.text(center, 1.09, f"{key}   ·   {len(xy)} sites", fontsize=10.5,
                color=NAVY, ha="center", weight="bold")
        if i == 4:
            break
        a, b = graphs[j], graphs[(j+1) % 4]
        forward.append(probability(a,b))
        backward.append(probability(b,a))
        for sign, color, p in [(1, TEAL, forward[-1]), (-1, RED, backward[-1])]:
            mid, y = center+2, sign*.16
            ax.annotate("", (mid+.72*sign,y), (mid-.72*sign,y),
                        arrowprops=dict(arrowstyle="-|>", lw=1.8, color=color))
            ax.text(mid, sign*.53, str(p), ha="center", va="center", color=color,
                    fontsize=11, weight="bold")
    ax.plot([-1.32,17.32], [-1.08]*2, color="#becdd6", lw=1)
    for x, name, color, number in [(-1.32, "Forward", TEAL, prod(forward)),
                                   (4.8, "Reverse", RED, prod(backward)),
                                   (11., "Probability ratio", NAVY, prod(forward)/prod(backward))]:
        ax.text(x,-1.76, f"{name}    {number}", color=color, fontsize=14, weight="bold")
    ax.text(-1.32,-2.5, "Matching the shared neighbor on reverse moves restores a ratio of 1.",
            color=NAVY, fontsize=11)
    fig.savefig(filename, dpi=130, bbox_inches="tight", facecolor="white")


if __name__ == "__main__":
    plot(sys.argv[1])
