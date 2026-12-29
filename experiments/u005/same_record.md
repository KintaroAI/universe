# U-005a.24 · Can the same late record still see a local square?

## Protocol before testing

Four late returns could reflect a shortage of communication
opportunities in the [single-bit test](loop_bit.md).
At the delayed launch inspect the existing graph within
two links of the carrier. Find all incident links without
a common neighbor that belong to a simple four-cycle.
Choose one uniformly over eligible links sorted by
the other endpoint's identity, with key `(78, ID)`.
Put a fresh one there in a separate passive instrument.
This creates a valid nontrivial labeling on the same
graph. Both observers now start at the same site and
have the same waiting, transfer, handoff and broadcast
opportunities, for exactly the same changes. They differ
only in the assignment being probed. The old sign can
already have been erased. No requirement of statistical
independence of the two signs.

Use the first eligible birth after reaching 63 as above,
launch both probes at size multiple 64 and read at 256.
Keep both sets of deadlines. Report coverage over all
worlds. For the main comparison require a qualifying
local link and survival of both signs through the final
reading. Include all failures in a separate count of
successes over all worlds. Measure whether the two signs
give the same sum on at least one witness square, and
whether the old one is readable on any such square.

1. Forecast over 10% of starts eligible with both signs
   surviving. Among those expect fresh broadcast to beat
   old by over 20 percentage points, old broadcast below
   5% and fresh broadcast beating fresh selected contacts.
   Require three history standard errors for all four
   comparisons in both groups. Report if fewer than
   200 pairs qualify and withhold a pass.
2. Verify the square test against a direct walk enumeration
   with independent checks of triangle incidence at
   the root. Compare delayed measurements to the original
   instrument for identical IDs 3252–3267, then reserve
   3268–3299 for repetition. Freeze 2,048 worlds per group,
   IDs 61000–63047 and 63048–65095. No reuse of earlier
   production worlds. Use the same order and random
   streams as U-005a.23. Do not assign a result to a
   rejected pairing beyond the stated coverage statistic.

## Exact check and failure conditions

On an edge $hx$ incident to the current record $h$,
exclude any common neighbor. Check every neighbor $z$
of $x$ other than $h$ for a neighbor $y$ linked to $h$
with $y\ne x$. This lists all witnesses $h,x,z,y,h$.
The assigned one on $hx$ makes each of these odd with
all triangle sums zero. Local adjacency lists suffice.
The [program](loop_bit.cpp) also tests all choices by
walking in the opposite direction and trying every
live vertex as an intermediate. It compares the entire
candidate set and old odd-sum flags, distinguishing
matching the new one on **some** witness from matching
the entire labeling. If the old sign has been lost
there is no old sum to compare. The original output
columns must remain byte-identical with and without
the control. IDs 3252–3267 passed in .106 s with
eight CPU workers. No protocol changes.
