"""A deterministic echo on a growing path, plus the exact fair relay audit."""
from check_relay import check, distances, edge, split


def zero_ticks(d):
    # Start on a path. Sender 1 nominates edge 01. Receiver is d links to its right.
    target = d+1
    edges = {(i, i+1) for i in range(target)}
    n = target+1
    assert distances(range(n), edges)[1][target] == d
    bits = [0]*n
    bits[1] = 1

    def step(v, x):
        assert edge(v, x) in edges and edge(v, x) != (0, 1)
        spec = {x: "transfer"}
        share = sorted(a for a in range(len(bits)) if a != x and edge(a, v) in edges)
        if share:
            spec[share[0]] = "share"
        child = len(bits)
        result = split(edges, v, child, spec)
        assert (0, 1) in result
        bits[v] = bits[x] = bits[v] | bits[x]
        bits.append(bits[v])
        return result, child

    path = [1]
    for i in range(1, target):
        assert bits[target] == 0
        edges, w = step(i, i+1)
        path.extend([w, i+1])
    assert bits[target] == 1
    bits[target] |= 2
    for a, b in zip(path[:0:-1], path[-2::-1]):
        assert not bits[1] & 2
        edges, _ = step(a, b)
    assert bits[1] == 3 and len(bits)-n == 3*d


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    for d in range(1, 65):
        zero_ticks(d)
    print("Distinct echoes for d = 1 through 64 with no loss of contact 01")
    print("graphs configurations link and split checks")
    print(*map(sum, zip(*(check(n, inverse=True) for n in range(2, 6)))))
