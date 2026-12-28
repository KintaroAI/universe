"""Check reserved histories using the independent rewrite implementation."""
from itertools import combinations, permutations

from check_rewrites import edge, split
from reachability import construct


def forward(a, b):
    (n, g), (k, h) = sorted((a, b), key=lambda x: x[0])
    assert k == n+1
    row = [i for i in range(n) if (i, n) in h]
    if n == 1:
        return h == {(0, 1)}
    if len(row) not in (2, 3):
        return False
    for v, x, *others in permutations(row):
        if edge(v, x) not in g:
            continue
        assignment = {x: "transfer"}
        if others:
            y, = others
            if edge(v, y) not in g:
                continue
            assignment[y] = "share"
        elif sum(v in e for e in g) != 1:
            continue
        if split(g, v, n, assignment) == h:
            return True
    return False


def target(label, n, g):
    path = construct(n, g)
    assert path[0] == (1, set()) and path[-1] == (n, g)
    assert all(forward(a, b) for a, b in zip(path, path[1:]))
    peak = max(s for s, links in path)
    assert peak <= n+4
    print(label, n, len(g), peak, len(path)-1)


def ring(n, r):
    return {edge(i, (i+j) % n) for i in range(n) for j in range(1, r+1)}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    hubs = set(combinations(range(5), 2))
    for i in range(5):
        tri = range(5+3*i, 8+3*i)
        hubs.update(combinations(tri, 2))
        hubs.update(((i+j) % 5, v) for j, v in enumerate(tri))
    target("hubs", 20, hubs)
    target("four-regular", 20, ring(20, 2))
    target("path", 127, {(i-1, i) for i in range(1, 127)})
    target("tree", 127, {((i-1)//2, i) for i in range(1, 127)})
    target("cycle", 127, ring(127, 1))
    target("star", 127, {(0, i) for i in range(1, 127)})
    target("ring", 127, ring(127, 2))
