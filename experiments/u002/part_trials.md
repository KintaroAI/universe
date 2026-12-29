# U-002a.09 · A graph-only census of local witnesses

## Protocol before growth

The [part tests](parts.md) can detect every unfilled
circuit from pure growth. A seven-site counterexample
is accessible with erasures. Determine which behavior
is typical on the unrestricted distinct graph starting
from one. Use adjacency only. No chosen link, signs,
observer records, old-loop detector, feedback or change
to the graph rule.

At 256, 1,024, 4,096 and 16,384 sites, compute

- The rank $b$ of unfilled circuits, rank from all
  part tests, rank from all uncovered links, maximum
  excess over the two local tests and fraction of
  graphs with a miss. Compute the three ranks from
  the snapshot itself. A bare link cannot detect a
  bridge. Use rank, not just the number of links.
- Fraction of sites witnessing some circuit of length
  four through two **different** parts of their own
  neighborhood. Repeat with a cap of eight. Compare
  with requiring at least one of the two incident
  links to have no triangle, and with merely having
  at least two parts. Report fractions over all sites.
- Check all calculations through 256 by comparing with
  the previous binary observer in a tree gauge, all
  incident part signs, lifted shortest paths and direct
  square search. Validate on IDs 3594–3601, reserve
  3602–3617 for replay. Benchmark through full size on
  3618–3621. Verify graph and observation equality
  between builds with and without the extra checks.
  No births skipped. Use eight times final population
  as the cap. Require every crossing.

Use two groups of 512 histories, 138000–138511 and
138512–139023. Require all eligible, nonzero rank
at final size, and three graph standard errors for
every numerical margin in both groups. Compare the
following predictions independently at 16,384.

1. Expect over 99% of rank visible by parts within
   each graph on average. Test the stronger forecast
   of **no** silent dimension in any snapshot at any
   of the four sizes. A single failure defeats it.
   Expect positive gain over the uncovered links alone.
2. Expect over 25% of all sites with a visible square
   and over 50% with a visible return within eight.
   Predict positive advantage of parts over uncovered
   incident links for square recognition.
3. Test whether visible square frequency is stable to
   within two percentage points on average from 4,096
   to 16,384. Use absolute paired difference of means
   plus three paired errors. Stable supply is compatible
   with rapid destruction and replacement. Follow
   individual circuits separately before interpreting
   persistence.

A site recognizes a circuit given the two neighbors
it uses. Existence of such a circuit is computed by
the analysis. Neither propagation in time nor internal
memory has been supplied by this measurement.

## Methods and controls

Build a [partition](parts.hpp) of the directed ends
of all links. Each triangle joins the two ends at each
of its corners. Joining also across every link gives
the separated component count. For uncovered links,
let $u$ be their count and $c$ the component count
after removing all of them, including isolated sites.
Even edge sets missed by this smaller test live on that
remaining graph. Subtract its cycle dimension from
the full one to get $u-c+1$. All triangle boundaries
are in the kernel. Sparse elimination over triangle
rows gives $b$ independently.

For short returns, run the multi-source search with
the parts as labels. For the comparison, give each
uncovered link a unique label and all other incident
links the same label. This recognizes a path between
neighbors when at least one of the two links at this
site is uncovered. Do not count a witness available
only at a different site.

The [measurement program](part_trials.cpp) matched
the old approach on 3594–3601, including an independent
tree gauge for the whole rank and direct elimination
of all star signs and all uncovered-link signs modulo
vertex flips. Both runs also check the ring failure
through twelve. The validation and plain outputs
matched, taking .13 and .10 s with eight host threads
on the final build. The stability forecast was
inconclusive on those eight checks. No change to
the registered thresholds.

## Results

In **all 4,096 snapshots** the part tests together
spanned the whole unfilled dimension. The exact
[seven-site exception](parts.md#sharp-failure)
remains possible. In the last snapshots about 58.5%
of sites could identify a square and 92.4% a circuit
within eight links, if shown the two neighbors used.
The old sign experiment found vanishingly few timely
responses to one particular old signal. Here the
choice of circuit is completely free and the question
is static.

Percentages are means across 512 graphs each. Deficit
is the largest number of dimensions missed by restricting
to uncovered links. The square comparison in the last
column requires an uncovered link at the observing site.

| First ID | Sites | Rank / site | Deficit | Several parts | Square | Up to 8 | Restricted square |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 138000 | 256 | .5516 | 3 | 93.74 | 59.59 | 92.37 | 56.20 |
| | 1,024 | .5650 | 6 | 94.24 | 58.86 | 92.50 | 55.56 |
| | 4,096 | .5697 | 12 | 94.41 | 58.78 | 92.47 | 55.53 |
| | 16,384 | .5711 | 34 | 94.46 | 58.52 | 92.42 | 55.29 |
| 138512 | 256 | .5523 | 3 | 93.79 | 59.20 | 92.40 | 55.80 |
| | 1,024 | .5651 | 6 | 94.23 | 58.93 | 92.48 | 55.64 |
| | 4,096 | .5697 | 13 | 94.40 | 58.69 | 92.46 | 55.42 |
| | 16,384 | .5711 | 32 | 94.45 | 58.48 | 92.41 | 55.27 |

All forecasts passed in both groups. With one standard
error, the final rank gains were .210 ± .002 and .209
± .002 percentage points. Square gains were 3.237 ±
.006 and 3.216 ± .007 points. Square fractions had
standard errors .029 and .026 points, the eight-link
fractions .012 and .011 points. The last quadrupling
changed square frequency by −.256 ± .059 and −.203 ±
.057 points. The zero count of missed dimensions is
a finite result. No exact population frequency follows
from a constant sample.

The [next test](circumference.md) follows the members
of this abundant population one at a time.

### Reproduction

Registration and executable `edbbd5e`. The 16 held-out
histories passed (.14 s with extra controls and .13 s
without). The four timing histories took .09 s. All
worlds arrived within the cap. Each successful change
was one birth or erasure. The cohorts used 9,318,340
and 9,317,448 changes, including 465,122 and 464,676
erasures and 2,999,236 and 2,999,725 additional internal
redraws. Concurrent CPU runs took 1.72 and 1.77 s.
The graph rule, generator and seeds are the [distinct
growth streams](../u001/distinct_growth.md). g++-12
with integer counts, Python 3.12.3 standard library
and double precision summaries. NAS `experiments/U-002a.09/`.
From `experiments/u002` run

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-002a.09
b=$w/bin; v=$w/validation
mkdir -p "$b" "$v"
g++-12 -std=c++17 -Wall -Wextra -Werror -O3 -fopenmp part_trials.cpp -o "$b/part_trials"
for s in '3594 3602' '3602 3618'; do
  OMP_NUM_THREADS=8 "$b/part_trials" $s check > "$v/$s-check.csv"
  OMP_NUM_THREADS=8 "$b/part_trials" $s > "$v/$s.csv"
  cmp "$v/$s-check.csv" "$v/$s.csv"
done
OMP_NUM_THREADS=4 "$b/part_trials" 3618 3622 > "$v/timing.csv"
for first in 138000 138512; do
  OMP_NUM_THREADS=32 "$b/part_trials" "$first" "$((first+512))" > "$w/$first.csv"
  python3 analyze_part_trials.py "$w/$first.csv" "$first" 512
done
~~~
