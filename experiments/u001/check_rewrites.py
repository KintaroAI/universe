"""Exhaustively check U-001b on connected labeled graphs with 2–5 vertices."""

from collections import deque
from itertools import combinations, product


def distances(nodes, edges):
    """Breadth-first distances in an unweighted graph, or None if disconnected."""
    neighbors = {u: [] for u in nodes}
    for u, v in edges:
        neighbors[u].append(v)
        neighbors[v].append(u)

    result = {}
    for start in nodes:
        row = {start: 0}
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for v in neighbors[u]:
                if v not in row:
                    row[v] = row[u] + 1
                    queue.append(v)
        if len(row) != len(nodes):
            return None
        result[start] = row
    return result


def edge(u, v):
    return (min(u, v), max(u, v))


def split(edges, parent, child, assignments):
    updated = edges | {edge(parent, child)}
    for v, action in assignments.items():
        if action == "transfer":
            updated.remove(edge(parent, v))
        if action != "keep":
            updated.add(edge(child, v))
    return updated


def merge(edges, survivor, removed):
    def image(v):
        return survivor if v == removed else v

    return {
        edge(image(u), image(v))
        for u, v in edges
        if image(u) != image(v)
    }


def check_graph(nodes, edges, before):
    child = len(nodes)
    pairs = list(combinations(nodes, 2))
    splits = 0
    for parent in nodes:
        neighbors = [v for v in nodes if edge(parent, v) in edges]
        for actions in product(("keep", "share", "transfer"), repeat=len(neighbors)):
            assignment = dict(zip(neighbors, actions))
            updated = split(edges, parent, child, assignment)
            after = distances(range(child + 1), updated)
            case = (nodes, edges, parent, assignment)
            assert after is not None, case
            assert merge(updated, parent, child) == edges, case
            # Cycle rank is m - N + 1. A split adds one vertex.
            assert len(updated) - len(edges) - 1 == actions.count("share"), case
            grew = False
            for u, v in pairs:
                delta = after[u][v] - before[u][v]
                assert delta in (0, 1), (case, u, v, delta)
                grew |= delta == 1
            assert grew == ("transfer" in actions), case
            splits += 1

    for a, b in sorted(edges):
        updated = merge(edges, a, b)
        after = distances([v for v in nodes if v != b], updated)
        case = (nodes, edges, a, b)
        assert after is not None, case
        shared = sum(edge(a, v) in edges and edge(b, v) in edges for v in nodes)
        assert len(updated) - len(edges) + 1 == -shared, case
        for u, v in pairs:
            delta = after[a if u == b else u][a if v == b else v] - before[u][v]
            assert delta in (-1, 0), (case, u, v, delta)
    return splits


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the checks are enabled.")
    print("vertices  graphs   splits  merges")
    for n in range(2, 6):
        nodes = range(n)
        possible = list(combinations(nodes, 2))
        graphs = splits = merges = 0
        for size in range(n - 1, len(possible) + 1):
            for selected in combinations(possible, size):
                edges = set(selected)
                before = distances(nodes, edges)
                if before is None:
                    continue
                graphs += 1
                splits += check_graph(nodes, edges, before)
                merges += size
        print(f"{n:8}  {graphs:6}  {splits:7}  {merges:6}")


if __name__ == "__main__":
    main()
