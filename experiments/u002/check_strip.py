"""U-002b.04. Check every graph vote against a binary strip word."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_distinct import births, deaths
from check_inverse_drift import adjacency
from check_face import triangles


def edge(u, v):
    return (min(u, v), max(u, v))


def build(word):
    links = {(0, 1), (0, 2), (1, 2)}
    if word is not None:
        ends = [1, 2]
        for w, side in enumerate(word+"E", 3):
            links.update(edge(x, w) for x in ends)
            if side != "E":
                ends[int(side)] = w
    return frozenset(range(max(max(e) for e in links)+1)), frozenset(links)


def canon(word):
    if word is None:
        return None
    swap = word.translate(str.maketrans("01", "10"))
    return min(word, word[::-1], swap, swap[::-1])


def decode(state):
    live, links = state
    if len(live) == 3:
        assert len(links) == 3
        return None
    adj = adjacency(max(live)+1, links)
    tips = [i for i in live if len(adj[i]) == 2]
    assert len(tips) == 2 and len(links) == 2*len(live)-3
    previous = tips[0]
    front = list(sorted(adj[previous]))
    seen = {previous, *front}
    result = ""
    while True:
        a, b = front
        assert b in adj[a]
        new, = (adj[a] & adj[b]) - {previous}
        assert new not in seen
        seen.add(new)
        if new == tips[1]:
            break
        # The next interface is the only non-boundary edge besides ab.
        stay, = [j for j in range(2) if len(adj[front[j]] & adj[new]) == 2]
        result += str(1-stay)
        previous, front[1-stay] = front[1-stay], new
    assert seen == live and len(result) == len(live)-4
    return canon(result)


def votes(word):
    if word is None:
        return Counter({"": 3}), Counter()
    up = Counter(canon(word[:i]+s+word[i:]) for i, s in enumerate(word))
    up.update(canon(s+word) for s in "01")
    up.update(canon(word+s) for s in "01")
    if not word:
        return up, Counter({None: 2})
    down = Counter(canon(word[:i]+word[i+1:]) for i in range(len(word)-1)
                   if word[i] == word[i+1])
    down.update((canon(word[1:]), canon(word[:-1])))
    return up, down


def runs(word):
    return 0 if not word else 1+sum(a != b for a, b in zip(word, word[1:]))


def score(word):
    if word is None:
        return -4
    if not word:
        return -3
    singles = (word[:2] != word[:1]*2)+(word[-2:] != word[-1:]*2)
    return 5*(runs(word)-1)-singles


def check(word):
    state = build(word)
    assert decode(state) == canon(word)
    n = len(state[0])
    observed = []
    for group in (births(state, n), deaths(state)):
        row = Counter()
        for out in group:
            live, links = out
            if triangles(links) == len(links)-len(live)+1:
                row[decode(out)] += 1
        observed.append(row)
    up, down = votes(word)
    assert (up, down) == tuple(observed), word
    b, c = sum(up.values()), sum(down.values())
    r = runs(word)
    assert b == n and b-c == (3 if word is None else r+2)
    change = sum((max(1, runs(w))-max(1, r))*k for group in observed for w, k in group.items())
    assert 0 <= change <= 2
    gain = sum((score(w)-score(word))*k for group in observed for w, k in group.items())
    assert gain >= 2, (word, gain)
    for w in up:
        assert 5*(b-c-1) >= score(w)+4
        assert b-c <= max(1, runs(w))+2
        assert max(1, runs(w)) >= max(1, r)
    return b, c, change, gain


def batch(label, words):
    counts = defaultdict(int)
    for word in words:
        b, c, change, gain = check(word)
        counts["least"] = min(gain, counts.get("least", gain))
        counts["words"] += 1
        counts["births"] += b
        counts["deaths"] += c
        counts[change] += 1
    print(label, *(counts[k] for k in ("words", "births", "deaths", 0, 1, 2, "least")), flush=True)


def main(limit):
    assert 1 <= limit <= 10
    print("length words births deaths zero one two least_gain")
    batch("triangle", [None])
    for length in range(limit+1):
        batch(length, map("".join, product("01", repeat=length)))
    if limit == 10:
        batch("larger", ["0"*40, "01"*20, "0100011110"*4])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main(int(sys.argv[1]))
