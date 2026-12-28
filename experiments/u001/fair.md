# U-001g.04 · Do fair proposals expand old distances?

## Next experiment

The [acceptance bound](bias.md) removes the need for a split-biased
coin to increase site count. The [pilot](README.md) warns that sites
can multiply as old markers approach one another. Test both effects
on the same history. This is a proposed experiment. No results have
been collected yet.

### Three matched runs

Start on one site. At the first arrival at 127 sites mark them all.
Follow the fixed-parent convention, including all 8,001 original
pairs even if some coincide. Use uniform oriented edge selection and
transfer with sharing. At one site a proposed split adds one link
and a proposed merger does nothing. Run these arms.

1. **Fair inverse.** Propose a split or a merger with equal chance.
   On a merger absorb the second endpoint into the first if
   [L-018](inverse.md) permits it. Otherwise do nothing. Never
   resample a rejected proposal.
2. **Fair unrestricted.** Keep the same coin. Accept every
   contraction on a nonempty edge set.
3. **95% reference.** Use the earlier 95% split rate and unrestricted
   contractions. This is the established expanding control.

Use the [standard generator](dynamics.md#reproduction) keyed by
(60, ID, channel) with channels 0, 4 and 8 for event type, oriented
edges and choice of shared neighbor. Each attempt consumes one
uniform integer in 0–99 for type in every arm. Keep channels
separate and pair by ID. Independent IDs 0–63 for development and
64–127 for confirmation. Test both orientations of the unrestricted
merger before using the existing optimized survivor convention.
The restricted acceptance decision must precede any swap.

### Decision and controls

- Use $2^{19}$ attempted events or first arrival at 65,536 sites,
  whichever comes first. Save first arrivals at 127, 4,096,
  16,384 and 65,536. Report the full crossing counts and final
  sizes of nonarrivals. The unrestricted fair arm is a control for
  rejection and may never reach the large targets in this budget.
  On a separate replay at 16,384 attempts compare population across
  all arms without conditioning on reaching a target.
- Check each accepted inverse on small graphs by restoring the split.
  On large ones verify the L-019 count balance for attempted splits,
  accepted mergers and rejections. Check a CPU reference against
  both GPUs for exact distances and ball counts. Preserve the
  [previous dimension criteria](scale.md). Record maximum degree,
  cycle rank, coincident fraction and distance bins.
- Predict at least 95% of fair inverse runs reach the final size in
  each cohort and fewer than 5% of unrestricted fair runs do so.
  Predict that the mean ratio of summed distances relative to 127
  sites exceeds one by three trial standard errors for the inverse
  arm and 95% reference at both larger sizes. Require the same
  margin for the ratio from 16,384 to 65,536 and surviving cycles
  in every such run. Report the dimension outcome separately.

If only population grows, compute signed conditional distance
changes under the new acceptance test to locate the failure. If
expansion survives, repeat at a million sites and retest contact
clocks. A rejected contraction leaves its link present, so the
old one-contact rate need no longer apply. Do not carry L-011,
L-014 or L-017 into this arm without rederiving their assumptions.

## Analysis choices and U-001g.05 replication

Freeze these choices before viewing production IDs. U-001g.05
repeats the same three arms on IDs **128–191** and **192–255**
after the original decision. Same predictions and thresholds. Report
each 64-ID cohort separately. The replication checks precision and
the frequency of individual exceptions. It cannot change the decision
on 0–127. IDs 3000 and 3001 are implementation controls only.

- Each nonempty attempt draws a link index and then a bit, even for a
  contraction. Absorb the second end literally. An empty attempt
  consumes only the event coin. Channel 8 draws only when there is a
  neighbor to share. Leave the streams running through 127. Freeze
  the 127 **live** birth IDs in order. Use a separate measurement
  key (60,127,0,ID,8,N) to sample up to 256 current sites uniformly
  without replacement at every crossing.
- For each trial divide the sum of old distances by its own starting
  sum. Use the two larger sizes 16,384 and 65,536, and the ratio
  of final to 16,384 sums. Also show 4,096. A zero denominator fails
  the comparison. Require positive cycle rank on each tested crossing.
  Retain each individual decline and the fraction of coincident pairs.
  Estimate means and standard errors across independent IDs.
- Use the [same interior ball test](scale.md#dimension) per arm. A
  single start can pass the radius screen but cannot establish
  independence of preparation. Compare the longest runs at 4,096
  and 65,536. Expect no widening three-radius window. Show the
  unsaturated statistics as well. Predictions for distances concern
  crossing runs. The fixed-attempt comparison includes all histories.
- Record successful splits $s$, contractions $c$, invalid directions
  $j$ and empty tails $e$ separately. At every checkpoint require
  $t=s+c+j+e$ and $N=1+s-c$. Compare $(N-1)/t$ with $(N-1)/(s+c)$.
  Report final sizes of nonarrivals without substituting zero distance.
  Do not infer physical time from either denominator.

## Reproduction

From `experiments/u001`. Use a fresh output root for each replay.
Host C++17, g++ 12, CUDA 12, Python 3.12 and NumPy 2.4.2. All
measurements through the distances and ball counts are integers.
[Analysis](analyze_fair.py) uses float64 for statistics.

~~~sh
mountpoint -q /data || exit 1
root=/data/universe/experiments
u=$root/U-001g.04
bin=$u/bin
mkdir -p "$bin" "$u/validation" "$root/U-001g.05"
for test in test_network test_fair; do
  g++-12 -std=c++17 -O3 -Wall -Wextra "$test.cpp" -o "$bin/$test"
  "$bin/$test"
done
for prog in test_measure fair; do
  nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
    "$prog.cu" -o "$bin/$prog"
done
v=$u/validation
mkdir "$v"/{cpu,3090,4090}
OMP_NUM_THREADS=2 "$bin/fair" 3000 3002 16 "$v/cpu" cpu
for card in 3090 4090; do
  export CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
    awk -F, -v card="$card" '$2 ~ card {print $1}')
  "$bin/test_measure"
  OMP_NUM_THREADS=2 "$bin/fair" 3000 3002 16 "$v/$card" gpu
  diff -rq "$v/cpu" "$v/$card"
done
for first in 0 64 128 192; do
  folder=$root/U-001g.0$((4+first/128))/$first
  time bash run_fair.sh "$bin/fair" "$folder" "$first" 64 16
  python3 analyze_fair.py "$folder" "$first" 64 16
done
~~~

[Set-based checks](test_fair.cpp) independently tried all possible
forward restorations after the two choices of survivor. Of 55,064
directed cases, 16,836 could be restored and 38,228 could not.
9,348 links allowed just one direction. The old generator also
passed 32,792 event checks. Each card matched all 220,978 integers
in the [GPU fixtures](test_measure.cu) with three identical passes.
On two validation IDs for all arms, all saved files matched across
CPU, RTX 3090 and RTX 4090. The three simultaneous jobs took 3.10,
1.74 and 1.66 seconds respectively with two host threads apiece.
These are end-to-end times on this machine. The [production driver](run_fair.sh)
uses ten threads per device and gives the next unclaimed ID to
the next available worker. Each cohort retains device assignments,
per-ID durations, all crossings, all final sizes, and full
`trials.csv`, `stops.csv`, `summary.csv` and `dimension.csv`.
