"""Check shortest-path layers against an independent list of every geodesic."""
import itertools
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "u001"))
from check_drift import distances, predict


def main(program):
    inputs, expected = [], []
    graphs = pairs = 0
    for n in range(2, 6):
        vertices = range(n)
        links = list(itertools.combinations(vertices, 2))
        for m in range(n-1, len(links)+1):
            for chosen in itertools.combinations(links, m):
                edges = set(chosen)
                d = distances(vertices, edges)
                if d is None:
                    continue
                inputs.append(f"{n} {m}\n" + "".join(f"{a} {b}\n" for a, b in chosen))
                graphs += 1
                total = [0, 0, 0]
                for a, b in links:
                    t = predict(vertices, edges, a, b, d[a][b])
                    values = (d[a][b], -t["merge"], t["both"])
                    expected.append(values)
                    pairs += 1
                    for j, v in enumerate(values):
                        total[j] += (2 if a == 0 else 1) * v
                expected.append(total)
    actual = subprocess.check_output([program], input="".join(inputs), text=True).splitlines()
    assert len(actual) == len(expected)
    for line, (d, m, s) in zip(actual, expected):
        a, b, c = line.split()
        if int(a) != d or int(b) != m or abs(float(c)-float(s)) > 1e-12:
            raise AssertionError((line, d, m, s))
    print(f"{graphs} connected graphs, {pairs} pairs, {graphs} repeated-marker sums passed")


if __name__ == "__main__":
    main(sys.argv[1])
