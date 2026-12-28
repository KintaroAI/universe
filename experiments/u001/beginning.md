# U-001f.01 · Can one site start the process?

## Protocol before the first passage test

The original edge rule has no action on an isolated site. A linked
pair can return to that same state by a merger. The [starting
conditions question](../../docs/foundations.md#2-how-much-must-exist-at-the-beginning)
therefore requires a boundary convention.

Compare the unmodified process (stuck at one) to **one extra rule**.
On a split attempt at one site, add a child linked to that site.
A merge attempt there has no available edge and does nothing.
This applies again after any later return. There is no external space,
distance or choice of orientation involved. At sizes above one use
the same transfer with sharing and uniform edge contractions.

### Size alone predicts arrival

Before testing graph geometry, ignore the internal wiring. For any
connected start the population increases or decreases by one when
above one. The next event is a split with probability $p$. Test the
two rates from the larger experiment, 80% and 95%, without adjustment.
Start from one or two sites and ask whether the population reaches
127 within **512 attempted events**. Propagate the exact size-state
recurrence to that horizon for each start and boundary. Compare against
simulation of the size walk. Count reached, stuck, still active at the
deadline, returns to one, and conditional mean arrival time.

Predict zero success for one without the extra rule. For two and the
original boundary the probability of ever reaching $K=127$ first is

$$
\frac{1-q/p}{1-(q/p)^{K-1}},\qquad q=1-p.
$$

With the new convention we expect over 99% to arrive from either start
by the deadline. From one, the first successful split should add a
geometric delay with mean $1/p$ compared with the repaired pair.
We predict equal subsequent graph distributions at arrival in the
absence of a budget cutoff. The cutoff can select different histories.

### Controls and decisions

Use 16,384 independent paths per start, rate and boundary per cohort.
IDs 0–16,383 and 16,384–32,767. Compare the first-passage histogram's
arrival fraction and conditional mean to the finite recurrence. Require
agreement within four standard errors using the predicted probabilities
and conditional variance. Use exact agreement for a deterministic
case. Track the population only in this test. Validate against the
full graph rule in U-001f.02. If the isolated rule works, count it as
an extra assumption and compare geometry after placing one marker per
site at the first visit to 127. Keep the linked pair with no extra rule
as a control for the origin claim.

Use NumPy PCG64 initialized by `SeedSequence([start, percent, repair, first])`
with repair 0 or 1. Trial IDs index columns in a batch starting at
`first`. Each step draws a vector of 16,384 integers from 0 through
99. Continue to consume a draw for every column, even after absorption,
so that the matrix of draws is fixed independently of the stopping rule.
