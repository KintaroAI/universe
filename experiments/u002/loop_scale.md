# U-002a.08 · How large must a measurement become to see old loops?

## Protocol before runs

At 256 times placement size, the [first rank study](holes.md)
found high survival and very little readable within eight
links. Resolve the entire length dependence. A length is
a number of unit links on a single static snapshot. It
says nothing yet about message delivery in an evolving graph.

For the same distinct rule from one and placement at 63,
measure the smallest walk lengths needed to see one,
half (round up) and every currently surviving independent
old distinction. Use binary labels as before. Compute the
whole rank by length using every root. Record exact mean
separation between current distinct sites and the diameter.
Check whether the shortest readable walk gives a deterministic
lower bound on the number of future changes before any old
rank can be lost. Seek a proof and a failure case at four.

### Predictions

1. Validate every recorded integer against CPU on both
   GPUs on IDs 3150–3153 through at least 4,032 sites.
   Vary the order in which equal-length paths are found.
   Compare the total rank and the ranks through four and
   eight with the previous implementation at every crossing.
   Reject any summary on a mismatch. Do not truncate any
   per-root output. A state exceeding 64 independent old
   bits requires a separate implementation before use.
2. Preserve ages 1, 4, 16, 64 and 256, the earlier cap
   and graph streams. Require all crossings and positive
   surviving rank in at least 95% of worlds at every size.
   Include only positive ranks in length summaries. Require
   increasing minimum length on average between ages 64
   and 256 and no *observed* loss of old rank over this
   last interval. A single drop defeats the latter test.
   Predict a minimum exceeding eight at the last crossing
   in at least 70% of worlds. Use three graph errors for
   each quantitative margin.
3. As a separate forecast for the median rank threshold,
   use the late old-distance multiplier 1.486 from
   [the expansion test](../u001/distinct_growth.md).
   Require absolute mean paired error plus three standard
   errors below 10% of the observed mean length at 256.
   Apply the same screen to mean current separation.
   Expect the median threshold to pass. No assumption
   of equal multipliers on individual worlds.
4. Use excluded timing IDs 3154–3155 to calibrate cost.
   Freeze the sample size before inspecting new production
   graphs. Use IDs from 47000 onward with two consecutive
   cohorts. No reuse for a new prediction.

### Length and loss

Use the breadth-first tree walk rows of [U-002a.07](holes.md).
Modulo the accumulated equations, retain an independent
basis with a length on each pivot. If the incoming row has
a smaller length than the pivot it meets, exchange them
before eliminating the leading bit of the longer row.
At any threshold this operation preserves the span of the
rows at or below it. Below the shorter length neither
participates, between the two the shorter is unchanged,
and above both it is an invertible row operation. Finish
with independent rows. Their sorted lengths give every
rank threshold.

A birth cannot shorten the shortest walk giving a
nonzero old row. Contract the child back to its parent
to obtain a closed walk of at most the same length carrying
the same sum. In a death, any simple cycle on surviving
identities lifts by replacing the one restored link by
two links through the erased site. Its length grows by
at most one on lifting. Any new linear dependence on
old bits is a triangle equation through that restored
link. It lifts to a closed walk of length four. Thus
loss requires a currently readable four-link walk,
and a surviving readable walk can shorten by at most
one per death. Decomposing into simple cycles suffices
because sums are binary. If the minimum readable length
is $L$, the first possible rank loss is at least
$L-3$ **erasures** away, counting the losing one. The
[extended square](holes.md) attains this at $L=4$.
This is a local-in-time guarantee. Zero empirical loss
over an interval cannot establish permanence.

## Validation and allocation

The [device implementation](loop_scale.cu) visits every
root. Encode each edge in surviving coordinates by
reducing its old bit form by the equations. Propagate
the binary sum on the tree as each BFS frontier runs,
then collect all nonzero rows on links. If the output
buffer fills, redo the entire uncommitted batch with
fewer roots. Reduction on the host uses integer lengths
and bit sets. Concurrent searches may find different
shortest paths. The rank filtration and all distance
sums must agree.

All recorded integers matched the serial searches for
each graph on the RTX 3090 and 4090. With host workers
across worlds the four short IDs took .79 s on CPU,
.72 and .56 s on the cards. At full size both timing
IDs initially went to the 3090, taking 2.47 s together.
Replayed them in 1.74 s on the 4090 and 11.24 s on CPU.
All files matched. Freeze **128 histories per cohort**,
IDs 47000–47127 and 47128–47255. No match on rank required
between different histories. Compare only positive rank
at both endpoints of a length contrast.

## Results

All predictions passed. The old-distance forecast gave
a useful scale for the length needed to see half the old
rank. In confirmation it overpredicted that threshold by
.69 ± .10 links. The registered score was 4.58%. By the
last quadrupling, 116/128 confirmation graphs required
more than eight links to see **any** old distinction.
No old rank was lost across that interval. The finite
bound cannot rule out later losses.

Lengths and mean current distances are in unit hops.
Each entry is the mean ± one graph standard error.
Loss counts are worlds with a drop since the preceding
crossing. All 128 graphs per cohort had positive rank
throughout. Every world started the final interval
with a nonzero rank.

| First ID | Age | Shortest | Half | Full | Current | Losses |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 47000 | 1 | 4.00 ± .00 | 4.63 ± .04 | 8.15 ± .08 | 3.78 ± .02 | — |
| 47000 | 4 | 4.19 ± .03 | 7.07 ± .05 | 11.80 ± .11 | 6.06 ± .03 | 53 |
| 47000 | 16 | 5.52 ± .08 | 10.31 ± .07 | 17.09 ± .13 | 9.44 ± .05 | 7 |
| 47000 | 64 | 7.80 ± .12 | 15.01 ± .10 | 24.80 ± .21 | 14.40 ± .07 | 1 |
| 47000 | 256 | 10.93 ± .21 | 21.53 ± .15 | 35.32 ± .32 | 21.55 ± .10 | 0 |
| 47128 | 1 | 4.00 ± .00 | 4.69 ± .04 | 8.21 ± .08 | 3.76 ± .02 | — |
| 47128 | 4 | 4.20 ± .04 | 7.09 ± .05 | 11.85 ± .13 | 6.03 ± .03 | 43 |
| 47128 | 16 | 5.40 ± .08 | 10.44 ± .07 | 17.05 ± .17 | 9.42 ± .04 | 3 |
| 47128 | 64 | 7.62 ± .12 | 14.97 ± .10 | 24.63 ± .23 | 14.33 ± .06 | 0 |
| 47128 | 256 | 11.04 ± .18 | 21.55 ± .13 | 35.23 ± .31 | 21.42 ± .09 | 0 |

Development had 107/128 shortest lengths over eight and
a half-rank forecast score of 4.83%. Current distance
scores were 1.05% and .94%. The nearly equal final
means of half-rank length and current separation were
not forecast. No equality law follows.

### Reproduction

Code `bac802d`, [analysis](analyze_loop_scale.py) and
[GPU environment](../u001/fair.md#reproduction) with
Python 3.12.3. NAS `experiments/U-002a.08/`. The RTX
3090 handled 54 then 55 IDs and the RTX 4090 handled
74 then 73. The groups took 64.82 and 65.46 s. There
were 2,293,448 and 2,292,288 changes including 114,596
and 114,016 erasures, with 738,737 and 737,346 redraws.
Use fresh cohort directories from `experiments/u002`.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-002a.08
b=$w/bin
v=$w/validation
mkdir -p "$b" "$v"/{cpu,3090,4090,longcpu,long4090}
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
  loop_scale.cu -o "$b/loop_scale"
export OMP_NUM_THREADS=4
"$b/loop_scale" 3150 3154 12 "$v/cpu" cpu
for card in 3090 4090; do
  export CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
    awk -F, -v card="$card" '$2 ~ card {print $1}')
  "$b/loop_scale" 3150 3154 12 "$v/$card" gpu
  diff -rq "$v/cpu" "$v/$card"
done
bash ../u001/run_fair.sh "$b/loop_scale" "$v/bench" 3154 2 14
OMP_NUM_THREADS=2 "$b/loop_scale" 3154 3156 14 "$v/longcpu" cpu
OMP_NUM_THREADS=2 "$b/loop_scale" 3154 3156 14 "$v/long4090" gpu
for i in 3154 3155; do
  diff -rq "$v/longcpu/$i" "$v/bench/$i"
  diff -rq "$v/longcpu/$i" "$v/long4090/$i"
done
for first in 47000 47128; do
  time bash ../u001/run_fair.sh "$b/loop_scale" "$w/$first" "$first" 128 14
  python3 analyze_loop_scale.py "$w/$first" "$first" 128
done
~~~
