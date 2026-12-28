"""Enumerate all reverse choices explicitly, independently of the local criterion."""
from itertools import combinations

from check_rewrites import distances, edge, merge, split


def recoveries(edges, v, w):
    reduced = merge(edges, v, w)
    neighbors = [b if a == v else a for a, b in reduced if v in (a, b)]
    if not neighbors:
        return int(reduced | {edge(v, w)} == edges)
    matches = 0
    for x in neighbors:
        others = [y for y in neighbors if y != x]
        for y in others or [None]:
            case = {x: "transfer"}
            if y is not None:
                case[y] = "share"
            matches += split(reduced, v, w, case) == edges
    return matches


def eligible(adj, v, w):
    common = len(adj[v] & adj[w])
    exclusive = len(adj[w]-{v}-adj[v])
    return (len(adj) == 2 or
            (exclusive == 1 and (common == 1 or (common == 0 and len(adj[v]) == 1))))


def check(n):
    links = list(combinations(range(n), 2))
    graphs = proposals = valid = reversible = blocked = 0
    for m in range(n-1, len(links)+1):
        for chosen in combinations(links, m):
            edges = set(chosen)
            if distances(range(n), edges) is None:
                continue
            graphs += 1
            adj = [set() for _ in range(n)]
            for a, b in edges:
                adj[a].add(b)
                adj[b].add(a)
            count = 0
            for a, b in chosen:
                hits = 0
                for v, w in [(a, b), (b, a)]:
                    matches = recoveries(edges, v, w)
                    if matches != int(eligible(adj, v, w)):
                        raise AssertionError((edges, v, w, matches))
                    hits += matches
                proposals += 2
                valid += hits
                count += hits > 0
            reversible += count
            blocked += not count
    return graphs, proposals, valid, reversible, blocked


if __name__ == "__main__":
    print("n graphs orientations recoveries reversible_edges blocked_graphs")
    rows = []
    for size in range(2, 7):
        rows.append(check(size))
        print(size, *rows[-1])
    print("total", *map(sum, zip(*rows)))
