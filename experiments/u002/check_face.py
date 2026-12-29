"""U-002b.02. Full changes, triangle counts, closure and vote ledgers."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_distinct import births, deaths
from check_inverse_drift import adjacency, graphs


def triangles(links):
    adj = adjacency(max((max(e) for e in links), default=0)+1, links)
    return sum(len(adj[u] & adj[v]) for u, v in links)//3


def perfect(live, links):
    """Test for a simplicial elimination order with at most two later neighbors."""
    adj = adjacency(max(live)+1, links)
    left = set(live)
    while left:
        for v in left:
            near = adj[v] & left
            if len(near) < 2 or (len(near) == 2 and tuple(sorted(near)) in links):
                break
        else:
            return False
        left.remove(v)
    return True


def thin(links):
    # Only used on the closed class where the uncovered edges are bridges.
    if not links:
        return True
    adj = adjacency(max(max(e) for e in links)+1, links)
    return any(not adj[u] & adj[v] for u, v in links)


def test(n, edges):
    live = frozenset(range(n))
    links = frozenset(edges)
    state = live, links
    adj = adjacency(n, links)
    charge = triangles(links) - len(links)+n-1
    closed = perfect(*state)
    if closed:
        assert charge == 0
    row = Counter(inputs=1, closed=int(closed), outside=int(not closed and charge == 0))
    b = Counter()
    c = Counter()
    for up, changes in ((True, births(state, n)), (False, deaths(state))):
        for out, parents in changes.items():
            alive, after = out
            if up:
                if n == 1:
                    ok = True
                else:
                    (u, v), = links - after
                    new = adjacency(n+1, after)
                    ok = adj[u] & adj[v] <= new[n]
                    # Every unrestricted birth leaves a usable edge at its child.
                    assert min(len(new[n] & new[x]) for x in new[n]) <= 1
            else:
                w, = live - alive
                if n == 2:
                    ok = True
                else:
                    (u, v), = after - links
                    ok = (adj[u] & adj[v]) - {w} <= adj[w]
                assert ok or not closed
            assert ok == (triangles(after)-len(after)+len(alive)-1 == charge)
            row["all"] += 1
            if not ok:
                continue
            if closed:
                assert perfect(*out)
                if min(n, len(alive)) >= 2:
                    assert thin(links) == thin(after)
            if up:
                row["B"] += 1
                for x in parents:
                    b[x] += 2//len(parents)
            else:
                row["C"] += 1
                c[w] += 1
    B, C = row["B"], row["C"]
    assert 2*B == sum(b.values()) and C == sum(c.values())
    row["stuck"] = int(B+C == 0)
    row["flat"] = int(B == C and B > 0)
    if n >= 3:
        for x in live:
            count = sum(len(adj[x] & adj[y]) == 1 for y in adj[x])
            private = sum(not adj[x] & adj[y] for y in adj[x])
            assert b[x] == count + 2*private*max(1, len(adj[x])-1)
            assert b[x] >= 2*c[x] and c[x] <= 2
        assert B >= C
        if closed:
            assert B-C >= 2 and n*(B-C) >= 2*C
    return row


def main(ceiling):
    assert 1 <= ceiling <= 6
    keys = "inputs closed outside all B C stuck flat".split()
    print("n", *keys)
    for n in range(1, ceiling+1):
        total = Counter()
        for edges in graphs(n):
            try:
                total.update(test(n, edges))
            except AssertionError as e:
                raise AssertionError((n, sorted(edges))) from e
        print(n, *(total[k] for k in keys), flush=True)
    if ceiling == 6:
        for k in (4, 5, 7, 16, 31):
            path = {(0, i) for i in range(1, k+1)} | {(i, i+1) for i in range(1, k)}
            fan = test(k+1, path)
            wheel = test(k+1, path | {(1, k)})
            assert (fan["B"], fan["C"]) == (k+1, k-2)
            assert (wheel["B"], wheel["C"]) == (k, k if k > 4 else 0)
            print("rim", k, fan["B"], fan["C"], wheel["B"], wheel["C"])
        book = {(0, 1)} | {(i, j) for i in range(2) for j in range(2, 17)}
        strip = {(i, i+d) for d in (1, 2) for i in range(17-d)}
        ring = {(i, i+1) for i in range(16)} | {(0, 16)}
        for name, edges in (("book", book), ("strip", strip), ("ring", ring)):
            info = test(17, edges)
            print(name, info["closed"], info["B"], info["C"])
        assert test(4, set(combinations(range(4), 2)))["stuck"]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main(int(sys.argv[1]))
