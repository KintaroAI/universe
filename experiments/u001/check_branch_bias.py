"""Check U-001g.10 by listing every complete action, including reverse searches."""
from collections import Counter
from fractions import Fraction
from itertools import combinations

from check_inverse import recoveries
from check_inverse_drift import adjacency, edge, graphs, splits


def check(n, links):
    adj = adjacency(n, links)
    b = c = 0
    for w, row in enumerate(adj):
        k = len(row)
        births = sum(1 for _ in splits(links, w, n))
        deaths = sum(recoveries(links, v, w) for v in row)
        assert births == k*max(1, k-1)
        if k == 3:
            triangles = sum(x in adj[y] for x, y in combinations(row, 2))
            assert deaths == 2*(triangles in (1, 2))
        elif k == 2:
            assert deaths == sum(len(adj[v]) == 1 for v in row)
        else:
            assert deaths == 0
        assert births + 56 >= 10*deaths + 14*k
        b += births
        c += deaths
    assert b + 28*(2*n-len(links)) >= 10*c
    if len(links) >= 2*n:
        assert Fraction(b, b+c) >= Fraction(10, 11)
    return b, c


def main():
    counts = Counter()
    for n in range(3, 7):
        for links in graphs(n):
            b, c = check(n, links)
            counts.update(graphs=1, splits=b, merges=c, dense=int(len(links) >= 2*n))
    print(counts)
    core = set(combinations(range(5), 2))
    for i in range(5):
        triangle = list(range(5+3*i, 8+3*i))
        core.update(combinations(triangle, 2))
        core.update(((i+j) % 5, v) for j, v in enumerate(triangle))
    ring = {edge(i, (i+j) % 20) for i in range(20) for j in (1, 2)}
    for links, answer in [(core, (300, 30)), (ring, (240, 0))]:
        assert len(links) == 40 and check(20, links) == answer
        print("n m B C p", 20, len(links), *answer, Fraction(answer[0], sum(answer)))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    main()
