"""U-002a.05. Compare local counts to distinct full-graph outputs and carriers."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_distinct import births, deaths
from check_inverse_drift import graphs, adjacency


def weight(adj, triangle):
    outside = set()
    total = 0
    for u in triangle:
        assert triangle - {u} <= adj[u]
        outside.update(adj[u] - triangle)
        total += len(adj[u]) - 2
    return 10 + int(len(outside) == 1 and total >= 2)


def descendants(n, triangle, out, adj, parents):
    """Replace each compatible parent on a split, each erased mark on a merge."""
    live, _ = out
    if all(triangle - {u} <= adj[u] for u in triangle):
        return {triangle}
    result = set()
    for u in parents:
        if n in live:
            old, new = u, n
        else:
            old, = set(range(n)) - live
            new = u
        candidate = triangle - {old} | {new}
        if len(candidate) == 3 and all(candidate - {v} <= adj[v] for v in candidate):
            result.add(candidate)
    return result


def check(n, edges, stats):
    adj = adjacency(n, edges)
    triangles = [frozenset(t) for t in combinations(range(n), 3)
                 if all((i, j) in edges for i, j in combinations(t, 2))]
    stats["graphs"] += 1
    if not triangles:
        return
    state = frozenset(range(n)), frozenset(edges)
    outcomes = [(out, adjacency(n+1, out[1]), parents)
                for group in (births(state, n), deaths(state)) for out, parents in group.items()]
    for t in triangles:
        w = weight(adj, t)
        h = Counter(len(row & t) for i, row in enumerate(adj) if i not in t)
        f = 2*h[1] + 3*(h[2]+h[3])
        r = 2*sum(len(adj[u]) == 3 and len(adj[next(iter(adj[u]-t))] & t) == 1 for u in t)
        assert f+r >= 3 and (f+r == 3) == (w == 11)
        kind = Counter()
        drift = stopped = 0
        for out, after, parents in outcomes:
            up = n in out[0]
            kids = descendants(n, t, out, after, parents)
            kind[up, len(kids)] += 1
            payoff = sum(weight(after, s) for s in kids)
            drift += payoff - w
            stopped += (payoff if len(out[0]) >= 4 else 0) - w
            assert payoff <= 21 and (len(kids) < 2 or up)
            stats["largest"] = max(stats["largest"], payoff)
            if w == 11 and len(kids) == 2:
                assert payoff == 20
            if w == 10:
                if len(kids) == 2:
                    kind["daughters"] += payoff - 20
                if len(kids) == 1:
                    kind["up" if up else "down"] += payoff - 10
        assert (kind[True, 2], kind[True, 0], kind[False, 0]) == (3, f, r)
        assert kind["daughters"] <= 2
        assert kind["up"] <= 2*(h[1] == 1 and f == 2)
        assert kind["down"] <= (4 if f == 4 else 7 if 5 <= f <= 6 else 0)
        assert stopped <= drift <= -6, (n, sorted(edges), t, drift, kind)
        stats.update(tracks=1, changes=len(outcomes), special=w-10,
                     sharp=drift == -6, stopped_sharp=stopped == -6,
                     pairs=kind[True, 2], lost=f+r)
        stats["best"] = max(stats["best"], drift)


def sample(label, n, inputs):
    stats = Counter(best=-10**9)
    for edges in inputs:
        check(n, edges, stats)
    print(label, *(stats[k] for k in COLUMNS), flush=True)
    return stats


COLUMNS = "graphs tracks changes pairs lost special best sharp stopped_sharp largest".split()


def main(ceiling):
    assert 4 <= ceiling <= 6
    print("input", *COLUMNS)
    for n in range(4, ceiling+1):
        result = sample(n, n, graphs(n))
        assert result["largest"] == 21 and result["sharp"] > 0
    if ceiling == 6:
        base = {(0, 1), (0, 2), (1, 2)}
        tail = {(i, i+1) for i in range(3, 11)}
        sample("pendant", 12, [base | tail | {(0, 3)}])
        sample("diamond", 12, [base | tail | {(0, 3), (1, 3)}])
        sample("clique", 10, [set(combinations(range(10), 2))])
        sample("book", 24, [{(0, 1)} | {(i, j) for i in range(2) for j in range(2, 24)}])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main(int(sys.argv[1]))
