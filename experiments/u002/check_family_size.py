"""U-002a.13. Check distinct occupied sites with all overlaps and direct fan lifts."""
from collections import Counter
from itertools import combinations
import sys

from check_circumference import (adjacency, connected, cycle_list, frontier, graphs,
                                 outcomes, rim)
from check_fan import divide


def mask(sites):
    return sum(1 << x for x in set(sites))


def union(rows):
    out = 0
    for x in rows:
        out |= x
    return out


def table(rows):
    """Subset unions in bit mask order."""
    d = [0]
    for row in rows:
        d += [t | row for t in d]
    return d


def counts(adj, sites, deaths):
    selected = {i for i in range(len(adj)) if (sites >> i) & 1}
    k = len(selected)
    s = sum(len(adj[i])-2 for i in selected)
    a = sum(deaths[i] == 2 for i in selected)
    b = sum(i not in selected and len(row & selected) == 1 for i, row in enumerate(adj))
    c = sum(i not in selected and len(row & selected) >= 2 for i, row in enumerate(adj))
    assert b+2*c <= s and sum(deaths[i] for i in selected) <= s-b+a
    assert bool(s) == (k != len(adj) or any(len(d) != 2 for d in adj))
    return k, s, a


def check(n, links, stats, seqs=None, sets=None, moves=None):
    adj = adjacency(n, links)
    if seqs is None:
        seqs = [r for _, r in cycle_list(adj) if frontier(adj, r) is not None]
    if not seqs:
        return
    if moves is None:
        moves = list(outcomes(n, links))
    stats["with_rim"] += 1
    stats["max_rims"] = max(stats["max_rims"], len(seqs))
    before = [mask(r) for r in seqs]
    deaths = Counter(m[0] for m in moves if m[0] is not None)
    if sets is None:
        combine = table
    else:
        def combine(rows):
            return [0] + [union(rows[j] for j in group) for group in sets]
    domains = combine(before)
    length = len(domains)
    stats["families"] += length-1
    stats["changes"] += (length-1)*len(moves)
    data = {sites: counts(adj, sites, deaths) for sites in set(domains[1:])}
    state = [None] + [data[u] for u in domains[1:]]
    insertions, hazards = [0]*length, [0]*length
    # Integer score gains for full and adversarial responses, bases 3 and 6.
    gain = {base: [0]*length for base in [3, 6]}
    worst = {base: [0]*length for base in [3, 6]}
    for m in moves:
        dead, _, new, _ = m
        near = 0 if dead is None else mask({dead} | adj[dead])
        lifted, mandatory, inserts, slides = [], [], [], []
        for seq, old in zip(seqs, before):
            _, keep, dk = divide(seq, m, n)
            x = union(mask(t) for t in keep)
            if not (old & near) and dead is not None:
                assert keep == [seq]
            lifted.append(x)
            mandatory.append(0 if old & near else old)
            inserts.append(int(dk == 1))
            slides.append(int(dead is None and dk == 0 and x != old))
        # Replaying every member twice gives the same occupied set.
        assert union(lifted) == union(lifted+lifted)
        after = combine(lifted)
        unaffected = combine(mandatory)
        extend, slide = combine(inserts), combine(slides)
        nz = {x: (x.bit_count(), any(len(new[u]) != 2 for u in range(n+1) if x >> u & 1))
              for x in set(after+unaffected)}
        for i in range(1, length):
            k, s, _ = state[i]
            new_k, new_s = nz[after[i]]
            if dead is None:
                assert k <= new_k <= k+1 and new_s
                assert (domains[i] & ~after[i]).bit_count() <= 1
                if extend[i]:
                    assert new_k == k+1 and not (domains[i] & ~after[i])
                    insertions[i] += 1
                    stats["mixed"] += slide[i]
                if not s:
                    assert new_k == k
            elif domains[i] & near:
                hazards[i] += 1
            else:
                assert new_k == k and new_s == bool(s)
            lower_k, lower_s = nz[unaffected[i]]
            for base in (3, 6):
                power = base**(k-4)
                start = (1+bool(s))*power
                actual = 2*base*power if not new_k or new_k > k else (1+new_s)*base**(new_k-4)
                if dead is None:
                    lower = actual
                else:
                    lower = 1 if not lower_k else (1+lower_s)*base**(lower_k-4)
                assert lower <= actual
                gain[base][i] += actual-start
                worst[base][i] += lower-start
    for i in range(1, length):
        k, s, a = state[i]
        f, h = insertions[i], hazards[i]
        assert h <= 4*s and h <= 2*s+a <= 2*f and s <= f
        if not s:
            assert f == h == 0 and len(moves) == 2*k
        else:
            stats["sharp"] += h == 2*f
        for base in (3, 6):
            assert gain[base][i] >= worst[base][i] >= 2
    return insertions[1], hazards[1]


def batch(n, cases):
    stats = Counter()
    for g in cases:
        stats["graphs"] += 1
        check(n, g, stats)
    print(n, dict(stats), flush=True)
    return stats


def held():
    six = batch(6, [g for g, _ in connected(6)[6].classes.values()])
    seven = batch(7, [g for g, _ in connected(7)[7].classes.values()])
    assert six["mixed"] and seven["mixed"]
    stats = Counter()
    for k in (4, 8, 16, 64):
        r = list(range(k))
        g = set(rim(r))
        for i in range(0, k, 2):
            x = k+i
            g.update([(i, x), (i+1, x), (x, x+1)])
        assert check(2*k, g, stats, [r]) == (3*k//2, 3*k)
    print("sharp", dict(stats), flush=True)
    for size in (3, 6, 12):
        stats = Counter()
        g = {(u, v) for u in (0, 1) for v in range(2, size+2)}
        paths = [[0, x, 1, y] for x, y in combinations(range(2, size+2), 2)]
        choices = [[0], list(range(len(paths))), *combinations(range(len(paths)), 2)]
        check(size+2, g, stats, paths, choices)
        assert stats["mixed"]
        print("parallel", size, dict(stats), flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "held":
        held()
    else:
        for n in (4, 5):
            batch(n, graphs(n))
