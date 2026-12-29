"""U-001g.17. Re-read the strip from each output and compare hub identities."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u002"))
from check_strip import build
from check_face import triangles
from check_distinct import births, deaths
from check_inverse_drift import adjacency


def hubs(state, left):
    live, links = state
    adj = adjacency(max(live)+1, links)
    assert len(adj[left]) == 2
    front = list(adj[left])
    runs = []
    previous = left
    while True:
        new, = (adj[front[0]] & adj[front[1]])-{previous}
        if len(adj[new]) == 2:
            break
        keep, = [i for i in range(2) if len(adj[front[i]] & adj[new]) == 2]
        h = front[keep]
        if not runs or runs[-1][0] != h:
            runs.append([h, 0])
        runs[-1][1] += 1
        i = 1-keep
        previous, front[i] = front[i], new
    assert len(runs) == len(set(h for h, k in runs))
    assert {h for h, k in runs} == {h for h in live if len(adj[h]) >= 4}
    for i, (h, k) in enumerate(runs):
        assert len(adj[h]) == k+3
        if i:
            assert h in adj[runs[i-1][0]]
    return runs


def weight(runs, target):
    d = next(i for i, (v, length) in enumerate(runs) if v == target)
    return F(3, 5)**d * (F(13, 15) if d and runs[0][1] > 1 else 1)


def check(word, counts):
    state = build(word)
    n = len(state[0])
    before = hubs(state, 0)
    counts["inputs"] += 1
    for group in (births(state, n), deaths(state)):
        for out in group:
            if triangles(out[1]) != len(out[0])-2:
                continue
            if len(out[0]) < 4:
                assert not before
                continue
            after = hubs(out, 0)
            counts["votes"] += 1
            old = dict(before)
            new = dict(after)
            removed, added = set(old)-set(new), set(new)-set(old)
            for h in removed:
                assert old[h] == 1 and h in (before[0][0], before[-1][0])
                assert h in out[0]
            for h in added:
                assert new[h] == 1 and h in (after[0][0], after[-1][0])
            assert [h for h in old if h in new] == [h for h in new if h in old]
            assert sum(abs(old.get(h, 0)-new.get(h, 0)) for h in set(old)|set(new)) == 1
    if len(before) < 3:
        return
    updates = [hubs(out, 0) for group in (births(state, n), deaths(state)) for out in group
               if triangles(out[1]) == len(out[0])-2]
    assert len(updates) >= n
    for target, _ in before[1:-1]:
        for rev in (1, -1):
            start = weight(before[::rev], target)
            change = sum(weight(r[::rev], target)-start for r in updates)
            counts["ends"] += 1
            counts["exact"] += change == 0
            assert change <= 0, (word, target, rev, change)


def batch(length, words):
    counts = Counter()
    for word in words:
        check(word, counts)
    assert counts["votes"] >= 4*counts["inputs"]
    print(length, *(counts[key] for key in ("inputs", "votes", "ends", "exact")), flush=True)


def main(ceiling):
    print("length inputs votes protected_ends equalities")
    for length in range(ceiling+1):
        batch(length, map("".join, product("01", repeat=length)))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main(int(sys.argv[1]))
