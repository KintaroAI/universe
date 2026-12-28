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

## Exact calculation and result

**A singleton cannot start the edge rule on its own.** With only the
extra action at one site, all sampled starts reached the target. Under
the original rule a linked pair had a substantial chance of collapsing
before reaching 127.

For a start at $s$, let $h_s$ be the probability of reaching $K$ before
one, with $h_1=0$ and $h_K=1$. The first step gives
$h_s=p h_{s+1}+q h_{s-1}$. Successive differences therefore form
a geometric sequence with ratio $q/p$. Summing and applying both
boundary values gives the stated $h_2$. With the extra action enabled,
any 126 consecutive split attempts guarantee arrival from below 127,
so the probability of never arriving is zero for either positive rate.
At size one the first split produces exactly the two-site initial graph.
Discard its geometric waiting time and couple all later draws to the
repaired pair to obtain identical subsequent histories in distribution.

For the finite deadline [the calculation](beginning.py) propagates
integer mass in units of $100^{-t}$, accumulating first hits and
their first two time moments. It agrees with direct enumeration of
[short histories](test_beginning.py). At 80% the probability of
missing the deadline from a repaired singleton is about
$4.06\times10^{-21}$. At 95% it is about $1.66\times10^{-114}$.

| Start | Split | Rule at one | Confirmation reached / 16,384 | Stuck | Predicted time given arrival | Measured |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| One | 80% | Stuck | 0 | 16,384 | — | — |
| One | 95% | Stuck | 0 | 16,384 | — | — |
| Pair | 80% | Stuck | 12,364 | 4,020 | 207.222 | 207.002 |
| Pair | 95% | Stuck | 15,534 | 850 | 138.765 | 138.712 |
| One | 80% | Split allowed | 16,384 | 0 | 209.444 | 209.375 |
| Pair | 80% | Split allowed | 16,384 | 0 | 208.194 | 208.124 |
| One | 95% | Split allowed | 16,384 | 0 | 139.938 | 139.918 |
| Pair | 95% | Split allowed | 16,384 | 0 | 138.886 | 138.895 |

No run remained active at the deadline. All arrival fractions and
conditional times met the test in both cohorts, with maximum absolute
standardized discrepancies 1.43 and 1.37. In confirmation, 4,106
of the one-site runs at 80% and 937 at 95% returned to one at least
once after leaving. The extra assumption matters beyond the first
event. This test says nothing yet about geometry.

### Reproduction

Python 3.12.3, NumPy 2.4.2, CPU. The first-hit histograms and aggregate
counts are under `experiments/U-001f.01/`. Arrival zero in a histogram
means no hit. The code was frozen at `99966db` before confirmation.

~~~bash
set -euo pipefail
mountpoint -q /data
out=/data/universe/experiments/U-001f.01
mkdir -p "$out"
python3 -m unittest discover -s experiments/u001
python3 experiments/u001/beginning.py 0 "$out"
python3 experiments/u001/beginning.py 16384 "$out"
~~~
