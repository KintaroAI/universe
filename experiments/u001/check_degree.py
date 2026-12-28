"""Check the U-001e.04 local degree and cycle identities with rational weights."""
from fractions import Fraction
from itertools import combinations

from check_rewrites import distances, edge, merge, split


def adj(nodes, edges, v):
    return {x for x in nodes if edge(v, x) in edges}


def check(n, edges):
    nodes = range(n)
    m = len(edges)
    neighbors = [adj(nodes, edges, v) for v in nodes]
    degree = list(map(len, neighbors))
    tri = [sum(edge(x, y) in edges for x, y in combinations(row, 2)) for row in neighbors]

    # Conditional on merge. Multiply both sides by m before comparing.
    change, cycles = [0]*n, 0
    for x, y in edges:
        updated = merge(edges, x, y)
        cycles += len(updated) - m + 1
        for i in nodes:
            change[i] += len(adj(nodes, updated, x if i == y else i)) - degree[i]
    expected = [sum(degree[x]-2 for x in neighbors[i]) - 3*tri[i] for i in nodes]
    if change != expected or cycles != -sum(tri):
        raise AssertionError(("merge", edges, change, expected, cycles, tri))

    for weights in ([Fraction(1, n)]*n, [Fraction(k, 2*m) for k in degree]):
        change, cycles = [0]*n, 0
        for v in nodes:
            for x in neighbors[v]:
                choices = neighbors[v] - {x} or {None}
                prob = weights[v] / (degree[v] * len(choices))
                for y in choices:
                    actions = {x: "transfer"}
                    if y is not None:
                        actions[y] = "share"
                    updated = split(edges, v, n, actions)
                    cycles += prob * (len(updated)-m-1)
                    for i in nodes:
                        gain = len(adj(range(n+1), updated, i)) - degree[i]
                        if gain:
                            change[i] += prob * gain
        expected = [sum(weights[v]/degree[v] for v in ns if degree[v] > 1)
                    for ns in neighbors]
        if change != expected or cycles != sum(weights[v] for v in nodes if degree[v] > 1):
            raise AssertionError(("split", edges, weights, change, expected, cycles))


def main():
    count = marked = 0
    for n in range(2, 6):
        possible = list(combinations(range(n), 2))
        for m in range(n-1, len(possible)+1):
            for subset in combinations(possible, m):
                edges = set(subset)
                if distances(range(n), edges):
                    check(n, edges)
                    count += 1
                    marked += n
    print(count, "graphs,", marked, "marked sites, 2 split samplers and uniform contraction")


if __name__ == "__main__":
    main()
