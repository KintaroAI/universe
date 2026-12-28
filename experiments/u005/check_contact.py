"""Test the primitive contact-clock probabilities on actual small-graph rewrites."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_rewrites import distances, edge, split, merge


def check(n, edges):
    m = len(edges)
    contacts = [(v, x) for a,b in edges for v,x in [(a,b), (b,a)]]
    a_split = dict.fromkeys(contacts, 0)
    a_merge = dict.fromkeys(contacts, 0)
    b_split = dict.fromkeys(range(n), 0)
    for u,v in edges:
        reduced = merge(edges, u, v)
        for s,t in contacts:
            after = edge(u if s==v else s, u if t==v else t)
            a_merge[s,t] += int(after not in reduced)
    for v,x in contacts:
        choices = [w for w in range(n) if w!=x and edge(v,w) in edges] or [None]
        prob = Fraction(1, 2*m*len(choices))
        for y in choices:
            actions = {x:"transfer"}
            if y is not None:
                actions[y] = "share"
            expanded = split(edges, v, n, actions)
            for s,t in contacts:
                if edge(s,t) not in expanded:
                    a_split[s,t] += prob
            b_split[v] += prob
    for s,t in contacts:
        k = sum(s in e for e in edges)
        if a_split[s,t]!=Fraction(1,m) or a_merge[s,t]!=1 or b_split[s]!=Fraction(k, 2*m):
            raise AssertionError((edges, s,t, a_split[s,t], a_merge[s,t], b_split[s]))
    return len(contacts)


def main():
    graphs = clocks = 0
    for n in range(2,6):
        possible = list(combinations(range(n), 2))
        for m in range(n-1, len(possible)+1):
            for subset in combinations(possible, m):
                edges = set(subset)
                if distances(range(n), edges) is not None:
                    graphs += 1
                    clocks += check(n, edges)
    print(graphs, "graphs", clocks, "oriented contacts checked")


if __name__ == "__main__":
    main()
