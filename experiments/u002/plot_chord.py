"""Show an induced circuit losing its shape. Uses matplotlib and no cohort files."""
import sys
import matplotlib.pyplot as plt
from matplotlib.patches import Circle


def panel(ax, i, title, rim, extra, note):
    ax.set_xlim(-1.27, 1.27)
    ax.set_ylim(-1.33, 1.62)
    ax.set_aspect("equal")
    ax.set_axis_off()
    pos = {"a": (-1, .03), "p": (.06, 1.13), "x": (1, .03),
           "w": (-.24, .165), "b": (.42, .4), "u": (.67, -.79), "v": (-.67, -.79)}
    if i == 1:
        pos["p"] = (0, .9)
    ax.text(-1.19, 1.59, str(i), color=red if i == 4 else green, fontsize=13,
            weight="bold", va="center")
    ax.text(-.94, 1.59, title, color=ink, fontsize=12, weight="bold", va="center")
    for e in [rim[j-1]+v for j, v in enumerate(rim)]+extra:
        a, b = e
        style = {"color": green, "lw": 3.4}
        if e in extra:
            style = ({"color": red, "lw": 3, "ls": "--"} if i == 4 else
                     {"color": "#93a1ad", "lw": 2})
        ax.plot(*zip(pos[a], pos[b]), solid_capstyle="round", zorder=1, **style)
    for v in set(rim+"p"):
        color = "#637686" if v not in rim else ink
        if v in "uv":
            ax.add_patch(Circle(pos[v], .058, facecolor=ink, zorder=2))
        else:
            ax.add_patch(Circle(pos[v], .154, facecolor="white", ec=color, lw=1.65, zorder=2))
            ax.text(*pos[v], v, va="center", ha="center", color=color, size=12,
                    weight="bold", zorder=3)
    ax.text(0, -1.19, note, ha="center", va="top", size=9.4, color=ink)


ink, green, red = "#182d44", "#007769", "#c1391b"
fig, axes = plt.subplots(1, 4, figsize=(10.5, 4.1))
fig.subplots_adjust(left=.025, right=.975, wspace=.055, bottom=.10, top=.805)
fig.text(.04, .90, "Three changes can force a chord", size=16, color=ink, weight="bold")
fig.text(.04, .815, "Green links follow the moving circuit. Gray links are outside it.",
         color=ink, size=10.5)
panel(axes[0], 1, "Start", "apxuv", [], "Pick three neighbors in a row.")
panel(axes[1], 2, "Slide", "awxuv", ["ap", "pw"], "w takes the place of p.")
panel(axes[2], 3, "Insert", "awbxuv", ["ap", "pw", "pb"], "b joins the circuit.")
panel(axes[3], 4, "Contract", "awpxuv", ["ap"], "The link a–p bypasses w.")
fig.text(.04, .018, "The tracked circuit ends here. The graph can still contain other circuits.",
         color=ink, size=10)
fig.savefig(sys.argv[1], facecolor="white", dpi=155)
