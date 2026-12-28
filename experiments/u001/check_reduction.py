"""Find terminal sizes with no memory of the split that created a site."""
from functools import lru_cache
from itertools import combinations

from check_inverse import distances, eligible, merge, recoveries


def contractions(n, links):
    adj = [set() for _ in range(n)]
    for a, b in links:
        adj[a].add(b)
        adj[b].add(a)
    for a, b in links:
        for v, w in [(a, b), (b, a)]:
            if eligible(adj, v, w):
                # Compact labels in ascending order after deleting w.
                reduced = merge(links, v, w)
                child = tuple(sorted((i-(i > w), j-(j > w)) for i, j in reduced))
                yield v, w, child


@lru_cache(None)
def sizes(n, links):
    possible = set()
    for v, w, child in contractions(n, links):
        possible.update(sizes(n-1, child))
    return frozenset(possible or {n})


def witness(n, links, terminal):
    print("to", terminal)
    while n > terminal:
        for v, w, child in contractions(n, links):
            if terminal in sizes(n-1, child):
                assert recoveries(set(links), v, w) == 1
                print(n, links, "keep", v, "remove", w)
                n, links = n-1, child
                break
        else:
            raise AssertionError("no path")
    for a, b in links:
        for v, w in [(a, b), (b, a)]:
            assert recoveries(set(links), v, w) == 0
    print(n, links, "terminal")


if __name__ == "__main__":
    first = None
    print("n connected reachable mixed")
    for n in range(1, 7):
        choices = list(combinations(range(n), 2))
        total = reachable = mixed = 0
        for m in range(n-1, len(choices)+1):
            for links in combinations(choices, m):
                if distances(range(n), links) is None:
                    continue
                total += 1
                ends = sizes(n, links)
                if 1 in ends:
                    reachable += 1
                    if len(ends) > 1:
                        mixed += 1
                        if first is None:
                            first = n, links, min(ends-{1})
        print(n, total, reachable, mixed)
    if first:
        n, links, other = first
        witness(n, links, 1)
        witness(n, links, other)
