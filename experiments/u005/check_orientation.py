"""Test local arrow extension and inversion from a regular seed."""
from collections import Counter
from itertools import permutations, product


def shape(g):
    return frozenset((min(a, b), max(a, b)) for a, b in g)


def valid(arrows, n):
    return len(arrows) == len(shape(arrows)) == 2*n and Counter(
        u for u, v in arrows) == Counter({i: 2 for i in range(n)})


def split(g, w, v, x, y):
    a, b = (v, x) if (v, x) in g else (x, v)
    return (g-{(a, b)}) | {(a, w), (w, b), (w, y)}


def children(g, n):
    for v in range(n):
        row = {a if b == v else b for a, b in g if v in (a, b)}
        for x, y in permutations(sorted(row), 2):
            base = g-{(x, v), (v, x)}
            matches = []
            for bits in product((0, 1), repeat=3):
                candidate = base | {(u, n) if b else (n, u)
                                    for u, b in zip((x, v, y), bits)}
                if valid(candidate, n+1):
                    matches.append(candidate)
            actual = split(g, n, v, x, y)
            assert matches == [actual]
            yield actual


def count(g, n):
    adj = [set() for _ in range(n)]
    for i, j in g:
        adj[i].add(j)
        adj[j].add(i)
    simple = directed = 0
    for w, row in enumerate(adj):
        if len(row) != 3:
            continue
        for v in row:
            shared = row & adj[v]
            if len(shared) != 1:
                continue
            y, = shared
            x, = row-{v, y}
            small = frozenset(a for a in g if w not in a)
            matches = 0
            for link in ((v, x), (x, v)):
                before = small | {link}
                if split(before, w, v, x, y) == g:
                    assert Counter(u for u, z in before) == Counter(
                        {i: 2 for i in range(n) if i != w})
                    matches += 1
            assert matches == int((w, y) in g)
            simple += 1
            directed += matches
    return simple, directed


def main():
    layer = {frozenset((p[i], p[(i+j) % 5]) for i in range(5) for j in (1, 2))
             for p in permutations(range(5))}
    found = False
    for n in range(5, 8):
        groups, new = {}, set()
        proposals = legal = births = 0
        for g in sorted(layer, key=lambda a: sorted(a)):
            assert valid(g, n)
            simple, directed = count(g, n)
            proposals += simple
            legal += directed
            graph = shape(g)
            other, previous = groups.setdefault(graph, (g, directed))
            if previous != directed and not found:
                print("first witness n", n, "plain", simple, "arrows", previous, directed)
                print(sorted(other))
                print(sorted(g))
                found = True
            if n < 7:
                for result in children(g, n):
                    new.add(result)
                    births += 1
        print("n, oriented, plain, split tests, simple inverses, directed",
              n, len(layer), len(groups), births, proposals, legal, flush=True)
        layer = new
    assert found


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    main()
