# U-005a.25 · Matching readout opportunity and length

## Protocol after the overlap study and before histories

The [survey](return_length.md#measured-overlap) found
a distinct match in only 4% of worlds at delay 64.
Cover delays 4, 16 and 64 on the same streams. Check
whether the old deficit persists on these matched
subsets. Do not extend the results to sites with no
equal-length match.

At launch choose uniformly among uncovered incident
fresh links with finite return length equal to the old
length $L$ and **inequivalent** to the old sign. Sort
by opposite endpoint ID. Use `(80, ID, delay)`.
Each world contributes at most one comparison per
launch multiple. Reset all probe flags. Start both
probes from the same carrier and use identical handoff
choices. For a control, on validation histories also
follow an equivalent sign if present. Check that it
gives the same outcomes and is lost at the same event.
Compare an additional label, the sum modulo two of old
and fresh. All instruments are passive. The graph
search and matching procedure are external diagnostics.

### Windows

Each pair shares three deadlines.

1. The first quadrupling after the launch.
2. The fourth local interaction of the carried record
   since launch. Count a change in its immediate list
   of neighbors or an erasure requiring handoff. This
   includes being a shared site and receiving a restored
   link. This clock has an activity-dependent rate.
3. The first tick of the [one-vote calibrated watch](distinct_contact.md).
   Before each change nominate the smallest-ID current
   neighbor and the second smallest as the extra neighbor
   or a blank when the first is alone. Count only a
   subdivision of the nominated link joining the nominated
   extra site or using that blank. This is a diagnostic
   tie rule. Nothing depends on a microscopic duration.

Continue each matched pair to eight times launch size,
record all missing readings separately and never replace
a lost pair. For the first two comparisons include pairs
with both assignments intact at the respective deadline
and the reading present. Also report a denominator
including all matches with missing and lost as failures.
The third comparison tests coverage at the calibrated
reading and is descriptive. Keep mean interaction counts
and receipt by arm. A receipt is a nonzero parity
difference at the same carrier by the deadline.

### Predictions

- In each group and at each delay require at least 800
  distinct matches, 500 intact measured pairs at each
  of the first two deadlines and at least 90% of the
  matched lengths above four at delay 64. Require
  every size crossing and every exact control.
- Test the conjecture that **length alone suffices to
  within five percentage points** on the broadcast
  response in both primary windows at all three delays.
  Let $p$ be the paired mean of fresh minus old indicators.
  Require $|p|+3\,\mathrm{SE}<.05$. Call a clear miss
  only if $|p|-3\,\mathrm{SE}>.05$. Everything between
  is inconclusive. This is an absolute tolerance,
  chosen before outcome data. A pass where almost no
  messages return says little about relative rates.
  Keep observations from the selected relay as controls.
- Check the subset with equal numbers of shortest routes
  at delay four with the same equivalence margin and at
  least 500 pairs. Predict more frequent receipt on the
  assignment with **more** shortest walks, for unequal
  counts at delay four and size quadrupling. Require the
  paired difference to exceed three errors. Inspect
  agreement as a function of shared shortest walks.
  Report rather than pool other delays.
- Validate and time on IDs 3396–3459. Reserve 3460–3587
  for a second control set. Production groups are
  70000–102767 and 102768–135535, 32,768 independent
  histories per group. Detect the first opportunity
  after 63 as before. At each size allow up to eight
  times that target in changes since placement. Graph
  keys and the 512-change detection cap are unchanged.
  If validation makes the run unaffordable record that
  before inspecting any production results.

### Checks before the reserved histories

[The driver](paired_returns.cpp) copies each matched
history at launch and advances the copy through the
eightfold cap. This leaves one main trajectory shared
by all three delays and avoids altering any draws.
For every individual signal the selected response
implies broadcast response. As long as both signs
survive, so does their sum. For either relay, exactly
one response among the three is impossible. A pair
of returning routes witnessing one of the signs also
witnesses one of the others, by addition modulo two.
The same reasoning applies to survival equations.
Each copied probe uses the old route rule, with no
flags retained from before the launch.

Let $A$ and $B$ be the sets of shortest odd walks when
the finite lengths agree. For their summed assignment
the shortest odd length $D$ is at least $L$ because
every shorter walk was even on both. If $D>L$, the
two sets coincide. Otherwise the number of shortest
walks for the sum is $|A|+|B|-2|A\cap B|$ since only
walks in exactly one set contribute. This count uses
oriented walks. Opposite directions come in pairs.
Thus the overlap is known without listing paths.

ID groups in the validation range are small timing
checks only. The first 64 cases took .285 s on eight
workers with controls, .199 s on four without.
Output files matched exactly. Validate every election
of the two nominated neighbors against sorting the
entire current list. Independently check changed
neighbors and handoff, one-vote clock hits and all
equivalent label controls through the entire window.
The [analysis](analyze_paired_returns.py) reports
paired standard errors across independent histories.
The descriptive three-error rule does not produce
a simultaneous confidence guarantee or resolve very
small differences near zero. Retain raw counts.

## Results

**The gap became much smaller on equal-length pairs,
but length alone did not pass the entire test.** At
delay four and the next quadrupling the fresh advantage
was 4.38 ± .46 and 4.40 ± .46 percentage points.
In both cases the three-error interval crossed the
five-point margin. The fourth-interaction test at that
delay was also inconclusive in the first cohort. Equal
length and equal shortest walk count passed the margin
in both groups. Among unequal counts, whichever sign
had more shortest walks won more often. At the largest
delay few records qualified, and few probes reached
the source. No result here establishes exact equality
or an intrinsic effect of age.

### Coverage

The 128 withheld validation histories passed with
controls on and off, .278 and .202 s. All production
crossings completed. Each row starts with 32,768
independent worlds. Each delay reuses the underlying
worlds, so rows are not independent of one another.
Equivalent and distinct candidates can coexist at
one root. Long denotes a distinct match above four.

| First ID | Delay | Live old | Equivalent | Distinct matches | Long |
| --- | ---: | ---: | ---: | ---: | ---: |
| 70000 | 4 | 30,989 | 11,860 | 8,530 | 6,132 |
| 70000 | 16 | 30,898 | 4,221 | 4,038 | 3,853 |
| 70000 | 64 | 30,892 | 1,384 | 1,305 | 1,290 |
| 102768 | 4 | 31,013 | 11,955 | 8,473 | 6,062 |
| 102768 | 16 | 30,924 | 4,283 | 3,894 | 3,683 |
| 102768 | 64 | 30,915 | 1,367 | 1,268 | 1,260 |

At delay 64 in confirmation, only 3.87% of starts
had a distinct match. The [previous 47.74-point
difference](same_record.md) used a different population
with a fresh square. The new result cannot assign the
entire reduction to equalizing length.

### Primary windows

Values for E (selected) and B (broadcast) are counts
for old then fresh among intact pairs. Reached counts
the deadline even if an assignment was lost. The last
two columns give the paired broadcast advantage of
fresh in percentage points with one history standard
error, then the two broadcast counts including all
matches with individual loss or missing deadline as
failure. Use the distinct matches above as denominators
for the latter. Unreported deadlines are the difference
between that denominator and reached.

| First ID | Delay | Window | Reached | Intact | E | B | Fresh advantage | All matches B |
| --- | ---: | --- | ---: | ---: | --- | --- | ---: | --- |
| 70000 | 4 | Size | 8,530 | 8,427 | 118 / 169 | 2,026 / 2,395 | 4.38 ± .46 | 2,046 / 2,401 |
| 70000 | 4 | Local | 7,750 | 7,663 | 57 / 65 | 1,107 / 1,419 | 4.07 ± .39 | 1,113 / 1,424 |
| 70000 | 16 | Size | 4,038 | 4,033 | 18 / 17 | 389 / 486 | 2.41 ± .44 | 389 / 487 |
| 70000 | 16 | Local | 3,753 | 3,751 | 5 / 5 | 130 / 172 | 1.12 ± .27 | 130 / 172 |
| 70000 | 64 | Size | 1,305 | 1,305 | 3 / 2 | 54 / 66 | .92 ± .47 | 54 / 66 |
| 70000 | 64 | Local | 1,214 | 1,214 | 0 / 0 | 7 / 8 | .08 ± .18 | 7 / 8 |
| 102768 | 4 | Size | 8,473 | 8,383 | 149 / 182 | 2,131 / 2,500 | 4.40 ± .46 | 2,148 / 2,510 |
| 102768 | 4 | Local | 7,702 | 7,633 | 67 / 69 | 1,176 / 1,370 | 2.54 ± .39 | 1,184 / 1,373 |
| 102768 | 16 | Size | 3,894 | 3,884 | 21 / 21 | 393 / 470 | 1.98 ± .47 | 396 / 471 |
| 102768 | 16 | Local | 3,631 | 3,623 | 3 / 3 | 154 / 173 | .52 ± .30 | 154 / 174 |
| 102768 | 64 | Size | 1,268 | 1,267 | 1 / 1 | 34 / 47 | 1.03 ± .41 | 34 / 47 |
| 102768 | 64 | Local | 1,197 | 1,196 | 0 / 0 | 4 / 10 | .50 ± .20 | 4 / 10 |

The mean numbers of local interactions at the size
deadline in confirmation were 6.47, 8.32 and 9.56.
At the fourth local interaction the comparison has
exactly four by construction. The extra calibrated
deadline had very low coverage. In confirmation the
one-vote watch responded in 1,338, 576 and 182 pairs
before the cap. Among the 1,324, 574 and 182 intact
pairs, old and new broadcast counts were 325 / 371,
60 / 68 and 6 / 7. In development there were 1,311,
624 and 201 responses, yielding 298 / 347, 60 / 85
and 9 / 15 on 1,297, 624 and 201 intact pairs. The
separate clock can tick indefinitely and still be
unhelpful by a fixed growth deadline.

### Multiple shortest walks

At delay four with equal counts, size-window differences
were 2.30 ± .64 and 2.13 ± .62 points on 4,051 and
4,076 pairs. The fourth-interaction differences were
3.24 ± .57 and 1.44 ± .55 on 3,639 and 3,673 pairs.
All four comparisons passed. The size-window contrasts
for having more shortest walks were **7.72 ± .65 and
8.68 ± .66 points** among 4,376 and 4,307 pairs.
Both cleared three errors. The extra routes may share
links and are not independent trials.

Even identical sets of shortest walks do not fix
individual outcomes. At delay four, broadcast disagreed
by the size deadline in 224 / 2,461 development cases
and 178 / 2,449 confirmation cases with identical
shortest sets. With no shortest walk shared, disagreement
was 791 / 2,677 and 814 / 2,659. Longer walks and
ordering matter.

### Reproduction

Code `6919f2e`, g++-12, integer graph changes and
Python 3.12.3 float64 analysis. The two groups ran
concurrently in 12.75 and 12.43 s. Counting the main
history once and each matched continuation once, the
groups used 244,143,550 and 241,563,166 changes including
12,370,431 and 12,243,449 erasures and 79,183,949 and
78,337,039 internal redraws. Some continuation prefixes
replicate draws on the main history. NAS
`experiments/U-005a.25/`. From `experiments/u005` run

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-005a.25
mkdir -p "$w"/{bin,validation}
g++-12 -std=c++17 -Wall -Wextra -O3 -fopenmp -Werror paired_returns.cpp -o "$w/bin/paired_returns"
for first in 3396 3460; do
  end=3588
  if [ "$first" = 3396 ]; then end=3460; fi
  OMP_NUM_THREADS=16 "$w/bin/paired_returns" "$first" "$end" check > "$w/validation/$first-check.csv"
  OMP_NUM_THREADS=8 "$w/bin/paired_returns" "$first" "$end" > "$w/validation/$first.csv"
  cmp "$w/validation/$first-check.csv" "$w/validation/$first.csv"
done
for first in 70000 102768; do
  time OMP_NUM_THREADS=42 "$w/bin/paired_returns" "$first" "$((first+32768))" > "$w/$first.csv"
  python3 analyze_paired_returns.py "$w/$first.csv" "$first" 32768
done
~~~
