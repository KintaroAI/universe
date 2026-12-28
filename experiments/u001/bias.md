# U-001g.03 · Can equal split and merge proposals grow space?

## Prediction before the bound check

Keep transfer with sharing and its [exact local inverse](inverse.md).
At each attempt sample one oriented edge uniformly. With probability
$p$ split at the first end, transferring the second. Otherwise
propose to absorb the second end into the first. Reject the proposal
and do nothing when that direction cannot undo a legal split.
Never redraw within the attempt. This is one possible way to
apply a two-way graph relation. It leaves the choice of probability
measure open.

Let $r(G)$ be the fraction of eligible ordered mergers. Predict
$r(G)\le 2/3$ on every connected simple graph with at least three
sites, with equality on the triangular prism. Thus even a **fair
coin** for the two directions would give an expected gain of
at least $1/6$ site per attempt. This is a count prediction.
It says nothing yet about distance, dimension or physical time.
Check all connected labeled graphs through six sites, using direct
reverse split enumeration for every orientation. Report equality
cases and boundary exceptions. One violation defeats the bound.
