# U-002a.04 · Does a neighboring triangle help under inverse moves?

## Design before scouting

Repeat [the earlier unplanted comparison](support.md) with the
original, matched and uniform [inverse rules](../u001/balanced_growth.md).
The [replacement bound](inverse_turnover.md) constrains absolute
rates but leaves a comparison between environments open.

Measure lifetime, turnover and repair using the same definitions.
A supported triangle has exactly one edge also lying on another
triangle. An isolated control has none. Match all three degrees
within each graph. Add one restriction before sampling. Both
ends of the supported edge must have degree **at least four**.
Neither can then be erased along that edge in either group.
Every other edge has just one common neighbor in both groups.
Thus all directed internal merger eligibilities, survival hazards
and individual switch probabilities agree before the first move,
including matched-neighbor weights. Check them on every pair.
No labels or preferences affect unperturbed events.

### Feasibility

On IDs 896–959 from the same graph streams count matches at
8,192 sites in all three arms. Require 32 disjoint pairs per
graph for the original sample size per world. If fewer occur
retain the achieved sample with no relaxation. Use
`(66, ID, 10, 8192)` for selection. Exclude scouts from outcomes.
Freeze the trial allocation after checking feasibility and
CPU costs on separate validation histories.

### Prediction

Expect no repeatable advantage across all three outcomes.
Use the earlier strict criterion. Only a positive supported
minus isolated difference exceeding three graph standard
errors in each of the following tests, in both cohorts for a
given sampler, qualifies that structure for further study.

1. Switching survival through $16\times$ the detection size.
2. Full turnover before loss by $64\times$ detection size.
3. Repair by $4\times$ detection size after subdividing each
   selected edge from role 0 to 2, as in the earlier experiment.
   Require all three roles remain distinct.

Also measure the fraction still alive with complete turnover
at $64\times$. Stop instruments at first passage to the target
size. Keep tracks on all intervening smaller graphs. Apply
a cap of eight times the final size from initialization. Report
any failure to arrive and withhold a pass. Randomly swap labels
within each matched pair with stream `(66, ID, 11)`, and flag
any absolute primary sham difference beyond four standard
errors. Use one paired mean per graph. Effects may be specific
to this selection, marker policy and simultaneous damage.

## Allocation and validation

All 192 scouts supplied 32 pairs. Before the extra degree
restriction the mean isolated / supported counts were 1,151 /
2,168 for original, 1,173 / 2,218 for matched and 1,219 /
1,927 for uniform. The [indexed tracker](tracks.hpp) produced
identical outcomes and ledgers to direct inspection of the
triples after every effective move on IDs 3014–3017. With four
CPU workers the indexed groups of four took 3.16, 2.65 and
2.61 s. Rebuilding the earlier unrestricted tracker reproduced
its first four production IDs exactly.

Freeze 1,024 graphs per arm in each cohort, IDs 5000–6023 and
6024–7047. Use [the existing streams](../u001/balanced_growth.md)
for graph choices. Branch once at detection, copying graph
and generator states. The 64 external subdivisions in the
damaged copy enter the graph size and sampler, and are excluded
from the natural counts. The generator is untouched by damage.
Both copies continue according to the given rule. Each clock
in this test is a population crossing, so differences across
rules need separate interpretation.

## Reproduction

Use g++-12, Python 3.12.3 and NumPy 2.4.2 inside `experiments/u002`.
[The simulator](inverse_support.cpp) uses integer event logic
and [the analysis](analyze_inverse_support.py) uses float64
graph-level contrasts. NAS `experiments/U-002a.04/` contains
the executables, validation, per-pair records, ledgers and
cohort summaries.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-002a.04
b=$w/bin
v=$w/validation
mkdir -p "$b" "$v"
g++-12 -std=c++17 -Wall -Wextra -O3 -fopenmp inverse_support.cpp -o "$b/inverse_support"
g++-12 -std=c++17 -Wall -Wextra -O3 -fopenmp -DCHECK_TRACKS inverse_support.cpp -o "$b/inspect"
for arm in inverse matched uniform; do
  OMP_NUM_THREADS=32 "$b/inverse_support" "$arm" 896 960 scout "$w/$arm-scout"
  OMP_NUM_THREADS=4 "$b/inverse_support" "$arm" 3014 3018 test "$v/$arm"
  OMP_NUM_THREADS=4 "$b/inspect" "$arm" 3014 3018 test "$v/check-$arm"
  for s in .csv -counts.csv; do cmp "$v/$arm$s" "$v/check-$arm$s"; done
done
for first in 5000 6024; do
  for arm in inverse matched uniform; do
    time OMP_NUM_THREADS=48 "$b/inverse_support" "$arm" "$first" "$((first+1024))" test "$w/$arm-$first"
    python3 analyze_inverse_support.py "$w/$arm-$first" "$first" 1024
  done
done
~~~

## Results

**No support advantage met even one primary test** in either
cohort for any sampler. All 6,144 graphs supplied 32 pairs
and reached all horizons. No shuffled difference raised a
flag. Entries are supported minus isolated percentages, in
percentage points with one paired graph standard error. The
smallest positive result that would qualify in a given column
must exceed three such errors.

| First ID | Sampler | Alive at 16× | Turnover by 64× | Repaired by 4× |
| --- | --- | ---: | ---: | ---: |
| 5000 | Original | −.046 ± .081 | −.024 ± .035 | +.198 ± .144 |
| 6024 | Original | −.027 ± .082 | −.034 ± .035 | +.061 ± .143 |
| 5000 | Matched | +.208 ± .138 | +.024 ± .035 | −.024 ± .073 |
| 6024 | Matched | +.198 ± .136 | −.009 ± .034 | −.116 ± .074 |
| 5000 | Uniform | −.070 ± .088 | +.031 ± .043 | +.006 ± .058 |
| 6024 | Uniform | −.024 ± .086 | −.073 ± .044 | +.015 ± .057 |

Full turnover was rare. The confirmation rates for supported /
isolated were .192% / .226%, .198% / .208% and .296% / .369%
respectively. Of 131,072 triangles per sampler across the two
cohorts, 263, 285 and 418 turned over. Only 6, 20 and 31 also
survived to the last crossing. In the uniform arm that leaves
a large gap below [the worst-case bound](inverse_turnover.md).
Differences in populations of triangles and time to reach a
given size confound comparisons across samplers. These negative
tests still permit other motifs and small effects.

### Cost

Frozen code `333b152`. Each row sums 1,024 CPU histories with
48 OpenMP workers. Counts include the common prefix once and
both continuations. Internal redraws in uniform moves and the
external perturbations are excluded.

| First ID | Arm | Seconds | Attempts | Accepted |
| --- | --- | ---: | ---: | ---: |
| 5000 | Original | 71.74 | 1,426,562,649 | 864,522,356 |
| 6024 | Original | 71.39 | 1,426,458,616 | 864,497,958 |
| 5000 | Matched | 59.46 | 1,209,735,132 | 647,690,620 |
| 6024 | Matched | 59.02 | 1,209,632,221 | 647,667,956 |
| 5000 | Uniform | 60.63 | 622,131,656 | 622,131,656 |
| 6024 | Uniform | 60.18 | 622,107,664 | 622,107,664 |
