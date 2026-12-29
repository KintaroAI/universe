# U-001g.11 · Does the split fraction forget its starting graph?

## Frozen design

[U-001g.09](balanced_growth.md) observed approximately 95.17%
splits under uniform selection of complete legal moves. The
[degree bound](branch_bias.md) explains only part of this number.
Remove `single-start`. At size 127 supply one of five initial
graphs, marking every vertex.

| Graph | Supplied property | Initial $B$ | Initial $C$ |
| --- | --- | ---: | ---: |
| Path | Long, two leaves | 252 | 2 |
| Complete binary tree | Branching, 64 leaves | 438 | 0 |
| Cycle | One loop, no leaf | 254 | 0 |
| Star | Concentrated degree, 126 leaves | 15,876 | 0 |
| Ring with steps one and two | Mean degree four, no legal contraction | 1,524 | 0 |

Use all five with [identical streams](balanced_growth.md) per
ID, with a separate uniform-neighbor sample of current sites
using the existing stream per ID and size. No claim of matched
moves once histories diverge. Keep the five sizes from 4,096
through 1,048,576, cap of $8\times 2^{20}$ moves and previous
geometry diagnostics. Compare to the recorded singleton cohorts.
Development IDs 832–863 and confirmation 864–895 give 32
independent graphs per shape per cohort. Run the two device
checks against CPU first on 3008–3009 at 65,536. Verify each
seed's exact initial distances and legal counts independently.
Any incomplete history invalidates a pass. Retain the ledger.

1. At a million sites predict both the realized fraction of
   splits and the instantaneous next-step probability will
   match .9517. Require absolute mean error plus three trial
   standard errors below .0005 in every shape and cohort. At
   the same crossing compare the old distance factor since
   262,144 to 1.486 with the same statistic below .03.
   Test the quantities separately without adjusting any target.
2. Expect current distances to retain a memory of preparation
   even if these rates agree. Predict a positive path-minus-star
   difference in current mean pair distance by three paired
   standard errors at a million. Report old ratios, coalescence,
   max degree and the [unchanged dimension test](scale.md)
   for every arm. If a prediction fails leave the result
   specific to its starting graph. Look for a possible
   mechanism in conditional rates before changing any rule.

The experiment concerns supplied initial conditions, graph
distances in hops and counts of choices. Time measured by a
transfer clock and the origin of the initial shapes remain
separate questions.

## Reproduction

Use [the same environment](fair.md#reproduction) from
`experiments/u001`. Keep each ID on one worker. The
[simulation](starts.cu) uses integer distances and counts,
plus float64 for the ancillary rate sums. The [analysis](analyze_starts.py)
checks the maximum-degree, adjacency and ball records and
initial distances. CPU, 3090 and 4090 validation files agreed
exactly in 6.12, 1.73 and 1.54 s. Recompiling U-001g.09 after
extracting [the shared measurement loop](growth.cuh) reproduced
both original validation histories and analyses byte for byte.
The two validation graphs per shape at 65,536 suggested larger
errors for the star. They are excluded from production.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-001g.11
b=$w/bin
v=$w/validation
mkdir -p "$b" "$v"/{cpu,3090,4090}
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
  starts.cu -o "$b/starts"
OMP_NUM_THREADS=2 "$b/starts" 3008 3010 16 "$v/cpu" cpu
for card in 3090 4090; do
  export CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
    awk -F, -v card="$card" '$2 ~ card {print $1}')
  OMP_NUM_THREADS=2 "$b/starts" 3008 3010 16 "$v/$card" gpu
  diff -rq "$v/cpu" "$v/$card"
done
python3 analyze_starts.py "$v/cpu" 3008 2 16
for first in 832 864; do
  time bash run_fair.sh "$b/starts" "$w/$first" "$first" 32 20
  python3 analyze_starts.py "$w/$first" "$first" 32 20
done
~~~

NAS `experiments/U-001g.11/` contains the device assignments,
trial records, dimensions and cohort summaries.

## Results

**A counterexample to a common realized split fraction.**
All 320 graphs reached 1,048,576. Each entry below uses
32 independent histories. Uncertainty is one standard error
over graphs. The last factor compares old distance sums at
262,144 and 1,048,576. The reported count fraction uses
every action since initialization. The next-step value uses
only the final graph.

| First ID | Start | Realized fraction | Next probability | Last factor | Ratio from 127 |
| --- | --- | ---: | ---: | ---: | ---: |
| 832 | Path | .951436 ± .000039 | .951626 ± .000011 | 1.426 ± .004 | 6.74 |
| 864 | Path | .951423 ± .000030 | .951638 ± .000009 | 1.433 ± .004 | 6.83 |
| 832 | Tree | .951486 ± .000029 | .951636 ± .000009 | 1.442 ± .004 | 12.70 |
| 864 | Tree | .951557 ± .000033 | .951644 ± .000009 | 1.449 ± .004 | 12.71 |
| 832 | Cycle | .951431 ± .000030 | .951630 ± .000007 | 1.434 ± .003 | 6.74 |
| 864 | Cycle | .951561 ± .000035 | .951628 ± .000010 | 1.430 ± .003 | 6.73 |
| 832 | Star | **.952916 ± .000049** | .952120 ± .000021 | 1.442 ± .002 | 17.35 |
| 864 | Star | **.952877 ± .000044** | .952127 ± .000020 | 1.442 ± .002 | 17.39 |
| 832 | Ring | .951650 ± .000035 | .951679 ± .000008 | 1.463 ± .004 | 9.93 |
| 864 | Ring | .951606 ± .000038 | .951666 ± .000010 | 1.454 ± .003 | 9.85 |

Only the star missed the realized forecast. Its errors plus
three standard errors were .001362 and .001309. Its next-step
probability **barely passed** at .000483 and .000487 against
.0005. That tolerance permits a detectable difference. The
final star graphs still have higher birth weight and lower
loss weight per site. The degree-squared contribution of a
large hub supplies a natural reason for this difference. The
same formula applies at every earlier stage. The star starts
with 15,876 birth choices versus 252 on the path despite
identical site and link counts.

**The 1.486 prediction failed for all five preparations** in
both cohorts. The smallest score was .0340 on the development
ring, over .03. The earlier [one-site observations](balanced_growth.md)
remain valid for those histories.

### Spatial memory

![Split fractions stay near 95% while current distances vary from 48 to 289 hops across starting shapes.](preparation.png)

The [figure generator](plot_preparation.py) adds the
[one-site control](balanced_growth.md) for context. Rebuild
from this directory with Matplotlib 3.11.2 and the two sets
of confirmation summaries on the NAS.

~~~sh
python3 plot_preparation.py /data/universe/experiments preparation.png
~~~

Confirmation means at 1,048,576. The final column refers to
coincidences of distinct original marks.

| Start | Current hops | Maximum degree | $B/n$ | $C/n$ | Coincidences |
| --- | ---: | ---: | ---: | ---: | ---: |
| Path | 288.50 ± 7.02 | 69.1 | 15.046 | .76464 | .0812% |
| Tree | 110.96 ± 1.44 | 72.0 | 15.052 | .76486 | .0437% |
| Cycle | 226.23 ± 3.25 | 67.4 | 15.047 | .76488 | .0699% |
| Star | 48.01 ± .23 | 420.8 | 15.158 | .76213 | 0% |
| Ring | 167.32 ± 1.08 | 67.0 | 15.057 | .76474 | .0004% |

The paired difference between path and star was 243.05 ± 6.35
and 240.50 ± 7.05 hops. This is about a sixfold difference
between **current** mean separations. No radius passed the
dimension screen in either cohort for any shape or size.
Similar local rates can coexist with persistent differences
in geometry. Event rates alone are insufficient for a common
expansion prediction.

### Cost

Program `19253b7`. The two batches took 122.31 and 123.90 s
before analysis. In each, the RTX 3090 finished 12 IDs and
the 4090 finished 20. Counts below are accepted legal actions
and internal redraws, respectively.

| Shape | IDs 832–863 | IDs 864–895 |
| --- | ---: | ---: |
| Path | 37,159,590 / 7,620,147 | 37,160,680 / 7,619,717 |
| Tree | 37,155,530 / 7,607,703 | 37,149,670 / 7,612,101 |
| Cycle | 37,160,012 / 7,610,552 | 37,149,296 / 7,609,078 |
| Star | 37,038,232 / 7,463,417 | 37,041,356 / 7,467,238 |
| Ring | 37,141,976 / 7,600,015 | 37,145,660 / 7,601,297 |
