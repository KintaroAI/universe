"""Construct U-001g.12 paths. Reuse compact labels after each inverse.
A state is a pair (number of sites, set of undirected links). The most
recent temporary site always has the highest index, regardless of ancestry.
"""
from itertools import combinations
from math import comb

from check_inverse_drift import adjacency, edge, splits


def slide(path, x, v, y):
    """Move the x end's neighbor from v to y, keeping v adjacent to y."""
    n, g = path[-1]
    vx, vy, yx = edge(v, x), edge(v, y), edge(y, x)
    assert vx in g and vy in g and yx not in g and x != y
    base = g - {vx}
    path.append((n+1, base | {(v, n), (y, n), (x, n)}))
    path.append((n, base | {yx}))


def fan(state):
    """Make site zero adjacent to every other site."""
    path = [state]
    while True:
        n, g = path[-1]
        adj = adjacency(n, g)
        if len(adj[0]) == n-1:
            return path
        v, x = min((v, x) for v in adj[0] for x in adj[v] if x and x not in adj[0])
        slide(path, x, v, 0)


def replace_end(path, x, v, y):
    """Replace one noncentral link while restoring the central star."""
    temporary = edge(v, y) not in path[-1][1]
    if temporary:
        slide(path, v, 0, y)
    slide(path, x, v, y)
    if temporary:
        slide(path, v, y, 0)


def connect(path, target):
    """Reach the same-size, same-link-count target via two stars."""
    a, b = fan(path[-1]), fan(target)
    path.extend(a[1:])
    n, goal = b[-1]
    assert path[-1][0] == n and len(path[-1][1]) == len(goal)
    while path[-1][1] != goal:
        g = path[-1][1]
        x, v = min(g-goal)
        u, y = min(goal-g)
        both = {x, v} & {u, y}
        if both:
            shared, = both
            replace_end(path, shared, v if x == shared else x, u if y == shared else y)
        elif edge(x, u) in g:
            replace_end(path, u, x, y)
            replace_end(path, x, v, u)
        else:
            replace_end(path, x, v, u)
            replace_end(path, u, x, y)
        assert len(goal-path[-1][1]) == len(goal-g)-1
    path.extend(reversed(b[:-1]))


def grow(path, size):
    """Use ordinary splits with a shared neighbor at any degree >= 2."""
    while path[-1][0] < size:
        n, g = path[-1]
        v, row = next((v, r) for v, r in enumerate(adjacency(n, g)) if len(r) >= 2)
        x, y = sorted(row)[:2]
        path.append((n+1, (g-{edge(v, x)}) | {(v, n), (x, n), (y, n)}))


def add_link(path):
    n, g = path[-1]
    m = len(g)
    assert n-1 <= m <= comb(n-1, 2)
    # A connected core on n-1 sites with m links. Start with a star.
    core = {(0, i) for i in range(1, n-1)}
    core.update(list(combinations(range(1, n-1), 2))[:m-len(core)])
    assert len(core) == m
    grow(path, n+1)
    connect(path, (n+1, core | {(0, n), (n-1, n)}))
    path.append((n, core | {(0, n-1)}))


def construct(n, target):
    """Return all graph states including both endpoints."""
    assert n >= 1
    path = [(1, set()), (2, {(0, 1)}), (3, {(0, 2), (1, 2)})]
    if n < 3:
        assert target == path[n-1][1]
        return path[:n]
    other = [(n, set(target))]
    grow(path, n+2)
    grow(other, n+2)
    low, high = sorted((path, other), key=lambda p: len(p[-1][1]))
    while len(low[-1][1]) < len(high[-1][1]):
        add_link(low)
    connect(path, other[-1])
    path.extend(reversed(other[:-1]))
    return path


def verify(path):
    """Check each direction by generating the larger graph from scratch."""
    for a, b in zip(path, path[1:]):
        (n, g), (k, h) = sorted((a, b), key=lambda item: item[0])
        assert k == n+1
        parents = [u for u in range(n) if (u, n) in h]
        assert any(after == h for v in parents for _, _, after in splits(g, v, n)), (a, b)
