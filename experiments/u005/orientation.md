# U-005b.03 · How much does a local unit field cost?

## Protocol before the small test

A [static unit field](flux.md) can be represented by orienting
two links outward at every site. An ordinary split preserves
that option. Some inverses break it. Test an extra hypothesis
that one orientation is stored locally and participates in
the dynamics. This adds a variable to every link. Require
agreement of predictions before treating it as dispensable.

Begin at the complete graph on five sites. The outward
neighbors of $i$ are $i+1,i+2$ modulo five. Keep the same
unmarked split choices.
Replace the transferred arrow between $v$ and $x$ by a
directed path in the same direction through the child $w$.
Point from $w$ to the shared site $y$. Change nothing else.
Allow an inverse exactly when a forward move would restore
all arrows too. Sample each complete legal move once with
equal weight. A proposal outside this list is redrawn entirely.

1. Predict a unique local extension on every split. Predict
   the extra inverse condition is just $w\to y$ for the
   recognized shared neighbor. Verify by rebuilding all
   possibilities on small reachable states. Test both signs
   for every newly introduced link. Check the projected
   probabilities on the unmarked graph. Look for the first
   two orientations with the same underlying graph but
   different total inverse count $C$. Start with all relabelings
   of the same seed and all pure split sequences to seven.
   Such an example means the visible shape alone cannot give
   the true one-step probabilities for every underlying state.
2. If the local test works, compare paired histories from
   the same five-site seed with and without the arrow condition.
   Require a legal orientation throughout. Check the effects
   on birth fraction, old distances and the dimension tests
   before considering this variable for another experiment.
   Specify horizons and tolerances before measuring outcomes.

This is a test of a proposed new state variable. Unit arrows
are an imposed requirement in this arm. The simpler ordinary
rule remains the control.

## Extension and inverse

For a transferred arrow $v\to x$, only $v$ has lost an
outgoing arrow. It needs $v\to w$. Neither $x$ nor $y$
needs another, forcing $w\to x$ and $w\to y$. The case
$x\to v$ reverses the two-link path. For an ordinary
inverse, if $w\to y$ then exactly one of the other two
links enters $w$ and one leaves. Suppressing the path
recovers the transferred arrow. An incoming shared link
would prevent exact reconstruction.

[Enumeration](check_orientation.py) covered 24, 720 and
33,000 distinct labeled orientations from all relabelings of
the regular seed through two splits. All 54,720 split tests
had a unique extension. At size six all 1,440 plain legal
inverses were allowed. At size seven 106,800 of 119,040
were allowed. Exact re-expansion and the local test agreed.

### The additional variable matters

Already at seven sites the same link set can have one or
four directed inverses. The two rows below give the two
outgoing neighbors at each site, in order from 0 to 6.

| State | 0 | 1 | 2 | 3 | 4 | 5 | 6 | $C$ |
| --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| A | 1,2 | 2,3 | 3,4 | 0,6 | 0,1 | 0,4 | 4,5 | 4 |
| B | 1,2 | 2,4 | 3,4 | 0,1 | 0,5 | 0,6 | 3,4 | 1 |

Both have 88 complete splits. The respective next birth
probabilities are $22/23$ and $88/89$. The extra orientation
therefore has predictive content even conditioned on the
entire visible shape. This example concerns exact projection
for each state. It does not rule out approximating averages
over some preparation.

## Frozen comparison after the small test

For IDs 7500–7531 and 7532–7563 run the neutral ordinary
arm and its directed version with the [same keys and cap](../u001/ordinary.md).
Start at $K_5$ and sample at the same six crossings. Check
the local orientation after every action, including that each
removed site loses its only incoming link, and audit every
arrow at each crossing. Reproduce validation IDs 3050–3051
through 65,536 using CPU and both GPUs. Keep any cap failure
and require all arrivals. Compare directed minus plain using
one difference per ID.

- Expect the directed restriction to raise the realized split
  fraction by more than three paired standard errors at
  1,048,576 in both cohorts. Also test the unchanged .9517
  prediction with the earlier .0005 tolerance on each arm.
- Test whether the old distance ratio from 127 through
  1,048,576 changes by less than 5% of the plain mean,
  including three paired standard errors. Expect it to
  stay within this band, since splits still have identical
  choices. Check 1.486 ± .03 for the final quadrupling
  in each arm, including three graph errors. Retain the
  [ball slopes](../u001/scale.md), expecting no qualifying
  three-scale interval. The arrow is a field assignment.
  Measure hops on the underlying unmarked links as before.

### Validation and reproduction

The [local orientation](orientation.cu) uses two distinct
outgoing neighbors per live site. It checks the changed rows
on every action and the full orientation at all six sizes.
The graph sampler runs [the arrow condition](../u001/balanced.hpp)
before performing a proposed contraction. The CPU and GPU
validation records agreed exactly through 65,536 in 2.47 s
on CPU and 0.86–1.02 s per GPU. These two paired IDs are
excluded from production. They suggested the split fraction
might change detectably. Use [the same toolchain](../u001/fair.md#reproduction)
from `experiments/u005`. The simulation uses integer records
and [the analysis](analyze_orientation.py) uses float64.
NAS `experiments/U-005b.03/` retains controls, exact witnesses,
trial records and assignments.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-005b.03
b=$w/bin
v=$w/validation
mkdir -p "$b" "$v"/{cpu,3090,4090}
python3 check_orientation.py
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
  orientation.cu -o "$b/orientation"
OMP_NUM_THREADS=2 "$b/orientation" 3050 3052 16 "$v/cpu" cpu
for card in 3090 4090; do
  export CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
    awk -F, -v card="$card" '$2 ~ card {print $1}')
  OMP_NUM_THREADS=2 "$b/orientation" 3050 3052 16 "$v/$card" gpu
  diff -rq "$v/cpu" "$v/$card"
done
for first in 7500 7532; do
  time bash ../u001/run_fair.sh "$b/orientation" "$w/$first" "$first" 32 20
  python3 analyze_orientation.py "$w/$first" "$first" 32 20
done
~~~

## Million-site comparison

**The arrows changed the event frequencies.** At the last
crossing they blocked 20.905% ± .008% and 20.896% ± .008%
of the ordinary inverse directions present in those directed
histories. The difference in realized split fraction was
+.009323 ± .000046 and +.009357 ± .000053. Both passed
the directional prediction. The .9517 tolerance passed for
plain graphs and failed for directed graphs in both cohorts.

| First ID | Arm | Split fraction | Final old ratio | Last factor | Current hops |
| --- | --- | ---: | ---: | ---: | ---: |
| 7500 | Plain | .951760 ± .000030 | 13.206 ± .068 | 1.4906 ± .0017 | 65.07 |
| 7500 | Arrows | .961083 ± .000032 | 13.300 ± .067 | 1.4962 ± .0020 | 65.84 |
| 7532 | Plain | .951736 ± .000040 | 13.018 ± .065 | 1.4874 ± .0018 | 64.90 |
| 7532 | Arrows | .961093 ± .000033 | 13.330 ± .051 | 1.4931 ± .0023 | 66.18 |

Uncertainties are one graph standard error. Paired old ratio
differences were +.094 ± .069 and +.312 ± .068. The latter
is detectably positive but both met the 5% screen, at 2.27%
and 3.96%. All four late factors passed. All 128 histories
reached the last crossing. No directed graph had a leaf.
The plain means were 16.56 and 16.28 leaves. Both arms
missed the dimension screen at every radius.

Frozen code `23f7a84`. The RTX 3090 took 12 IDs and the 4090
20 in each cohort, in 53.83 and 54.08 s before analysis.
Plain trials used 37,137,248 / 37,139,256 legal actions and
7,594,522 / 7,590,037 internal redraws. Directed trials
used 36,386,378 / 36,385,572 actions and 7,883,304 /
7,880,462 redraws.

Storing an arrow on every link solves an imposed field
constraint and changes a falsifiable count. It has yet to
improve a prediction of physical geometry or time.
