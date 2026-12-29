"""Explicit reachable failure in U-005a.15. Verify inverses by re-expansion."""
from check_orientation import split, valid


def strong(g, n):
    for src in range(n):
        seen = {src}
        for _ in range(n-1):
            seen.update({v for u, v in g if u in seen})
        if len(seen) < n:
            return False
    return True


def main():
    seed = frozenset((i, (i+j) % 5) for i in range(5) for j in (1, 2))
    first = split(seed, 5, 0, 1, 2)
    second = split(first, 6, 5, 0, 1)
    # Remove 6 into 1. The shared neighbor 5 is left with outdegree two
    # and no incoming link. The reverse split transfers 0 and shares 5.
    result = frozenset(e for e in second if 6 not in e) | {(0, 1)}
    assert result == seed | {(5, 1), (5, 2)}
    assert split(result, 6, 1, 0, 5) == second
    for n, g in [(5, seed), (6, first), (7, second), (6, result)]:
        assert valid(g, n)
        assert strong(g, n) == (g != result)
        print(n, "mutual", strong(g, n), "links", sorted(g))


if __name__ == "__main__":
    main()
