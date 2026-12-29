"""U-005a.25. Check every lifted endpoint transition, then explicit histories."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_inverse_drift import adjacency, edge, graphs, splits


def signatures(n, edges, adj):
    # Set the labels of a rooted spanning tree to zero. Every class
    # has exactly one such representative. Omit the all-zero class.
    order = [0]
    tree = set()
    for a in order:
        for b in sorted(adj[a]):
            if b not in order:
                tree.add(edge(a, b))
                order.append(b)
    assert len(order) == n
    chords = sorted(edges - tree)
    faces = [(edge(a, b), edge(a, c), edge(b, c)) for a, b in edges
             for c in adj[a] & adj[b] if c > b]
    for bits in product(range(2), repeat=len(chords)):
        ones = {e for e, b in zip(chords, bits) if b}
        if ones and all(sum(e in ones for e in face) % 2 == 0 for face in faces):
            yield {e: int(e in ones) for e in edges}


def distances(signs):
    vertices = {v for e in signs for v in e}
    adj = {(v, bit): [] for v in vertices for bit in (0, 1)}
    for (v, x), bit in signs.items():
        for b in (0, 1):
            adj[v, b].append((x, b ^ bit))
            adj[x, b ^ bit].append((v, b))
    result = {}
    for root in vertices:
        queue = [(root, 0)]
        row = result[root] = {(root, 0): 0}
        for u in queue:
            for y in adj[u]:
                if y not in row:
                    row[y] = row[u]+1
                    queue.append(y)
        assert len(row) == len(adj)
    return result


def grow(signs, v, x, y, w):
    after = signs.copy()
    after[edge(w, x)] = after.pop(edge(v, x))
    after[edge(v, w)] = 0
    if y is not None:
        after[edge(y, w)] = signs[edge(v, y)]
    return after


def compare(smaller, larger, signs, v, x, y, w, counts):
    # In this gauge the two copies of w contract onto v with
    # unchanged parity. Flip symmetry lets us start every route at 0.
    via = {v: 0, x: signs[edge(v, x)], w: 0}
    if y is not None:
        via[y] = signs[edge(v, y)]
    for birth in (True, False):
        pre, post = (smaller, larger) if birth else (larger, smaller)
        targets = [(b, (v if b == w else b)) for b in pre]
        for p in pre:
            # A survivor may wait, the erased site must hand off.
            destinations = {v if p == w else p}
            if p in via:
                destinations.update(q for q in via if q in post)
            for q in destinations:
                parity = 0 if p == q else via[p] ^ via[q]
                if birth:
                    name, cap = ("wait", 0) if p == q else (
                        ("third", 2) if y in (p, q) else ("edge", 1))
                elif p == q or p == w and q == v:
                    name, cap = "erase", 2
                elif p != w and x in (p, q):
                    name, cap = "across", 3
                else:
                    name, cap = "other", 2
                # Test both possible parities of every actual reference
                # endpoint. On the right translate the starting bit to 0.
                d, f = pre[p], post[q]
                drop = -2*len(post)
                for u, t in targets:
                    for b in (0, 1):
                        gain = d[u, b]-f[t, b ^ parity]
                        drop = max(drop, gain)
                        if not birth:
                            resting = v if p == w else p
                            passive = d[u, b]-post[resting][t, b]
                            leg = post[resting][q, parity]
                            assert 0 <= passive <= 2 and leg <= 2
                            assert gain <= passive+leg
                assert drop <= cap, (name, drop, signs, v, x, y, w, p, q)
                counts["pairs"] += 2*len(targets)
                counts[name] += drop == cap


def census(n):
    counts = Counter()
    for links in graphs(n):
        adj = adjacency(n, links)
        degrees = list(map(len, adj))
        if n == 6 and degrees != sorted(degrees):
            continue
        counts["graphs"] += 1
        for signs in signatures(n, links, adj):
            counts["signs"] += 1
            before = distances(signs)
            for v in range(n):
                for x, y, out in splits(links, v, n):
                    after = grow(signs, v, x, y, n)
                    assert set(after) == out
                    compare(before, distances(after), signs, v, x, y, n, counts)
                    counts["events"] += 1
    assert counts["events"] and counts["pairs"] and counts["edge"] and counts["third"]
    if n >= 5:
        assert counts["erase"] > 0 and counts["across"] > 0
    order = "graphs signs events pairs wait edge third erase other across".split()
    print(n, *(counts[k] for k in order), flush=True)


class History:
    """Track every reachable parity and one specified path through them."""
    def __init__(self, links, ones, h, broadcast):
        self.signs = {e: int(e in ones) for e in links}
        self.h = self.p = h
        self.record = self.bit = self.b = self.d = self.x = 0
        self.flags = {(h, 0)}
        self.broadcast = broadcast
        self.length = self.remaining()

    def remaining(self):
        return distances(self.signs)[self.p][self.h, self.record ^ self.bit ^ 1]

    def change(self, birth, v, x, y, w, destination=None):
        assert (self.h, self.record ^ 1) not in self.flags
        marks = self.signs
        if birth:
            newer = grow(marks, v, x, y, w)
            small, large = marks, newer
        else:
            newer = {e: b for e, b in marks.items() if w not in e}
            newer[edge(v, x)] = marks[edge(v, w)] ^ marks[edge(w, x)]
            small, large = newer, marks
            self.d += 1
        assert (x, y, set(large)) in splits(set(small), v, w)
        for a, b in small:
            for c, d in small:
                if c == b and (a, d) in small:
                    assert not (small[a, b] ^ small[b, d] ^ small[a, d])
        # Evaluate transfers through the parent on birth and the erased
        # site on death, allowing a nonzero label on the handoff edge.
        center = v if birth else w
        before = {v, x} if birth else {v, w}
        if self.broadcast:
            before.add(x)
            if y is not None:
                before.add(y)
        after = (before | {w}) if birth else (before - {w})
        costs = {u: (0 if u == center else marks[edge(center, u)]) for u in before}
        if birth:
            costs[w] = 0
        flags = {(u, b) for u, b in self.flags if u not in before}
        for u, b in self.flags:
            if u in before:
                flags.update((r, b ^ costs[u] ^ costs[r]) for r in after)
        if not birth and self.h == w:
            self.record ^= marks[edge(v, w)]
            self.h = v
        if destination is not None:
            assert self.p in before and destination in after and self.p != destination
            self.b += int(birth)
            self.x += int(not birth and self.p != w and x in (self.p, destination))
            self.bit ^= costs[self.p] ^ costs[destination]
            self.p = destination
        else:
            assert birth or self.p != w
        self.signs, self.flags = newer, flags
        assert (self.h, self.record) in flags and (self.p, self.bit) in flags
        assert self.length <= self.b*(1+self.broadcast)+2*self.d+self.x+self.remaining()

    def send(self, v, x, y, destination):
        child = max(max(e) for e in self.signs)+1
        self.change(True, v, x, y, child, destination)
        return child

    def delivered(self):
        assert self.p == self.h and self.bit != self.record
        return self.b*(1+self.broadcast)+2*self.d+self.x


def cycle(n):
    return {edge(i, (i+1) % n) for i in range(n)}


def transmit(history, path):
    # Always move along the given walk, optionally skipping a middle
    # vertex. The remaining edges must still be present at their turns.
    i = 0
    while i+1 < len(path):
        assert history.p == path[i]
        if history.broadcast and i+2 < len(path):
            a, b, c = path[i:i+3]
            history.send(b, a, c, c)
            i += 2
        else:
            a, b = path[i:i+2]
            options = [x for e in history.signs if a in e for x in e if x not in (a, b)]
            history.send(a, b, min(options, default=None), b)
            i += 1


def remote(k, broadcast):
    # Start with a square at 0 and the tail 6-5-4-0. Grow only
    # beyond site 5. Launch after 2k subdivisions and undo them.
    marks = {e: int(e == (0, 1)) for e in cycle(4) | {(0, 4), (4, 5), (5, 6)}}
    log = []
    v, y = 4, 5
    for w in range(7, 7+2*k):
        assert edge(v, 0) in marks and edge(v, y) in marks
        marks = grow(marks, v, 0, y, w)
        log.append((v, 0, y, w))
        y, v = v, w
    h = History(set(marks), {e for e, value in marks.items() if value}, 6, broadcast)
    for action in reversed(log):
        assert h.h not in action and h.p == h.h
        h.change(False, *action)
    assert h.length == 10+2*k and h.remaining() == 10
    bridge = h.send(5, 6, 4, 4 if broadcast else 5)
    if broadcast:
        h.send(0, 1, 4, 1)
        transmit(h, [1, 2, 3, 0, 4, bridge, 6])
    else:
        h.send(4, 5, bridge, 4)
        w = h.send(0, 4, 3, 0)
        transmit(h, [0, 1, 2, 3, w, 4, bridge, 6])
    h.delivered()
    assert h.b == (5 if broadcast else 10)


def examples(k):
    # A watched leaf link can tick repeatedly before launch traffic.
    n = k+3
    for broadcast in (False, True):
        remote(k, broadcast)
        for ticks in (0, k):
            h = History(cycle(n) | {(0, n)}, {(0, 1)}, 0, broadcast)
            for _ in range(ticks):
                h.change(True, n, 0, None, n+1)
                h.change(False, n, 0, None, n+1)
            transmit(h, list(range(n))+[0])
            assert h.length == n and h.b == ((n+1)//2 if broadcast else n)
            assert h.delivered() == n+(n % 2 if broadcast else 0)+2*ticks

        stem = list(range(4, 5+k))+[0]
        links = cycle(4) | {edge(x, y) for x, y in zip(stem, stem[1:])}
        for moving in (False, True):
            marks = {(0, 1), (4, 5)} if moving else {(0, 1)}
            h = History(links, marks, 5 if moving else 4, broadcast)
            for i in range(1, k+1):
                h.change(False, 4, stem[i+1], None, stem[i], 4 if i == 1 and moving else None)
            assert h.length == 2*k+(4 if moving else 6)
            assert h.remaining() == 6 and h.record == int(moving)
            if broadcast:
                h.send(0, 1, 4, 1)
                transmit(h, [1, 2, 3, 0, 4])
            else:
                w = h.send(0, 4, 3, 0)
                transmit(h, [0, 1, 2, 3, w, 4])
            assert h.delivered() == 2*k+6

    # A single broadcast erasure can save three steps.
    h = History(cycle(5) | {(5, 6), (0, 6)}, {(0, 1)}, 5, True)
    h.change(False, 5, 0, None, 6, 0)
    assert h.length == 9 and h.remaining() == 6
    transmit(h, [0, 1, 2, 3, 4, 0, 5])
    assert h.delivered() == 9 and h.x == 1

    # Repeat the three-step gain using ordinary erasures only.
    sites = list(range(4, 4+2*k))+[0]
    links = cycle(4)
    for i, a in enumerate(sites[:-1]):
        w, y = 4+2*k+2*i, 5+2*k+2*i
        links.update([edge(a, w), edge(w, sites[i+1]), edge(a, y), edge(w, y)])
    h = History(links, {(0, 1)}, 4, True)
    for i, a in enumerate(sites[:-1]):
        w = 4+2*k+2*i
        h.change(False, a, sites[i+1], w+1, w, sites[i+1])
    assert h.length == 8*k+4 and h.remaining() == 2*k+4
    transmit(h, [0, 1, 2, 3]+sites[::-1])
    assert h.delivered() == h.length and h.x == 2*k


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2 or sys.argv[1] not in ("5", "6"):
        raise SystemExit("Run with assertions enabled and argument 5 or 6")
    limit = int(sys.argv[1])
    print("n graphs signs splits pairs tight-wait edge third erase other across")
    for size in range(4, limit+1):
        census(size)
    for k in ([1, 2, 3] if limit == 5 else [4, 5, 8, 12]):
        examples(k)
        print("histories", k, "passed", flush=True)
