"""Slow validation via full class lists and all simple cycles on small graphs."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_inverse_drift import adjacency, edge
from check_distinct import deaths


def simple_cycles(adj, path):
    for v in adj[path[-1]]:
        if v == path[0]:
            if len(path) >= 3 and path[1] < path[-1]:
                yield path
        elif v > path[0] and v not in path:
            yield from simple_cycles(adj, path+(v,))


def signature(labels, cycles, child=-1, parent=-1):
    result = 0
    for i, walk in enumerate(cycles):
        bit = 0
        prev = parent if walk[-1] == child else walk[-1]
        for u in walk:
            v = parent if u == child else u
            if prev != v:
                bit ^= edge(prev, v) in labels
            prev = v
        result |= bit << i
    return result


class All:
    def __init__(self, live, links):
        self.state = live, links
        adj = adjacency(max(live)+1, links)
        self.cycles = [c for u in sorted(live) for c in simple_cycles(adj, (u,))]
        faces = sum(1 << i for i, c in enumerate(self.cycles) if len(c) == 3)
        start = min(live)
        seen = {start}
        queue = [start]
        tree = set()
        for u in queue:
            for v in sorted(adj[u]):
                if v not in seen:
                    seen.add(v)
                    queue.append(v)
                    tree.add(edge(u, v))
        assert seen == live
        # Gauge fix on an independently chosen breadth-first tree.
        extra = sorted(links-tree)
        self.classes = {}
        for code in range(1 << len(extra)):
            labels = {e for i, e in enumerate(extra) if code >> i & 1}
            s = signature(labels, self.cycles)
            if not s & faces:
                assert s not in self.classes
                self.classes[s] = labels

    def report(self, start):
        result = []
        for minimum in (0, start):
            for limit in (100, 4, 8):
                mask = sum(1 << i for i, c in enumerate(self.cycles)
                           if min(c) >= minimum and len(c) <= limit)
                values = {mask & v for v in self.live}
                rank = len(values).bit_length()-1
                assert len(values) == 1 << rank
                result.append(rank)
        return tuple(result)


def update(before, after):
    up = len(after.state[0]) > len(before.state[0])
    small, big = (before, after) if up else (after, before)
    w, = big.state[0]-small.state[0]
    candidates = deaths(big.state, small.state)[small.state]
    assert candidates
    result = {}
    for value, labels in small.classes.items():
        images = {signature(labels, big.cycles, w, u) for u in candidates}
        assert len(images) == 1
        image, = images
        assert image in big.classes and image not in result.values()
        result[value] = image
    if up:
        after.live = {result[a] for a in before.live}
    else:
        after.live = {a for a, b in result.items() if b in before.live}
    return up, len(candidates) == 2


def main(file):
    last = None
    samples = changes = ties = losses = new = 0
    for line in Path(file).read_text().splitlines():
        numbers, vertices, links = line.split(":")
        trial, t, start, old, *scores = map(int, numbers.split())
        live = frozenset(map(int, vertices.split()))
        edges = frozenset(edge(*map(int, token.split(","))) for token in links.split())
        a = All(live, edges)
        if trial != last:
            assert t == 0
            a.live = set(a.classes)
            last = trial
        else:
            up, both = update(previous, a)
            changes += 1
            ties += both
            losses += not up and len(previous.live) > len(a.live)
        assert old == sum(v < start for v in live)
        assert a.report(start) == tuple(scores[:-1])
        new += scores[3] > 0
        samples += 1
        previous = a
    print("states changes ambiguous losses new-only", samples, changes, ties, losses, new)
    assert losses > 0 and changes > 10 and ties > 0 and new > 0


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main(sys.argv[1])
