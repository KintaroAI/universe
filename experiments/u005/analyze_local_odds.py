"""First local responses. No pooling between independent cohorts."""
import csv
from math import sqrt
import sys


def analyze(path, first, count):
    with open(path) as f:
        rows = [{k: int(x) for k, x in r.items()} for r in csv.DictReader(f)]
    assert [(r["id"], r["arm"]) for r in rows] == [
        (i, arm) for i in range(first, first+count) for arm in (0, 1)]
    for r in rows:
        assert 1+r["t"]-2*r["merges"] == r["n"] == 16384 and r["t"] <= 8*16384
        assert 126 <= r["start"] <= r["t"]
        assert r["erased"] == -1 or r["start"] < r["erased"] <= r["t"]
        for k in ["blind", "degree", "birth"]:
            b, t = r[k], r[k+"_t"]
            assert b in (-1, 0, 1)
            if b < 0:
                assert t == -1 and r[k+"_false"] == 0
                continue
            assert r["options"] and r["start"] < t <= r["t"]
            assert r["erased"] == -1 or r["erased"] > t
            assert 0 <= r[k+"_false"] <= (k == "blind")
            if k != "blind":
                assert 0 < r["blind_t"] <= r["birth_t"] <= t
        if r["blind"] >= 0 and r["blind_false"] == 0:
            assert r["blind"] == r["birth"] and r["blind_t"] == r["birth_t"]
    for arm, p in [(0, 2/3), (1, .5)]:
        group = rows[arm::2]
        print("arm", arm, "empty", sum(not r["options"] for r in group),
              "actions/redraws", *(sum(r[k] for r in group) for k in ("t", "redraws")))
        for key in ["birth", "degree", "blind"]:
            censored = [r for r in group if r[key] < 0]
            erased = sum(r["erased"] >= 0 for r in censored)
            n = len(group)-len(censored)
            yes = sum(r[key] == 1 for r in group)
            false = sum(r[key+"_false"] for r in group)
            print(key, yes, "of", n, "censored / erased", len(censored), erased,
                  "false common / all", sum(r[key] == 1 and r[key+"_false"] for r in group), false)
            if not n:
                print("insufficient responses")
                continue
            q = .5 if arm == 0 else 2/3
            se = sqrt(p*(1-p)/n)
            own = (yes/n-p)/se
            alternative = (yes/n-q)/sqrt(q*(1-q)/n)
            passed = n >= 256 and abs(own) <= 4 < abs(alternative)
            print("fraction", round(yes/n, 6), "null SE", round(se, 6),
                  "z", round(own, 4), round(alternative, 4),
                  "diagnostic" if key == "blind" else "pass" if passed else "fail")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    analyze(sys.argv[1], *map(int, sys.argv[2:]))
