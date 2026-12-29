"""Equal weight per nonempty graph. Only the first incoming link counts."""
import csv
import sys
from statistics import mean, stdev


def analyze(path, first, count, power):
    with open(path) as f:
        rows = [{k: float(v) if k == "clock" else int(v) for k, v in rec.items()}
                for rec in csv.DictReader(f)]
    sizes = list(range(16, power+1, 2))
    assert [(r["id"], r["n"]) for r in rows] == [
        (i, 2**p) for i in range(first, first+count) for p in sizes]
    for j in range(0, len(rows), len(sizes)):
        group = rows[j:j+len(sizes)]
        assert len({r["targets"] for r in group}) == 1
        for r in group:
            assert 5+r["t"]-2*r["merges"] == r["n"] and r["t"] <= 8*2**power
            assert r["targets"] >= r["waiting"] >= 0 and r["clock"] >= 0
        for a, b in zip(group, group[1:]):
            assert a["waiting"] >= b["waiting"] and a["clock"] <= b["clock"]
    for p, limits in zip(sizes, [(.2, .8), None, (.01, .25)]):
        all_rows = [r for r in rows if r["n"] == 2**p]
        kept = [r for r in all_rows if r["targets"]]
        print(2**p, "empty", count-len(kept), "all targets, waiting, actions, redraws",
              *(sum(r[k] for r in all_rows) for k in ("targets", "waiting", "t", "redraws")))
        assert len(kept) >= 2
        for name, values in [
            ("waiting", [r["waiting"]/r["targets"] for r in kept]),
            ("residual", [1-(r["waiting"]+r["clock"])/r["targets"] for r in kept])]:
            m, se = mean(values), stdev(values)/len(values)**.5
            decision = ""
            if name == "residual":
                decision = "ok" if abs(m) <= 4*se else "audit"
            elif limits:
                decision = "pass" if limits[0] <= m-3*se <= m+3*se <= limits[1] else "fail"
            print(name, m, "±", se, decision)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    analyze(sys.argv[1], *map(int, sys.argv[2:]))
