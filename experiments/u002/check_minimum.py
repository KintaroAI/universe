"""U-002a.12. Measure the shortest odd return after every distinct vote."""
from collections import Counter
from fractions import Fraction
from itertools import chain


from check_circumference import edge, rim, outcomes, adjacency
from check_return_length import product_graph


def minimum(adj, bits):
    assert bits
    assert all(v in adj[u] for u, v in bits)
    for u, v in bits:
        for x in adj[u] & adj[v]:
            assert (edge(v, x) in bits) != (edge(x, u) in bits)
    return min(product_graph(adj, bits, v)[0] for v in set(chain.from_iterable(bits)))


def after(graph_before, links, bits, child, parent, birth):
    if birth:
        projection = lambda u: parent if u == child else u
        return {(u, v) for u, v in links if edge(projection(u), projection(v)) in bits}
    # The vertex potential flip clears the edge to the chosen survivor.
    new = set()
    for u, v in bits:
        if child not in (u, v):
            new.add((u, v))
    for u, v in links-graph_before:
        if (edge(u, child) in bits) != (edge(v, child) in bits):
            new.add((u, v))
    return new


def test(n, links, assignment, k):
    adj = adjacency(n, links)
    assert minimum(adj, assignment) == k
    results = Counter()
    for dead, out, new, parents in outcomes(n, links):
        birth = dead is None
        child = n if birth else dead
        values = {minimum(new, after(links, out, assignment, child, p, birth)) for p in parents}
        assert len(values) == 1
        change = values.pop()-k
        assert change in ((0, 1) if birth else (-1, 0))
        results[change] += 1
    print(n, k, sum(results.values()), results[1], results[-1],
          Fraction(results[1]-results[-1], sum(results.values())), flush=True)
    return results


def disjoint(k):
    g = {(0, k)}
    for h in (0, k):
        g |= rim(list(range(h, h+k)))
        w = 2*k+int(h != 0)
        g |= {(h+1, w), (h+2, w)}
    row = test(2*k+2, g, {(2, 3), (k+2, k+3)}, k)
    assert not row[1] and row[-1] == 4


def shared(k, r):
    g = {(0, 1)}
    n = 2
    for _ in range(r):
        path = list(range(n, n+k-2))
        n += len(path)
        g.update(edge(a, b) for a, b in zip([0]+path, path+[1]))
        for x, y in zip(path[::2], path[1::2]):
            g |= {(x, n), (y, n)}
            n += 1
    row = test(n, g, {(0, 1)}, k)
    assert not row[1] and row[-1] == 2*r*((k-2)//2)


if __name__ == "__main__":
    print("sites initial votes up down drift")
    for k in [5, 6, 9, 14]:
        disjoint(k)
        for r in [2, 3, 5]:
            shared(k, r)
