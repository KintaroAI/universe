"""U-002a.10. Direct changes of a moving circuit on distinct adjacent graphs."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"u001"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"u005"))
from check_distinct import births, deaths
from check_inverse_drift import adjacency, edge, graphs
from check_detailed_balance import connected
from check_return_length import cycle_list


def rim(seq):
    return frozenset(edge(u, v) for u, v in zip(seq, seq[1:]+seq[:1]))


def frontier(adj, seq):
    sites = set(seq)
    if len(sites) < 4 or len(sites) != len(seq):
        return None
    for i, v in enumerate(seq):
        if adj[v] & sites != {seq[i-1], seq[(i+1) % len(seq)]}:
            return None
    outside = set().union(*(adj[v] for v in sites)) - sites
    if any(sites <= adj[u] for u in outside):
        return None
    return outside


def lift(seq, links, child, parents):
    missing = rim(seq)-links
    if not missing:
        return [seq]
    assert len(missing) == 1
    opts = []
    for i, u in enumerate(seq):
        v = seq[(i+1) % len(seq)]
        if edge(u, v) in missing:
            opts.append(seq[:i+1]+[child]+seq[i+1:])
            for parent in parents:
                assert parent in (u, v)
                opts.append([child if x == parent else x for x in seq])
    return opts


def collapse(seq, dead, parents):
    if dead not in seq:
        return [seq]
    return [[x if x != dead else v for x in seq if x != dead or v not in seq]
            for v in parents]


def outcomes(n, graph):
    state = frozenset(range(n)), frozenset(graph)
    for group in births(state, n), deaths(state):
        for (live, links), parents in group.items():
            dead = None if n in live else next(iter(state[0]-live))
            yield dead, links, adjacency(n+1, links), parents


def census(adj, seq, outside):
    sites = set(seq)
    F = sum(len((adj[u] | adj[v])-sites) for u, v in rim(seq))
    S = 0
    for u in sites:
        if len(adj[u]) == 3:
            z, = adj[u]-sites
            S += bool(adj[z] & adj[u] & sites)
    return F, S, len(outside)


def check(n, adj, seq, changes, stats):
    outside = frontier(adj, seq)
    if outside is None:
        return
    F, S, q = census(adj, seq, outside)
    k = len(seq)
    assert F >= S+q and S <= k
    r = len(adj[next(iter(outside))] & set(seq)) if q == 1 else 0
    assert q != 1 or S <= r <= k-1
    # Drift of the return score normalized by d_k. Multiply by
    # 20 * 2k * (2k+5) so all terms use exact integer comparisons.
    denom = 20*2*k*(2*k+5)
    small = int(q <= 1)
    clock_gain = plain = corrected = 0
    longer = shorter = reset = enter = leave = 0
    actual_down = deaths_total = H = 0
    for dead, links, new, parents in changes:
        shrink = False
        if dead is None:
            opts = lift(seq, links, n, parents)
        else:
            opts = collapse(seq, dead, parents)
            shrink = any(len(t) == k-1 for t in opts)
            shorter += int(shrink)
        good = {}
        for t in opts:
            after = frontier(new, t)
            if after is not None:
                good[rim(t)] = len(after)
        assert len(good) <= 1
        assert good or dead is not None
        if not good:
            stats["lost"] += 1
            deaths_total += 1
            H += not shrink
            clock_gain += 10+(q == 0)
            jump = -(2*k+3)*denom
            adjust = 0
        else:
            (edges, a), = good.items()
            h = len(edges)-k
            assert -1 <= h <= 1
            assert h == 0 or a >= q
            longer += h == 1
            actual_down += h == -1
            enter += q >= 2 and a <= 1
            leave += q == 1 and a >= 2 and not h
            reset += q != 0 and a == 0
            clock_gain += 10*h + (q == 0) - (a == 0)
            if h == -1:
                jump = (2*k+3)*(denom//(2*k))
                unit = jump
            elif h == 1:
                jump = -denom
                unit = (2*k+2)*(denom//(2*k+5))
            else:
                jump, unit = 0, denom
            adjust = unit//20 if a <= 1 else 0
        plain += jump
        corrected += jump+adjust-small*(denom//20)
    assert longer == F and shorter == S
    assert reset <= 2 and enter <= 10 and leave >= r*(r-1)
    assert clock_gain >= 8 and corrected <= 0 and plain <= 0
    ratio = 1+min(Fraction(1, 2), Fraction(6, k-2))
    assert ratio*S <= F+3*H
    # Direct next-price drift, including fatal shortenings.
    scale = Fraction(k+4, 5) if k >= 14 else 3+Fraction(3, 5)*Fraction(2, 3)**(14-k)
    exact = actual_down*ratio-longer-deaths_total*scale
    assert exact <= 0
    stats["sharp"] += exact == 0
    stats.update(tracks=1, changes=len(changes), longer=F, shorter=S, reset=reset,
                 enter=enter, tight=clock_gain == 8, zero=corrected == 0, plain_fail=plain > 0)


def batch(label, n, cases, specified=False):
    stats = Counter()
    for graph in cases:
        adj = adjacency(n, graph)
        sequences = [list(range(n-1))] if specified else [
            seq for links, seq in cycle_list(adj) if len(seq) >= 4 and frontier(adj, seq) is not None]
        stats["graphs"] += 1
        if not sequences:
            continue
        changes = list(outcomes(n, graph))
        for seq in sequences:
            check(n, adj, seq, changes, stats)
    print(label, *(stats[k] for k in fields), flush=True)
    return stats


def fixtures():
    cases = [links for links, _ in connected(7)[7].classes.values()]
    batch("seven", 7, cases)
    for k in (4, 5, 7, 8, 12, 32):
        ring = rim(list(range(k)))
        stats = batch("one"+str(k), k+1, [ring | {(0, k)}], True)
        assert stats["tracks"] == 1 and stats["longer"] == 2
        ear = batch("ear"+str(k), k+1, [ring | {(0, k), (1, k)}], True)
        assert ear["reset"] == 2 and ear["longer"] == 3 and ear["shorter"] == 2
        hub = batch("almost"+str(k), k+1, [ring | {(i, k) for i in range(1, k)}], True)
        assert hub["longer"] == k and hub["shorter"] == k-1
        assert hub["lost"] >= 2 and hub["plain_fail"] == 0
        assert ear["sharp"] == int(5 <= k <= 14)
        wheel = batch("wheel"+str(k), k+1, [ring | {(i, k) for i in range(k)}], True)
        assert not wheel["tracks"]
    for k in (14, 15, 32, 70):
        split = k//2
        case = rim(list(range(k))) | {(i, k) for i in range(split+1)}
        case |= {(i % k, k+1) for i in range(split, k+1)}
        stats = Counter()
        check(k+2, adjacency(k+2, case), list(range(k)),
              list(outcomes(k+2, case)), stats)
        print("two fans", k, stats["longer"], stats["shorter"], stats["sharp"], flush=True)
        assert (stats["longer"], stats["shorter"], stats["sharp"]) == (k+4, k-2, 1)
    large = {edge(i, (i+j) % 12) for j in [1, 2] for i in range(12)}
    batch("dense", 12, [large])


fields = "graphs tracks changes longer shorter lost reset enter tight zero plain_fail sharp".split()
if __name__ == "__main__":
    print("n", *fields)
    if sys.argv[1] == "held":
        fixtures()
    else:
        for n in range(4, int(sys.argv[1])+1):
            batch(n, n, graphs(n))
