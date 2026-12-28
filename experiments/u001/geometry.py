"""U-001 pilot. Compare growth of a tree with separation of its original sites."""

from collections import Counter
from math import comb, sqrt
from random import Random
from statistics import mean, stdev

INITIAL_NODES = 63
EVENTS = 60  # Even if every event is a merge, at least one edge remains.
TRIALS = 1024


def mean_distance(parent, markers):
    """Count the edges separating each pair of markers, including coincident pairs."""
    below = Counter()
    for node in markers:
        while node in parent:
            below[node] += 1
            node = parent[node]
    # Each edge separates the markers below it from all the others.
    pairs = sum(k * (len(markers) - k) for k in below.values())
    return pairs / comb(len(markers), 2)


def simulate(events, seed, rule):
    """Return final node count and mean distance relative to the initial tree."""
    if rule not in ("leaf", "insert"):
        raise ValueError(f"Unknown split rule: {rule}")
    rng = Random(seed)
    # A complete binary tree. The root only orients the edges for bookkeeping.
    parent = {i: (i - 1) // 2 for i in range(1, INITIAL_NODES)}
    markers = list(range(INITIAL_NODES))
    initial = mean_distance(parent, markers)
    for new, split in enumerate(events, start=INITIAL_NODES):
        if split and rule == "leaf":
            parent[new] = rng.choice([0, *parent])
            continue

        # Each non-root node identifies exactly one edge.
        child = rng.choice(list(parent))
        if split:
            parent[new], parent[child] = parent[child], new
        else:
            survivor = parent.pop(child)
            for node, neighbor in parent.items():
                if neighbor == child:
                    parent[node] = survivor
            markers = [survivor if m == child else m for m in markers]

    return len(parent) + 1, mean_distance(parent, markers) / initial


def expected_ratio(events, rule):
    """Analytical prediction for the mean distance ratio given the event types."""
    edges = INITIAL_NODES - 1
    ratio = 1.0
    for split in events:
        if not split:
            ratio *= 1 - 1 / edges
        elif rule == "insert":
            ratio *= 1 + 1 / edges
        edges += 1 if split else -1
    return ratio


def main():
    print("p(split)  rule    mean nodes  mean D/D0  std error  prediction")
    for probability in (0.5, 0.6, 1.0):
        schedules = []
        for trial in range(TRIALS):
            rng = Random(2 * trial)
            schedules.append([rng.random() < probability for _ in range(EVENTS)])

        for rule in ("leaf", "insert"):
            counts, ratios, predictions = [], [], []
            for trial, events in enumerate(schedules):
                nodes, ratio = simulate(events, 2 * trial + 1, rule)
                assert nodes == INITIAL_NODES + 2 * sum(events) - EVENTS
                if rule == "leaf":
                    assert ratio <= 1
                counts.append(nodes)
                ratios.append(ratio)
                predictions.append(expected_ratio(events, rule))

            error = stdev(ratios) / sqrt(TRIALS)
            print(
                f"{probability:8.1f}  {rule:6}  {mean(counts):10.3f}  "
                f"{mean(ratios):9.4f}  {error:9.4f}  {mean(predictions):10.4f}"
            )


if __name__ == "__main__":
    main()
