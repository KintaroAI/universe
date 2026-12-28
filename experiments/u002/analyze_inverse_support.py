"""Re-use the paired estimator and enforce ledgers for U-002a.04."""
import sys
from pathlib import Path

import numpy as np

from analyze_tracks import compare


def analyze(prefix, first, count):
    records = np.genfromtxt(str(prefix)+"-counts.csv", delimiter=",", names=True,
                            dtype=np.int64, ndmin=1)
    assert np.array_equal(records["id"], np.arange(first, first+count))
    sizes = records["pairs"]
    assert np.all((sizes > 0) & (sizes <= 32))
    data = np.genfromtxt(prefix.with_suffix(".csv"), delimiter=",", names=True, dtype=int)
    assert np.all((data["d0"] >= 4) & (data["d1"] >= 4))
    assert np.array_equal(np.bincount(data["id"]-first), 2*sizes)
    for name, accepted, net in [("prefix", "accepted", 8191),
                                ("damage", "damage_accepted", 3*8192-2*sizes),
                                ("natural", "natural_accepted", 63*8192)]:
        changes = records[accepted]
        assert np.all((changes >= net) & (changes <= records[name]) & ((changes-net)%2 == 0))
    assert np.all(records["prefix"]+records["damage"] <= 8*4*8192)
    assert np.all(records["prefix"]+records["natural"] <= 8*64*8192)
    print("attempts/accepted including common prefix once",
          sum(records[k].sum() for k in ("prefix", "damage", "natural")),
          sum(records[k].sum() for k in ("accepted", "damage_accepted", "natural_accepted")))
    compare(prefix.with_suffix(".csv"), first, count)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    analyze(Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
