"""One valid two-step slide with the charge transfer computed from adjacency."""
import sys

import matplotlib.pyplot as plt

from reachability import slide, verify

INK, DIM, GREEN, ORANGE = "#122f44", "#466275", "#007765", "#b44220"


def plot(filename):
    # Vertices are v, y, x, z. Site w is temporary.
    path = [(4, {(0, 1), (0, 2), (0, 3)})]
    slide(path, 2, 0, 1)
    verify(path)
    names = ["v", "y", "x", "z", "w"]
    xy = [(-.85, .36), (.32, -.73), (1.46, .5), (-1.48, -.79), (.38, .44)]
    fig, ax = plt.subplots(figsize=(11.5, 4.5))
    ax.set(xlim=(-2.4, 12.5), ylim=(-2.52, 3.2), aspect="equal")
    ax.axis("off")
    ax.text(-2.32, 2.73, "A split and a different inverse move one link", color=INK,
            fontsize=18, weight="bold")
    ax.text(-2.32, 2.23, "The total signed count stays at 10. Each number is 4 minus the site's degree.",
            color=DIM, fontsize=11)
    titles = ["Start with a star", "Split at v", "Merge w into y"]
    notes = ["x is linked to v", "y gives one unit to w", "w gives one unit to v"]
    for j, (n, links) in enumerate(path):
        cx = 5*j
        ax.text(cx, 1.45, titles[j], color=INK, weight="bold", ha="center", fontsize=13)
        coords = [(x+cx, y) for x, y in xy[:n]]
        moved = [(0, 2), (2, 4), (1, 2)][j]
        for a, b in sorted(links):
            highlighted = (a, b) == moved
            ax.plot(*zip(coords[a], coords[b]), c=ORANGE if highlighted else "#7f96a5",
                    lw=3.5 if highlighted else 2.6, zorder=1)
        q = [4-sum(i in e for e in links) for i in range(n)]
        assert sum(q) == 10
        for i, (x, y) in enumerate(coords):
            ax.scatter(x, y, s=830, c=GREEN if i in (0, 1, 4) else INK,
                       edgecolor="white", linewidth=1.5, zorder=2)
            ax.text(x, y, f"{names[i]} {q[i]}", color="white", weight="bold",
                    ha="center", va="center", fontsize=10)
        if j < 2:
            ax.annotate("", xy=(cx+2.96, -.08), xytext=(cx+2.05, -.08),
                        arrowprops=dict(arrowstyle="-|>", mutation_scale=18, color=INK, lw=1.8))
        ax.text(cx, -1.51, notes[j], ha="center", fontsize=11, color=ORANGE if not j else GREEN)
    ax.axhline(-1.83, color="#cedce3", lw=1)
    ax.text(-2.32, -2.32, "The orange link ends at y instead of v. The star becomes a path, with no change in the site count.",
            color=INK, fontsize=10.5)
    fig.savefig(filename, bbox_inches="tight", pad_inches=.12, dpi=155, facecolor="white")


if __name__ == "__main__":
    plot(sys.argv[1])
