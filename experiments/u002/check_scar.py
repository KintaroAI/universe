"""U-002b.05. Explicit binary cycle ranks and a three-record repair search."""
from collections import Counter, defaultdict, deque
from functools import lru_cache
from itertools import combinations, permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_distinct import births, deaths
from check_inverse_drift import adjacency, edge, graphs
from check_face import perfect


@lru_cache(maxsize=50000)
def ranks(state):
    live, links = state
    index = {e: i for i, e in enumerate(links)}
    adj = adjacency(max(live)+1, links)
    pivots = {}
    count = 0
    for u, v in links:
        for w in adj[u] & adj[v]:
            if w <= v:
                continue
            count += 1
            mask = (1 << index[u, v]) | (1 << index[u, w]) | (1 << index[v, w])
            while mask:
                i = mask.bit_length()-1
                if i not in pivots:
                    pivots[i] = mask
                    break
                mask ^= pivots[i]
    mu = len(links)-len(live)+1
    assert len(pivots) <= mu
    return count-mu, mu-len(pivots)


def damage(links, u, v, w):
    assert (u, v) in links
    return links-{(u, v)} | {edge(u, w), edge(v, w)}


def batch(label, n, inputs):
    totals = Counter()
    live = frozenset(range(n))
    for links in inputs:
        state = live, frozenset(links)
        J, h = ranks(state)
        adj = adjacency(n, links)
        closed = perfect(*state)
        totals.update(inputs=1, closed=int(closed))
        if closed:
            assert J == h == 0
        for group in (births(state, n), deaths(state)):
            for out in group:
                j, b = ranks(out)
                if J == j:
                    totals.update(votes=1)
                    assert b == h
        for u, v in links:
            c = len(adj[u] & adj[v])
            if c == 0:
                continue
            j, b = ranks((live | {n}, frozenset(damage(links, u, v, n))))
            assert j == J-c and 0 <= b-h <= c
            assert b-h == c or not closed
            totals.update(damage=1, class_damage=closed, smaller=b-h < c, none=b == h)
    print(label, *(totals[k] for k in "inputs closed votes damage class_damage smaller none".split()),
          flush=True)


# Preserve all three role names, quotient only the other sites.
def canonical(state, marks):
    live, links = state
    adj = adjacency(max(live)+1, links)
    groups = defaultdict(list)
    for v in live-set(marks):
        signature = len(adj[v]), tuple(i in adj[v] for i in marks)
        groups[signature].append(v)
    best = None
    for blocks in product(*(permutations(groups[k]) for k in sorted(groups))):
        order = list(marks)+[x for block in blocks for x in block]
        new = {v: i for i, v in enumerate(order)}
        result = tuple(sorted(edge(new[a], new[b]) for a, b in links))
        if best is None or result < best[0]:
            best = result, order
    return (len(live), best[0]), best[1]


MARKS = (0, 1, 2)
FACE = frozenset(combinations(MARKS, 2))


def search(label, start, limit):
    initial = canonical(start, MARKS)[0]
    J, h = ranks(start)
    queue = deque([initial])
    path = {initial: None}
    visits = 0
    while queue:
        key = queue.popleft()
        n, edges = key
        state = frozenset(range(n)), frozenset(edges)
        assert ranks(state) == (J, h)
        if FACE <= state[1]:
            back = []
            while path[key] is not None:
                prev, step = path[key]
                back.append(step)
                key = prev
            print(label, limit, "visited", visits, "success", len(back))
            print("start", initial)
            for action in reversed(back):
                print(action)
            return True
        visits += 1
        for up, moves in ((False, deaths(state)), (True, births(state, n) if n < limit else {})):
            for out, parents in moves.items():
                if ranks(out)[0] != J:
                    continue
                if up:
                    description = ("birth", n, sorted(state[1]-out[1]), sorted(out[1]-state[1]))
                    carriers = [MARKS]
                else:
                    gone, = state[0]-out[0]
                    description = ("death", gone, sorted(out[1]-state[1]), sorted(parents))
                    carriers = [MARKS] if gone >= 3 else [
                        tuple(p if i == gone else i for i in MARKS)
                        for p in parents if p not in MARKS]
                for marks in carriers:
                    candidate, order = canonical(out, marks)
                    if candidate not in path:
                        path[candidate] = key, (description, order, candidate)
                        queue.append(candidate)
    print(label, limit, "visited", visits, "unrepaired", flush=True)
    return False


def main(action):
    if action == "search":
        for label, n, extra in (("square", 4, set()), ("diamond", 5, {(0, 4), (1, 4)})):
            state = frozenset(range(n)), damage(FACE, 0, 2, 3) | extra
            for limit in range(n, 8):
                if search(label, state, limit):
                    break
    else:
        ceiling = int(action)
        assert 1 <= ceiling <= 6
        print("input graphs class votes damaged class_damage smaller unchanged")
        for n in range(1, ceiling+1):
            batch(n, n, graphs(n))
        if ceiling == 6:
            batch("book", 16, [{(0, 1)} | {(i, j) for i in range(2) for j in range(2, 16)}])
            batch("wheel", 16, [{(0, i) for i in range(1, 16)} | {(i, i+1) for i in range(1, 15)}
                               | {(1, 15)}])
            batch("K4", 4, [set(combinations(range(4), 2))])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main(sys.argv[1])
