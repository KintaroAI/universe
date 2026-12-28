# U-001d.01 · Does transfer with sharing sustain expansion?

## Protocol before the first comparison

We will compare the [four specified variants](../../RESEARCH_PLAN.md#u-001d-evolve-graphs-with-and-without-shared-neighbors)
on exactly matched sequences of event types. No fitted law enters the dynamics.

**Predictions.** Leaf and share will never increase any old distance.
Transfer alone will follow [L-003](../../LAWS.md) in expectation and leave
trees intact. Transfer with sharing (called **both** below) will produce
cycles, but we expect competition between contractions and insertions
that leave an equally short route. We predict an initial loss of long
separations on paths, a stronger distance response on branched trees,
and a growing late interval for both starts at high split probability.
We do not assume that either growth or three dimensions will persist.

### Trial design

- Start from a path or complete binary tree with $n=127$ or $511$ sites.
  Place one marker at each. All original pairs remain in the denominator,
  including coalesced markers. Links are undirected, simple and unit length.
- Use $p=0.60,0.80,0.95$ independently per event. Stop at $16n$ attempted
  events and sample after $n,4n,16n$. Stop and count an isolated last
  vertex as a failure. These horizons count updates, with no clock claim.
- Use trial IDs 0–63 for development and 64–127 for confirmation.
  Each trial has one independent random stream for event types and one
  per rule for sites. Include the seed shape, size and probability in the
  stream keys. Generate probes independently of the dynamics.
- Sample a uniform oriented edge for all four splits. On a merge contract
  a uniform edge. In **both**, choose the second neighbor uniformly among
  those remaining after the transfer. Count cases with none. All markers
  on a splitting vertex stay there. A contraction keeps both endpoints'
  markers together.
- Record graph size, independent cycles per vertex, degree histogram,
  fallback frequency, coincident fraction and the ratio of summed final
  distances to summed initial distances. Also report that ratio by dyadic
  initial-distance bin $[2^k,2^{k+1})$. Use exact breadth-first distances
  for **all** original pairs.
- At each snapshot sample 32 current origins uniformly without replacement
  (all if smaller). Record ball counts, [doubling slopes](calibration.md)
  at powers of two from 1 through 64, and missing measurements. Flag
  saturation at or before the outer radius. Use these as diagnostics,
  without selecting a dimension from this screen.

### Decision rule

For each cell (rule, size, starting graph, probability and cohort), let
$R_t$ be one trial's ratio at time $tn$ and $b_t$ its cycle rank divided
by current vertex count. Calculate the mean and sample standard error
across trials for each quantity below.

Carry a rule and probability forward to larger scales only if all three
conditions hold for both starts, both sizes and both cohorts.

1. Mean $R_{16}$ minus three standard errors exceeds one.
2. Mean paired $R_{16}-R_4$ minus three standard errors exceeds zero.
3. Mean $b_4$ and $b_{16}$ each exceed 0.05 after subtracting three
   standard errors. This tests a sustained density of cycles, not survival
   of the very same loops.

These are screening thresholds. They do not assign a significance level
or establish an asymptotic law. Show all probabilities. A failure on one
start can identify sensitivity to inherited geometry. Check transfer's
residual against its exact conditional expectation using the mean paired
residual and its standard error. Investigate deviations beyond four
standard errors and any violation of the exact controls before drawing
conclusions. Preserve raw rows and use the same code on fresh IDs.

If no combination passes, analyze the failed observable before changing
one local assumption. If one passes, check whether the dimension and
expansion rate depend on the starting graph or on the observation scale.

## Reproduction

From the repository root, with GCC 13.3, OpenMP, Linux x86-64 and
Python 3.12.3. Use an empty output path below the NAS on a rerun.
The reference here is integer CPU breadth-first search. Python computes
ratios in double precision. Timing and thread order are immaterial.

~~~sh
src=experiments/u001
out=/data/universe/experiments/U-001d.01
mkdir -p "$out"
g++ -std=c++17 -g -O2 -fsanitize=address,undefined "$src/test_network.cpp" -o /tmp/test-network
/tmp/test-network
g++ -std=c++17 -O3 -fopenmp "$src/screen.cpp" -o /tmp/screen
export OMP_NUM_THREADS=40
/tmp/screen 0 64 "$out/development"
python3 "$src/analyze_screen.py" "$out/development" 0
/tmp/screen 64 128 "$out/confirmation"
python3 "$src/analyze_screen.py" "$out/confirmation" 64
~~~

[Network](network.hpp) uses `std::mt19937_64` with `std::seed_seq`
words (shape 0 path or 1 tree, n, percent, ID, channel). Channel 0 gives
event types. Channels 1–4 select sites for leaf, share, transfer, both.
Channels 5–8 in the same order with the additional horizon word 1, 4
or 16 select origins. Integer draws use rejection before reduction
modulo the range. Compact site numbers follow birth order among
survivors. Keeping the higher-degree endpoint on contraction only
determines the vertex name. Markers on both endpoints follow it.

[Simulation](screen.cpp) saves summary statistics, initial-distance bins,
degree counts and raw origin balls. [Analysis](analyze_screen.py) checks
event matching, graph totals, all bin sums, tree and monotonicity controls
and saturation. It writes trial means and standard errors to `estimates.csv`
and `separation.csv` and origin quartiles with missing counts to
`slopes.csv`. The sample unit for a standard error is a trial. Origin
quartiles describe variation within the combined samples.

## Results

**Only transfer with sharing passed. Both 80% and 95% qualified.**
A 60% split rate created many cycles while bringing old markers closer
together. The 95% rule increased separation and produced nearly one
independent cycle per vertex. The magnitude depended strongly on the
starting graph and the pair's original separation.

All 6,144 trials reached their horizon. No control failed. Leaf and
share never increased total old distance at a checkpoint. Transfer
kept every graph a tree. Its largest absolute mean residual divided by
its standard error was 1.87 in development and 2.14 in confirmation,
within the preset limit of four. A separate set-of-edges implementation
with all-pairs shortest paths checked 10,806 individual transitions,
including marker maps and balls, under address and undefined-behavior
sanitizers. IDs 0–1 were byte-identical with one and 40 threads.

### Which rules passed?

The table gives mean final distance ratios at $n=511$ on fresh IDs.
The last column counts **all** passing cells including $n=127$, two
shapes and two cohorts. Each cell contains 64 independent runs.

| Split | Probability | Path | Tree | Passing cells |
| --- | ---: | ---: | ---: | ---: |
| Leaf | 60% | 0.057 | 0.056 | 0/8 |
| Leaf | 80% | 0.451 | 0.443 | 0/8 |
| Leaf | 95% | 0.859 | 0.857 | 0/8 |
| Share | 60% | 0.145 | 0.148 | 0/8 |
| Share | 80% | 0.607 | 0.602 | 0/8 |
| Share | 95% | 0.912 | 0.907 | 0/8 |
| Transfer | 60% | 4.198 | 4.191 | 0/8 |
| Transfer | 80% | 10.703 | 10.683 | 0/8 |
| Transfer | 95% | 15.502 | 15.579 | 0/8 |
| Both | 60% | 0.292 | 0.449 | 0/8 |
| Both | 80% | 1.025 | 1.438 | 8/8 |
| Both | 95% | 1.579 | 2.152 | 8/8 |

For both, these are the **smallest** mean-minus-three-standard-errors
across the four size and shape combinations in each cohort. Different
columns may have different worst cases.

| Probability | Cohort | Final ratio | Late gain | Cycles/site at 4 | Cycles/site at 16 |
| --- | --- | ---: | ---: | ---: | ---: |
| 60% | Development | 0.272 | −0.346 | 0.648 | 0.914 |
| 60% | Confirmation | 0.278 | −0.341 | 0.642 | 0.910 |
| 80% | Development | 1.010 | 0.030 | 0.722 | 0.944 |
| 80% | Confirmation | 1.008 | 0.025 | 0.722 | 0.944 |
| 95% | Development | 1.568 | 0.307 | 0.746 | 0.927 |
| 95% | Confirmation | 1.565 | 0.303 | 0.748 | 0.928 |
| Required | Both | >1 | >0 | >0.05 | >0.05 |

At $n=511$ in confirmation, the 80% path ratio fell to 0.959 at $n$
events, then rose to 0.981 and 1.025 (final SE 0.005). The 95% path
ratio was already 1.073 by the first snapshot. Even pairs initially
256 hops apart or farther averaged 1.072 (SE 0.002). The [exact initial
contraction of long pairs](drift.md) at 95% had reversed by then.
At 60% there was no late recovery. The 60% runs reached a maximum observed
degree of 483, against 60 at 80% and 38 at 95% across final confirmation
graphs. The association with contraction is exploratory.

At 95% in the same 511-site confirmation cells, mean fractions of
splits lacking a second neighbor were 0.05% (path) and 1.98% (tree).
The two mean fractions of coincident pairs were each about 0.02%.
At 60% the corresponding coincident fractions were 0.98% and 3.29%.

### Two reasons to test larger sizes

![Adjacent pairs nearly triple their distances. Distant path pairs grow about 1.6 times. Only the tree at radius 16 has a median slope near three.](screen.png)

Both, 95%, 511 original sites, after 8,176 updates in the confirmation
cohort. Left, trial means with three standard errors (often smaller
than the symbols). Right, medians and middle half across usable origins.
To rebuild with Matplotlib 3.11.2, run
`python3 experiments/u001/plot_screen.py "$out/confirmation" experiments/u001/screen.png`.

1. **Expansion depends on scale.** On paths, neighbors end up 2.955
   times farther apart on average. Pairs starting at least 256 hops
   apart grow by a factor of 1.575. Long bins look more alike than short
   ones. A common factor across all separations is doubtful.
2. **One radius can suggest a misleading dimension.** At radius 16 the
   median tree slope is 3.032 (quartiles 2.631–3.395, 71 of 2,048
   probes saturated). At 8 it is 2.191. At 32 every tree probe has
   saturated. The path median at 16 is 1.065. Test whether a common
   range widens as the graph grows before attributing a dimension to
   the update rule.

The code and thresholds were fixed before confirmation at `ac5197d`.
Carry both probabilities forward. Marker inheritance, parent sampling
and schedule dependence remain separate tests.
