"""Local observer with three neighbors, reading full graph outputs independently."""
from collections import Counter
from check_distinct_contact import adjacency, edge, graphs, outcomes


def eligible(adj, v):
    if len(adj[v]) != 3:
        return
    links = [(a, b) for a in adj[v] for b in adj[a] & adj[v] if a < b]
    if len(links) == 1:
        (x, y), = links
        z, = adj[v] - {x, y}
        return x, y, z


def changed(adj, after, v, x, y, z):
    if adj[v] - after[v] != {x} or len(after[v]) != 3:
        return
    w, = after[v] - adj[v]
    if (w in after[y]) != (w in after[z]):
        return int(w in after[y])


def inspect(n, links, counters):
    adj = adjacency(n, links)
    results = [(n in live, adjacency(n+1, output), len(parents))
               for (live, output), parents in outcomes(n, links, adj).items()]
    for v in range(n):
        case = eligible(adj, v)
        if not case:
            continue
        a, b, z = case
        for x, y in [(a, b), (b, a)]:
            bins = Counter()
            for birth, after, amount in results:
                bit = changed(adj, after, v, x, y, z)
                if bit is None:
                    continue
                if not birth:
                    assert len(adj[x]) == 3
                    counters["imitations", bit] += 1
                bins[birth, bit, amount] += 1
            assert bins[True, 1, 2] == bins[True, 0, 1] == 1
            assert sum(count for key, count in bins.items() if key[0]) == 2
            counters["roles"] += 1
            counters["eligible"] += len(adj[x]) >= 4
            if v == 0 and x == 1:
                yield bins


def main():
    total = Counter()
    for n in range(1, 6):
        for graph in graphs(n):
            list(inspect(n, set(graph), total))
            total["graphs"] += 1
    assert not total["eligible"] and total["graphs"] == 772
    print("through five sites", total["graphs"], total["roles"], total["eligible"])
    for graph in graphs(6):
        list(inspect(6, set(graph), total))
        total["graphs"] += 1
    assert total["eligible"] and total["graphs"] == 27476
    print("labeled graphs, roles, degree-filtered roles", total["graphs"], total["roles"],
          total["eligible"])
    print("imitations of private and common", *(total["imitations", i] for i in range(2)))
    base = {(0, 1), (0, 2), (0, 3), (1, 2), (1, 4)}
    for j, bit in [(2, 1), (3, 0)]:
        links = base | {edge(j, 4)}
        bins, = inspect(5, links, Counter())
        assert sum(count for (birth, y, _), count in bins.items() if not birth and y == bit)
        adj = adjacency(5, links)
        merged = {(0, 2), (0, 3), (0, 4), (j, 4)}
        split = (links - {(0, 1)}) | {(0, 5), (1, 5), (j, 5)}
        result = outcomes(5, links, adj)
        assert 0 in result[frozenset({0, 2, 3, 4}), frozenset(merged)]
        assert 0 in result[frozenset(range(6)), frozenset(split)]
        for output in [merged, split]:
            assert changed(adj, adjacency(6, output), 0, 1, 2, 3) == bit
        print("matched visible bit", bit)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    main()
