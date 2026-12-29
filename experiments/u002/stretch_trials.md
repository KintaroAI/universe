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

## Results

**A quicker recovery often vanished again.**
More immediate opportunities to repair the
square did increase first returns by age four,
though both cohorts missed the five-point target.
There was a measurable decrease in survival of
the old sign with the added link. All losses
followed at least one return to four, as required.
Neither intervention sustained reliable local
access. These results concern a specific
perturbation. The sign is passive throughout.

| Group and arm | Eligible pairs | Ever by 2 | Ever by 4 | At 4 | Ever by 16 | Ever by 64 | At 64 | New at 64 | Sign lost by 64 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 157000 external | 61,793 | 3,071 | 3,812 | 964 | 4,079 | 4,094 | 19 | 1 | 132 |
| 157000 admitted | 61,793 | 5,947 | 6,756 | 1,355 | 6,971 | 6,973 | 10 | 1 | 268 |
| 222536 external | 61,944 | 3,168 | 3,949 | 1,010 | 4,204 | 4,218 | 22 | 1 | 144 |
| 222536 admitted | 61,944 | 5,905 | 6,738 | 1,338 | 6,937 | 6,944 | 13 | 2 | 255 |

Each group had 65,536 starts. Eligibility was
94.29% and 94.52% to two decimal places. The
remaining 3,743 and 3,592 worlds offered no
qualifying third site at the first detection.
No later changes were inspected in those worlds.
There were no missed crossings. “Ever” includes
transient returns and subsequent sign losses.
“At” means a surviving sign with a four-link
reading at that crossing. “New” further requires
one such circuit entirely on sites born after
the injury.

### Registered comparisons

Differences below are admitted minus external
in percentage points, ± one paired standard error.
All immediate counts passed. Mean initial
repairing vote counts went from 1.586 to 3.594
and from 1.587 to 3.597. Mean total votes went
from 801.80 to 813.03 and 801.96 to 813.17.
There were no per-change reversals among these
eligible pairs. The [seven-site reversal](stretch.md#reserved-results)
was found by a separate search over starting
graphs.

| Difference | 157000 | 222536 | Decision |
| --- | ---: | ---: | --- |
| Initial probability | +.2447 ± .0004 | +.2448 ± .0004 | Positive |
| Ever by 4 | +4.764 ± .158 | +4.502 ± .158 | Below required evidence for +5 |
| Direct by 4 | +2.228 ± .067 | +2.089 ± .066 | Positive |
| Direct less half total by 4 | −.154 ± .081 | −.162 ± .081 | Majority unsupported |
| All other first returns by 4 | +2.536 ± .146 | +2.413 ± .146 | Positive |
| Ever by 64 | +4.659 ± .161 | +4.401 ± .161 | Below required evidence for +5 |
| Sign survival at 64 | −.220 ± .032 | −.179 ± .032 | Reduction supported |
| Current four at 64 | −.0146 ± .0087 | −.0145 ± .0093 | Inconclusive |
| Entirely new four at 64 | .0000 ± .0023 | +.0016 ± .0028 | Inconclusive |
| Randomly swapped by 4 | +.113 ± .159 | +.063 ± .159 | No flag |

The excess of direct reversals accounts for about
47% and 46% of the excess repairs at four. The
remaining excess includes erasing the inserted
site but restoring a *different* link. In the
first group, admitted / external counts of direct,
same site with another link, and another erased
site were 1,578 / 201, 926 / 161 and 4,252 /
3,450. In the second they were 1,503 / 209,
974 / 207 and 4,261 / 3,533. Aggregating all
non-direct routes was the registered comparison.
Additional control of these subtypes would be
needed to attribute the effect to a specific
repair mechanism.

[Separate slow checks](replay_stretch.py) reproduced
all 46 and 58 pairs that had a reading entirely
on new sites at any crossing or a reading of length
four at the last crossing. The five successes with
new sites at age 64 were 197049, 254152 and 264368
in the admitted arm and 209928 and 280656 in the
external arm. These rare examples rule out a
deterministic prohibition. They give no positive
evidence of improved turnover.

### Reproduction

Frozen code `6e2c4d4`. g++-12 and Python 3.12.3.
Graph changes and path tests are integer operations.
[Paired analysis](analyze_stretch_trials.py)
uses double precision. NAS `experiments/U-002a.16/`.
CPU cohorts took 21.27 and 20.08 s plus 5.10
and 4.86 s for analyses. Count the common prefix
once and each continuation once. There were
577,149,483 and 578,546,454 natural changes,
including 29,343,425 and 29,413,028 erasures.
Extra redraws were 187,751,681 and 188,181,492.
There were also 123,586 and 123,888 forced changes.
From `experiments/u002` run

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-002a.16
b=$w/bin; v=$w/validation
mkdir -p "$b" "$v"
g++-12 -std=c++17 -Wall -Wextra -O3 -fopenmp -Werror stretch_trials.cpp -o "$b/stretch_trials"
time OMP_NUM_THREADS=8 "$b/stretch_trials" 3662 3678 validate >"$v/checked.csv"
time OMP_NUM_THREADS=8 "$b/stretch_trials" 3662 3678 run >"$v/fast.csv"
cmp "$v/checked.csv" "$v/fast.csv"
time OMP_NUM_THREADS=8 "$b/stretch_trials" 3678 3742 run >"$v/timing.csv"
OMP_NUM_THREADS=8 "$b/stretch_trials" 3678 3742 validate >"$v/check-timing.csv"
cmp "$v/timing.csv" "$v/check-timing.csv"
for first in 157000 222536; do
    date -u
    time OMP_NUM_THREADS=36 "$b/stretch_trials" "$first" "$((first+65536))" run >"$w/$first.csv"
    time python3 analyze_stretch_trials.py "$w/$first.csv" "$first" 65536 >"$w/$first.txt"
    date -u
done
OMP_NUM_THREADS=1 python3 replay_stretch.py "$w"
~~~
