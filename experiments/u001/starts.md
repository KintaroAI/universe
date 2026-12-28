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
