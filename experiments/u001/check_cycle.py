"""Cross-check the four original transition probabilities without a class cache."""
from fractions import Fraction as F
from itertools import permutations
from math import prod
from check_inverse import eligible
from check_rewrites import edge, merge, split

# Node labels here are local to the four drawings.
graphs = [
    {(0, 1), (0, 2), (0, 3), (1, 2)},
    {(0, 1), (0, 2), (0, 4), (1, 2), (1, 3), (2, 3)},
    {(0, 1), (0, 3), (0, 5), (1, 2), (1, 3), (1, 4), (2, 3), (2, 4)},
    {(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3)},
]


def same(edges, target):
    ids = sorted({i for e in edges for i in e})
    for perm in permutations(range(len(ids))):
        p = dict(zip(ids, perm))
        if {edge(p[a], p[b]) for a, b in edges} == target:
            return True
    return False


def probability(edges, target):
    n = 1+max(max(e) for e in edges)
    adj = [{u for u in range(n) if edge(u, v) in edges} for v in range(n)]
    chance = F(1, 4*len(edges))
    result = F(0)
    for v in range(n):
        for x in adj[v]:
            if len(edges) > len(target):
                if eligible(adj, v, x) and same(merge(edges, v, x), target):
                    result += chance
            else:
                choices = list(adj[v]-{x}) or [None]
                for y in choices:
                    spec = {x: "transfer"}
                    if y is not None:
                        spec[y] = "share"
                    if same(split(edges, v, n, spec), target):
                        result += chance/len(choices)
    return result


if __name__ == "__main__":
    pairs = list(zip(graphs, graphs[1:]+graphs[:1]))
    forward = [probability(x, y) for x, y in pairs]
    reverse = [probability(y, x) for x, y in pairs]
    assert forward == [F(1, 4), F(1, 4), F(1, 32), F(1, 12)]
    assert reverse == [F(1, 4), F(5, 32), F(1, 36), F(1, 8)]
    print("forward", *forward, "reverse", *reverse, "ratio", prod(forward)/prod(reverse))
