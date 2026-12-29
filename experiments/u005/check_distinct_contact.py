"""U-005a.17. Exact tests of watches and record transport on labeled changes."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_inverse import recoveries
from check_inverse_drift import adjacency, graphs, splits
from check_rewrites import distances, edge, merge


def outcomes(n, links, adj):
    """Group by what changed. Keep the possible parents only for controls."""
    events = defaultdict(list)
    old = frozenset(range(n))
    for u in old:
        for _, _, after in splits(links, u, n):
            events[old | {n}, frozenset(after)].append(u)
        for v in adj[u]:
            if recoveries(links, u, v):
                events[old - {v}, frozenset(merge(links, u, v))].append(u)
    return events


def loss_count(u, adj, triangles):
    if len(adj) == 2:
        return 1
    if len(adj[u]) == 2:
        return int(any(len(adj[v]) == 1 for v in adj[u]))
    if len(adj[u]) == 3:
        return (0, 2, 1, 0)[triangles]
    return 0


def check_transport(w, adj, links, result, parents, before, after, counts):
    """Recover candidates from the visible edit, then try each advance list."""
    if len(adj) == 2:
        eligible = adj[w]
    else:
        restored, = result - links
        if len(adj[w]) == 2:
            eligible = {v for v in restored if len(adj[v]) == 1}
        else:
            third, = adj[w] - set(restored)
            eligible = set(restored) & adj[third]
    assert eligible == set(parents)
    for v in adj[w]:
        for y in (adj[w] - {v}) or {None}:
            if len(eligible) == 1:
                chosen, = eligible
            else:
                chosen = v if v in eligible else y
            assert chosen in eligible
            assert all(before[w][x] - after[chosen][x] in (0, 1) for x in after)
            counts["lists"] += 1


def check_graph(n, links, potential):
    old = set(range(n))
    adj = adjacency(n, links)
    before = distances(old, links)
    choices = [max(1, len(row) - 1) for row in adj]
    events = outcomes(n, links, adj)
    counts = Counter(graphs=1)
    births, forced, deaths = Counter(), Counter(), Counter()
    complete = Counter()
    observed, instructions = defaultdict(Counter), Counter()
    for (live, result), parents in events.items():
        assert 1 <= len(parents) == len(set(parents)) <= 2
        if n in live:
            counts["births"] += 1
            for p in parents:
                births[p] += F(1, len(parents))
            if len(parents) == 1:
                forced[parents[0]] += 1
            if n == 1:
                continue
            # The old parent-based fractional reading on complete choices.
            lost, = links - result
            instructions[lost] += len(parents)
            for p in parents:
                complete[lost] += F(1, choices[p])
            if len({choices[p] for p in parents}) > 1:
                counts["hidden_W"] += 1
            child = adjacency(n + 1, result)[n]
        else:
            w, = old - live
            counts["deaths"] += 1
            deaths[w] += 1
            after = distances(live, result)
            check_transport(w, adj, links, result, parents, before, after, counts)
            if len(parents) == 2:
                a, b = parents
                assert result - links == {edge(a, b)}
                assert {after[p][a] for p in parents} == {0, 1}
                counts["hidden_mark"] += 1

        # Only the labels and links before and after enter these observations.
        for a, b in links:
            if a in live and b in live:
                if (a, b) not in result:
                    assert n in live and {a, b} <= child
                    third, = (child - {a, b}) or {None}
                    observed[a, b][third] += 1
                continue
            # Hand the record to the other end exactly when the center dies.
            for u, v in ((a, b), (b, a)):
                carrier = v if u not in live else u
                assert carrier in live
                assert len(live) == 1 or any(carrier in link for link in result)
                if u not in live and any(after[carrier][x] > before[u][x] for x in live):
                    counts["handoff_growth"] += 1

    assert sum(births.values()) == counts["births"]
    assert sum(deaths.values()) == counts["deaths"]
    for u in old:
        k = len(adj[u])
        triangles = sum(edge(v, w) in links for v, w in combinations(adj[u], 2))
        assert deaths[u] == loss_count(u, adj, triangles)
        expected = {1: 1, 2: F(1, 2)}.get(n, k * choices[u] - triangles)
        assert births[u] == expected
        if n >= 3:
            assert births[u] >= max(deaths[u] + 1, 2 * deaths[u])
            assert forced[u] == k * choices[u] - 2 * triangles
            assert forced[u] >= 2 * deaths[u]
            if k == 2 and triangles:
                assert forced[u] == deaths[u] == 0
    if n > 1:
        assert counts["births"] * potential[n] - counts["deaths"] * potential[n-1] >= 1
    else:
        assert (counts["births"], counts["deaths"]) == (1, 0)

    rows = {}
    by_degree = defaultdict(set)
    for a, b in links:
        assert complete[a, b] == 2
        assert F(instructions[a, b], choices[a] + choices[b]) == 1
        occurrences = observed[a, b]
        K = sum(occurrences.values())
        for u, v in ((a, b), (b, a)):
            left = adj[u] - {v} or {None}
            right = adj[v] - {u} or {None}
            d = len(left | right)
            assert K == d
            assert d == choices[u] + choices[v] - len(adj[u] & adj[v]) - (n == 2)
            assert sum(F(m, d) for m in occurrences.values()) == 1
            assert sum(F(m, choices[u]) for y, m in occurrences.items() if y in left) == 1
            squared = sum(F(m, d**2) for m in occurrences.values())
            one_end = sum(F(m, choices[u]**2) for y, m in occurrences.items() if y in left)
            assert squared == F(1, d) <= one_end == F(1, choices[u]) <= 1
            for y in left:
                assert occurrences[y] == 1
                counts["nominations"] += 1
            counts["contacts"] += 1
            rows[u, v] = K, deaths[u], deaths[v]
            by_degree[len(adj[u]), len(adj[v])].add(K)
    counts["degree_conflict"] = int(any(len(values) > 1 for values in by_degree.values()))
    return counts, rows, events


def check_multiplicity(events, doubled, single):
    for link, expected in ((doubled, 2), (single, 1)):
        seen = {len(parents) for (live, result), parents in events.items()
                if set(link) <= live and link not in result}
        assert seen == {expected}


def witnesses():
    """Cases fixed before the search. Indices name identities, not positions."""
    path = {(0, 1), (1, 2)}
    paw = path | {(0, 2), (2, 3)}
    diamond = paw | {(0, 3)}
    yield path, "path3"
    yield path | {(2, 3)}, "path4"
    yield paw, "paw"
    yield diamond, "diamond"
    yield paw | {(3, 4)}, "tail"


def check_witness(name, rows, events):
    def possible(live, links):
        return set(events[frozenset(live), frozenset(links)])

    if name == "path3":
        assert possible({0, 2}, {(0, 2)}) == {0, 2}
    elif name == "path4":
        assert [rows[e] for e in [(0, 1), (1, 0), (1, 2)]] == [(2, 0, 1), (2, 1, 0), (2, 1, 1)]
    elif name == "paw":
        assert [rows[e][0] for e in [(0, 1), (0, 2), (2, 3)]] == [1, 2, 3]
        check_multiplicity(events, (0, 1), (2, 3))
        split = {(0, 1), (1, 2), (2, 3), (0, 4), (1, 4), (2, 4)}
        assert possible(range(5), split) == {0, 2}
        assert possible({0, 1, 3}, {(0, 1), (0, 3)}) == {0}
        assert distances({0, 1, 3}, {(0, 1), (0, 3)})[1][3] == 2
    elif name == "diamond":
        assert possible({1, 2, 3}, {(1, 2), (2, 3), (1, 3)}) == {1, 3}
    elif name == "tail":
        assert (rows[2, 0][0], rows[2, 3][0]) == (2, 3)


def follow_up(potential):
    diamond = {(0, 1), (0, 2), (0, 3), (1, 2), (2, 3), (2, 4), (4, 5), (5, 6)}
    counts, _, events = check_graph(7, diamond, potential)
    live = frozenset(range(1, 7))
    result = frozenset(link for link in diamond if 0 not in link) | {(1, 3)}
    assert set(events[live, result]) == {1, 3}
    swap = {1: 3, 3: 1}
    for links in (diamond, result):
        assert {edge(swap.get(a, a), swap.get(b, b)) for a, b in links} == links
    print("seven-site diamond has candidates 1 and 3 with", counts["lists"], "lists checked")

    tree = {(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (3, 6)}
    _, rows, events = check_graph(7, tree, potential)
    assert (rows[0, 1][0], rows[6, 3][0]) == (2, 3)
    views = Counter()
    for u, v in ((0, 1), (6, 3)):
        for live, links in events:
            if {u, v} <= live and edge(u, v) not in links:
                child, = adjacency(8, links)[u]
                local = {u: 0, v: 1, child: 2}
                view = frozenset(edge(local[a], local[b]) for a, b in links
                                 if a in local and b in local)
                views[view] += 1
    assert views == {frozenset({(0, 2), (1, 2)}): 5}
    print("seven-site tree has 2 and 3 transfers with one local view")

    tail = {(0, 1), (0, 2), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)}
    _, _, events = check_graph(7, tail, potential)
    check_multiplicity(events, (0, 1), (5, 6))
    print("seven-site triangle with tail has multiplicities 2 and 1")


def main():
    fields = ["graphs", "contacts", "nominations", "births", "hidden_W", "deaths",
              "hidden_mark", "handoff_growth", "degree_conflict", "lists"]
    print("n", *fields)
    potential = [F(0), F(0), F(1), F(1, 2)]
    for size in range(4, 8):
        harmonic = sum(F(1, i) for i in range(1, size))
        assert sum(potential) == harmonic + F(1, 6) - potential[-1]
        potential.append((potential[-1] + F(1, size)) / 2)
    examples = {frozenset(links): name for links, name in witnesses()}
    first = {}
    total = Counter()
    for n in range(1, 6):
        row = Counter()
        for links in graphs(n):
            counts, rows, events = check_graph(n, links, potential)
            row.update(counts)
            name = examples.pop(frozenset(links), None)
            if name:
                check_witness(name, rows, events)
        for key in fields:
            if row[key]:
                first.setdefault(key, n)
        total.update(row)
        print(n, *(row[key] for key in fields))
    assert not examples
    assert first["hidden_mark"] == 3 and first["hidden_W"] == 4
    assert first["handoff_growth"] == 4 and first["degree_conflict"] == 5
    print("total", *(total[key] for key in fields))
    follow_up(potential)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    main()
