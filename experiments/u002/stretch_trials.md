# U-002a.16 · A matched recovery test on natural squares

## Protocol before timing IDs

Use [the previous detector](fan_trials.md) in
unrestricted distinct growth from one. At its
first hit, consider the uncovered marked link in
both orientations. Find all choices of the
third neighbor that leave every previous square
in need of repair, as in the [two injuries](stretch.md).
Sort triples of permanent identities and select
one uniformly with stream `(89,id)`. If none
is available, skip this world, recording the
miss and the detection size. Do not search for
another hit. Report the applicable population.

Make two copies of the same state and random
streams at detection. Intervene once on each,
adding a new degree-two or degree-three site
as registered. Include that site in the size
after injury. Exclude the two interventions
from the count of natural moves. The two graphs
then follow the same sampling law. Their random
streams can diverge after the intervention. No
probability or observer choice uses the old sign.
Both arms are conditioned on a specific injury.

### Immediate and delayed outcomes

1. Require initial shortest length four and
   recompute the length five afterward. Count
   repairing votes by listing the initial
   length-five circuits and possible inverses
   at their corners. Include multiple repairs
   at the same corner if they restore different
   links. Assert the admitted count exceeds the
   external count. Record the first-step odds
   using the total number of distinct votes.
2. Follow **all** intervening changes. Stop the
   recovery timer at the first four-link reading
   on the transported sign, even if it disappears
   again later. Classify it as direct if it erases
   the inserted site and restores the original
   link. Otherwise record separately whether the
   inserted site was erased. A direct repair
   after other moves need not reverse the entire
   injury. Keep recording sign loss after repair.
3. At ages 2, 4, 16 and 64 times the injured
   size, record cumulative repair, the presence
   of any reading of length four now, any such
   reading entirely on sites born **after injury**,
   and sign survival. Use the same cap of eight
   times target on subsequent changes. Any miss
   or disagreement invalidates a run.

### Predictions before outcomes

Use two independent groups from 157000 onward.
Require 50% eligibility, at least 2,000 pairs in
each group and all post-injury crossings. Use
validation IDs 3662–3677 for verification, plus
3678–3741 for timing. Check every first-return
detection through age four on validation paths
against repeated complete searches. Check all
recorded four-link outcomes by direct walk
enumeration and all initial repair votes by
independent local contractions. Require agreement
with ordinary optimized paths. Freeze production
size from timing before running.

Use one observation per eligible world. Require
the signed mean to clear each threshold by
three paired standard errors in both groups.
Constants warrant counts, without precision
claims.

- The admitted arm has greater mean first-step
  repair probability and at least five percentage
  points more cumulative repair by age four.
- More than half of the excess repairs by age
  four are accounted for by the difference in
  direct reversals. Test the additive contrast
  of the direct difference minus half the total
  difference. Also require a positive extra
  chance of first recovery by **other** routes
  before crediting repair beyond direct reversal.
- At 64 expect the difference in cumulative
  repair still exceeds five points, but expect
  **less** sign survival in the admitted arm.
  A return to four removes the deterministic
  buffer against destruction. Test if the admitted
  arm still has a positive advantage in a reading
  of length four at the endpoint and in such a
  reading using only new sites. Require both plus
  a survival advantage before qualifying this as
  improved retained local function.
- Count losses before any repair as a hard error.
  Check a null contrast by independently swapping
  the pair at random with stream `(90,id)` for
  cumulative recovery at four. Flag a discrepancy
  above four standard errors. The damage comparison
  alone does not qualify a natural matter candidate.

## Checks and allocation

[Implementation](stretch_trials.cpp) uses the
same first-square graph and sign streams as the
[ball study](ball_trials.md) on new IDs. Sort
the eligible triples before the separate uniform
selection. Copy the graph and sampler state,
build each injury, reindex changed degrees and
verify both move counts. The simulator ledger
includes the forced subdivision once. Subtract
it out when reporting natural changes.

On the first 16 checks, 15 qualified. Optimized
and enumerated histories matched, including three
first returns by age four, none direct. Runs took
.029 and .078 s respectively. Of 64 timing
histories, 61 qualified (.09 s). Replayed those
with all checks too (2.25 s including I/O).
Both histories matched for every pair including
one direct return in each arm and a loss of
information after a return. The external degree-two
site can acquire a new neighbor and later be
erased. It has no immediate inverse at insertion.
Neither small suite saw a four-link reading
entirely on new sites.

Freeze 65,536 starts per group, 157000–222535
and 222536–288071. Keep the registered decisions
even though the point estimates for cumulative
repair on the two small suites have the opposite
sign. Use 36 OpenMP workers. Verify a positive
all-new case separately if observed.
