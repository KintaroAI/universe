"""U-001g.16. Distances from the actual graph versus the strip recurrence."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u002"))
from check_strip import build, runs
from check_inverse_drift import adjacency, distances_from


def dword(word):
    pair = [1, 1]
    for side in word:
        pair[int(side)] = min(pair)+1
    return min(pair)+1


def batch(label, words):
    cases = mismatch = lower = upper = 0
    for word in words:
        live, links = build(word)
        n = len(live)
        adj = adjacency(n, links)
        d = distances_from(adj, 0)[n-1]
        diameter = max(max(distances_from(adj, v).values()) for v in live)
        r = runs(word)
        assert dword(word) == d
        assert 2+r//2 <= d <= 2+r
        cases += 1
        mismatch += diameter != d
        lower += d == 2+r//2
        upper += d == 2+r
    print(label, cases, mismatch, lower, upper, flush=True)


def main(limit):
    assert 1 <= limit <= 11
    print("length words ear_not_diameter lower upper")
    for length in range(limit+1):
        batch(length, map("".join, product("01", repeat=length)))
    batch("original", ["0"*40, "01"*20, "0100011110"*4])
    if limit == 11:
        batch("new", ["0010001"*71, "1"*64+"01"*40+"0"*63, "00001"*97])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main(int(sys.argv[1]))
