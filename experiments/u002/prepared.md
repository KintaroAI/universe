# U-002b.03 · Does protection require a prepared polygon?

## Protocol before histories

Run [the local restriction](face_rule.md) from initialization.
Keep the 32 uniformly drawn triangles at the first crossing
of 1,024 sites and both of the [family detectors](family_trials.md).
Compare a singleton to a bare triangle, testing distinctly
different components. No external damage in this comparison.
Continue to 4,096, 16,384 and 65,536 sites. The simulation
counter is the cost of reaching a size. No calibrated clock
has yet been demonstrated on a protected edge.

### Predictions

- In both arms require agreement with $T=m-n+1$ at every
  crossing. Every proposed recovery in this component should
  satisfy the additional restriction. For the polygon all
  families must survive at every crossing. A single
  disagreement stops interpretation.
- From a singleton expect that by 65,536 at least half the
  initial families are still present and more than a tenth
  have achieved full turnover at some time. Require each
  margin to exceed three graph standard errors. Expect that
  the fraction **currently** represented by a fully replaced
  member exceeds 10% by that same margin. The 10% benchmark
  is a decision threshold carried over from U-002a.06.
  The estimand gives a family credit even if different
  branches made different substitutions. At least one
  descendant must satisfy all conditions on its own.
- Does protection reduce to selecting a parent? Compare
  a single marked triangle with the whole family. Predict
  lower single-track survival at the last crossing by three
  graph errors in each arm. Expect **some** failure of full
  replacement even in the protected polygon, at least 10%
  of families with the same error margin.
- Use IDs 3078–3085 for cost and controls. Before opening
  either production cohort compare the direct and indexed
  trackers in each arm. Use the same cap of $8h$ through
  $h=65{,}536$ including initialization. If a validation
  run misses, preserve that failure and add a second
  budget before production. Freeze the sample count based
  on cost. A production miss withholds a joint pass on
  that cohort. Retain all outputs and report incomplete
  coverage. No equivalence with physical matter follows
  without an independent recovery test.

## Cost failure and second budget

All eight excluded validation runs in each arm missed
65,536 sites by 524,288 changes. The singleton runs
reached 18,925–37,525 sites at the cutoff. No polygon
even reached 16,384. The [original rejection implementation](face.hpp)
took 17.45 and 20.02 s per group of eight with four
workers. Indexed and direct trackers agreed through 4,096.
The finite hitting theorem offers only a quadratic budget.

Keep those failures. To reach the same population, switch
to a faster proposal distribution with the **same exact
votes**. Use one ticket per link for a single common choice,
one per oriented link for possible erasure and the usual
sharing choices on uncovered links. Thin duplicate erasures
and the pair as before. Choose the acting parent fairly on a
common birth. Verify proposal multiplicities against complete
counts and the restricted vote census. Recheck direct tracking.
Allow 256 times 65,536 changes in the singleton arm and
1,024 times 65,536 in the polygon arm. These are computational
ceilings. Do not count either as a guarantee of arrival.
Use separate IDs 3086–3089 for timing and correctness. Record
all misses. Freeze the sample size after timing. Reuse these
same caps for both production cohorts.

## Frozen allocation

The [fast proposal census](test_fast_face.cpp) agreed on
628,523 birth votes and 301,209 death votes, covering
202,246 units of raw uncovered weight. The [optimized
sampler](fast_face.hpp) uses graph keys `(71, ID, 0/4/8)`
and retains the distinct tie stream `(60, ID, 16)`.
The detector key is unchanged. Reference inspection and
indexed records matched on the four new validation IDs
through 4,096. At the second caps all four arrived in
both arms, in 9.97 and 63.10 seconds for singleton and
polygon with four simultaneous workers. Polygon histories
used about six times as many changes.

Use 256 singleton histories per cohort, IDs 30000–30255
and 30256–30511. Use 64 polygon histories per cohort,
IDs 31000–31063 and 31064–31127. Require at least 95%
of each cohort to supply samples and use the graph-level
statistics and checks of U-002a.06. These comparisons use
different sets of histories. Keep the original tests despite
small turnover fractions on the timing IDs. No threshold
changes or extra histories after a miss.
