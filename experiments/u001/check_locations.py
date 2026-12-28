"""Check the C++ layer calculation against actual moves and explicit path sets."""
from collections import Counter
from itertools import combinations
from math import factorial
import subprocess
import sys

from check_inverse_drift import adjacency, edge, graphs, observe, routes


def main(binary):
    cases, expected = [], []
    single = 0
    for n in range(2, 6):
        for links in graphs(n):
            cases.append(f"{n} {len(links)}\n"+"".join(f"{x} {y}\n" for x, y in sorted(links)))
            adj = adjacency(n, links)
            unit = factorial(max(map(len, adj))-1)
            _, legal, gain, loss, *_ = observe(n, links, unit)
            weights = Counter(edge(u, v) for u, v in legal)
            total = [0]*6
            for pair in combinations(range(n), 2):
                paths = routes(adj, *pair)
                sets = [{edge(u, v) for u, v in zip(p, p[1:])} for p in paths]
                values = (len(paths[0])-1, len(set.union(*sets)), gain[pair]/(2*unit),
                          loss[pair]/unit, sum(weights[e] for e in set.intersection(*sets)),
                          int(loss[pair] > gain[pair]))
                expected.append((*values, len(legal)))
                for j, x in enumerate(values):
                    total[j] += x*(2 if pair[0] == 0 else 1)
                single += 1
            expected.append((*total, len(legal)))
    result = subprocess.check_output([binary, "inverse"], input="".join(cases), text=True).splitlines()
    assert len(expected) == len(result)
    for truth, line in zip(expected, result):
        measured = list(map(float, line.split()))
        assert len(measured) == len(truth)
        assert max(abs(x-y) for x, y in zip(measured, truth)) < 1e-12, (truth, line)
    print(single, "pairs and", len(cases), "sums including a repeated marker matched")


if __name__ == "__main__":
    main(sys.argv[1])
