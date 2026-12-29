"""U-005a.21. Try every graph outcome and every frontier in an interior gap."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u002"))
from check_strip import build, edge
from check_distinct import births, deaths
from check_face import triangles
from check_inverse_drift import adjacency


def changes(state):
    n = len(state[0])
    for split, options in ((True, births(state, n)), (False, deaths(state))):
        for out, parents in options.items():
            if triangles(out[1]) != len(out[0])-2:
                continue
            assert len(parents) == len(set(parents)) == 2
            child, = state[0] ^ out[0]
            u, v = parents
            before, after = (state, out) if split else (out, state)
            assert before[1]-after[1] == {edge(u, v)}
            adj = adjacency(n+1, after[1])
            y, = adj[child]-set(parents)
            assert child in adj[u] & adj[v]
            yield split, child, u, v, y


def check(word, count):
    state = build(word)
    moves = list(changes(state))
    n = len(state[0])
    count["words"] += 1
    count["votes"] += len(moves)
    assert sum(up for up, *_ in moves) == n
    front = [1, 2]
    gaps = []
    for child, symbol in enumerate(word, 3):
        side = int(symbol)
        hub = front[1-side]
        if not gaps or hub != gaps[-1][0]:
            gaps.append((hub, [front[side]]))
        gaps[-1][1].append(child)
        front[side] = child
    for i in range(1, len(gaps)-2):
        a, b = gaps[i][0], gaps[i+1][0]
        assert edge(a, b) in state[1]
        assert all({u, v} != {a, b} for _, _, u, v, _ in moves)
        assert sum(up and {a, b} <= {u, v, y} for up, _, u, v, y in moves) == 2
        count["pairs"] += 1
    for i, (h, path) in enumerate(gaps):
        if i == 0 or i == len(gaps)-1:
            continue
        assert path[0] == gaps[i-1][0] and path[-1] == gaps[i+1][0]
        for side in (1, -1):
            p = path[::side]
            for j in range(len(p)-1):
                active = set(p[:j+1])
                z = len(p)-j-1
                freq = Counter()
                for up, x, a, b, y in moves:
                    for v, w in ((a, b), (b, a)):
                        carriers = active.copy()
                        new = p.copy()
                        if up:
                            if v in active or w in active:
                                carriers.update((x, v, w))
                            if a in p and b in p:
                                assert y == h and abs(p.index(a)-p.index(b)) == 1
                                new.insert(max(p.index(a), p.index(b)), x)
                        else:
                            if x in active:
                                carriers.remove(x)
                                carriers.add(v)
                            if x in p:
                                assert y == h and x not in (p[0], p[-1])
                                new.remove(x)
                        assert h not in carriers
                        informed = [x for x in new if x in carriers]
                        assert informed == new[:len(informed)] and informed
                        freq[len(new)-len(informed)-z] += 1
                assert set(freq) <= {-1, 0, 1}
                assert freq[1] == 2*(z-1) and freq[-1] == 2*z+int(j > 0)
                count["frontiers"] += 1
                count["choices"] += sum(freq.values())


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("length words votes pairs frontiers choices")
    for length in range(3, int(sys.argv[1])+1):
        c = Counter()
        for letters in product("01", repeat=length):
            check("".join(letters), c)
        assert c["frontiers"] > 0 and (length == 3 or c["pairs"] > 0)
        print(length, *(c[k] for k in ("words", "votes", "pairs", "frontiers", "choices")), flush=True)
