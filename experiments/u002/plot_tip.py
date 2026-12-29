"""Illustrate actual induced edges of a growing tip, using arbitrary drawing coordinates."""
from string import ascii_uppercase
from sys import argv

import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from check_tip import expected, actions
from check_circumference import adjacency, edge, rim

ink, green, rust, mist = "#182d44", "#00796e", "#bd4524", "#c0ccd6"
start = 11
fig, axes = plt.subplots(1, 3, figsize=(10, 4.15))
fig.subplots_adjust(left=.025, right=.975, bottom=.22, top=.772, wspace=.08)
fig.text(.04, .91, "One square can replace every corner in four changes", color=ink,
         size=15, weight="bold")
fig.text(.04, .835, "A prepared strip with one permitted move.  The bright outline follows the shortest reading.",
         size=10, color=ink)
for a, j, title, sub in zip(axes, (0, 1, 4), ("Start", "One change", "Four changes"),
                            ("A, B, C, D", "E replaces A", "E, F, G, H")):
    n = start+j
    edges = expected(n)
    u, v, t = actions(adjacency(n, edges))[0]
    assert u == n-4 and v == n-3 and t == n-1
    visible = list(range(start-4, n))
    active = rim(visible[-4:])
    assert active <= edges
    def pos(i):
        k = i-(start-4)
        x, y = ((-1, 1), (1, 1), (1, -1), (-1, -1))[k % 4]
        return (x, y) if k < 4 else (x*1.97, y*1.97)
    for x, y in sorted(edges):
        if x not in visible:
            continue
        live = edge(x, y) in active
        a.plot(*zip(pos(x), pos(y)), color=green if live else mist, lw=3 if live else 1.7,
               zorder=2 if live else 1)
    for k, site in enumerate(visible):
        active_site = site >= n-4
        shade = (ink if k < 4 else rust) if active_site else "#dce5ec"
        a.add_patch(Circle(pos(site), .32, color=shade, zorder=4))
        a.text(*pos(site), ascii_uppercase[k], color="white" if active_site else ink,
               size=10, weight="bold", va="center", ha="center", zorder=5)
    a.set(xlim=(-2.65, 2.65), ylim=(-2.55, 2.55), aspect="equal")
    a.axis("off")
    cx = a.get_position().x0+a.get_position().width/2
    fig.text(cx, .18, title, color=ink, ha="center", weight="bold", size=11)
    fig.text(cx, .12, sub, color=rust if j else ink, ha="center", size=10)
fig.text(.04, .03, "All links among the labeled sites are shown.  Earlier sites are omitted.  The rule uses only adjacency.",
         color=ink, size=9)
fig.savefig(argv[1], dpi=155, facecolor="white")
