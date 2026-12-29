"""U-005a.20. Direct count of observed channels and squared uncovered degrees."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "u001"), str(ROOT / "u002")]
from check_distinct import births, deaths
from check_face import perfect
from check_inverse_drift import graphs, adjacency


def scores(adj, links):
    common = {e: adj[e[0]] & adj[e[1]] for e in links}
    bare = Counter(v for e, options in common.items() if not options for v in e)
    P = sum(q*q for q in bare.values())
    return P, bare, common, sum(len(a) for a in common.values())//3


def check(n, links):
    live = frozenset(range(n))
    state = live, frozenset(links)
    assert perfect(*state)
    adj = adjacency(n, links)
    P, q, common, T = scores(adj, links)
    A = sum(len(row)*q[i] for i, row in enumerate(adj))
    U = sum(len(row)*q[i]**2 for i, row in enumerate(adj))
    assert A*A <= 4*n*U
    seen = Counter()
    gain = Counter()
    z = 0
    for up, moves in enumerate((deaths(state), births(state, n))):
        for sites, edges in moves:
            new = adjacency(n+1, edges)
            p, _, _, t = scores(new, edges)
            if t-len(edges)+len(sites) != T-len(links)+n:
                continue
            z += 1
            if up and n >= 2:
                (a, b), = links-edges
                for v, x in ((a, b), (b, a)):
                    for y in (adj[v]-{x} or {None}):
                        if (y is None and len(new[n]) == 2) or y in new[n]:
                            seen[v, x, y] += 1
            gain[up] += p-P
    assert 8*n*sum(gain.values()) <= (456*n-z)*z
    if n < 3:
        return z, len(seen), 0
    assert n <= z <= A+4*n and A <= 2*z
    assert gain[1] <= 4*z-U+n and gain[0] <= 8*A+32*n
    assert z*z <= 8*n*U+32*n*z
    blocked = 0
    for v, neighbors in enumerate(adj):
        rest = set(neighbors)
        while rest:
            x = next(x for x in rest if len(adj[x] & rest) <= 1)
            rest.remove(x)
        choices = 0
        for x in neighbors:
            shared = common[min(v, x), max(v, x)]
            for y in (neighbors-{x} or {None}):
                assert seen[v, x, y] == int(shared <= {y})
                choices += seen[v, x, y]
            blocked += len(shared) > 1
        assert choices >= 1
    return z, len(seen), blocked


def batch(label, n, inputs):
    count = z = nominations = blocked = 0
    for links in inputs:
        if perfect(frozenset(range(n)), links):
            votes, usable, forbidden = check(n, links)
            count += 1
            z += votes
            nominations += usable
            blocked += forbidden
    print(label, count, z, nominations, blocked, flush=True)


def main(limit):
    assert 1 <= limit <= 6
    print("input graphs votes nominations blocked_contacts")
    for n in range(1, limit+1):
        batch(n, n, graphs(n))
    if limit == 6:
        batch("star", 24, [{(0, i) for i in range(1, 24)}])
        batch("leaves", 24, [{(0, 1)} | {(i, j) for i in range(2) for j in range(2, 13)}
                             | {(j-11, j) for j in range(13, 24)}])
        batch("fan", 24, [{(0, i) for i in range(1, 24)} | {(i, i+1) for i in range(1, 23)}])
        batch("chain", 24, [{(i, i+d) for d in (1, 2) for i in range(24-d)}])
        wheel = {(0, i) for i in range(1, 8)} | {(i, i+1) for i in range(1, 7)} | {(1, 7)}
        for n, links in ((8, wheel), (4, set(combinations(range(4), 2)))):
            adj = adjacency(n, links)
            assert not perfect(frozenset(range(n)), links)
            assert all(len(adj[0] & adj[x]) == 2 for x in adj[0])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main(int(sys.argv[1]))
