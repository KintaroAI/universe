# U-001e.01 · Does geometry converge as the graph grows?

## Protocol before large runs

The [matched comparison](dynamics.md) identified a rule that both
expands old distances and sustains cycles. It also exposed a risk.
The apparent dimension can be near three at one radius on a tree
and near one at the same radius on a path.

**Prediction.** Transfer with sharing will keep expanding on average
at both 80% and 95%. We expect a larger response for adjacent pairs
than for distant pairs. We predict that the graph retains evidence of
the start at large radii. We would be surprised to see a widening
three-dimensional regime common to both starts.

### Size sequence and controls

- Use exactly the same edge rule and marker convention as U-001d.01.
  Fix $n=127$ on a path or a binary tree and use $p=0.80,0.95$.
  Stop on first passage to $2^{12},2^{14},2^{16},2^{18},2^{20}$ vertices.
  Allow four times the largest target in attempted events. Report
  stalls or overshoots of the budget as failures and retain partial
  snapshots. This comparison holds vertex count fixed. It supplies
  no physical meaning for vertex count or elapsed updates.
- Use IDs 128–159 for development and 160–191 for confirmation. Split
  IDs across two GPUs, measure identical validation jobs on both and
  compare with CPU breadth-first search. Seeds use the [previous
  convention](dynamics.md#reproduction), with target size as the
  probe channel's last word. The probes are 256 uniformly sampled
  current sites without replacement. Compute exact counts and all
  8,001 original marker pair distances using integer arithmetic.
- Check the accelerator first on small independent graphs, including
  known paths, periodic lattices, high-degree sites, coincident sites
  and rewrites. Check ordering and one larger case across backends.
  Use no development or confirmation IDs for validation.

### Dimension

For each target and probability assess the dyadic radii 1 through
2,048 using the [calibrated slope](calibration.md). Missing observations
remain visible. Also flag a probe as too close to the boundary of the
available range if $B(2r)>N/4$. This stricter interior check is a
sensitivity test for finite size. Retain the ordinary unsaturated
statistics alongside it.

A radius qualifies if at least 90% of all probes are interior, the
median interior slope is in [2.8, 3.2] and at least 75% of interior
slopes lie in [2.5, 3.5]. Require the same radius to qualify for both
starting graphs. A positive result needs at least three consecutive
qualifying radii at the largest size, a longer sequence there than
at the smallest size, and replication in both cohorts. This is a
screen for an approximate scaling range, independent of expansion.
Report variation among origins and between independent trials.

### Expansion and symmetry

1. Compare the summed-distance ratio $R$ and cycles/site at each
   size. A pass requires $R>1$, cycles/site above 0.05 and positive
   paired change in $R$ over the last size interval, all after
   subtracting three trial standard errors, for each start and cohort.
2. Partition pairs by the same initial dyadic bins. At the largest
   target take the ratio in the largest bin as the predicted scale
   factor. Hold the smaller bins out of calibration. For every other
   bin compute the trial ratio divided by that trial's prediction
   minus one. Require the absolute mean error plus three standard
   errors to stay below 10% in **each** held-out bin for a common
   scale factor. Report failures by separation and test whether an
   additive endpoint correction would be worth studying separately.
3. Use the exact reflection symmetry of each seed. Compare sums of
   final distances from the central path site or tree root to the
   two equal initial halves. Record the difference divided by their
   sum, the mean signed value and median absolute value. Flag a mean
   more than four standard errors from zero for follow-up. This tests
   a supplied symmetry. Even a pass cannot establish isotropy of an
   emergent continuum.

The cutoffs are resolution choices, with a trial as the independent
unit. A null result rules out only the specified regime. Keep expansion,
geometry and observer symmetry separate. Follow with sensitivity to
marker inheritance, schedule and edge-biased sampling. A finite model
with reproducible growth can serve as a control for the one-quantum
test even if the three-dimensional test fails.

## Reproduction

The [host](scale.cu) uses the same C++17 network and random streams
as the smaller screen. [Measurement](measure.cuh) assigns one CUDA
block to each breadth-first search. Atomic discovery enqueues each
site once, with a barrier between layers. Each source row yields the
distances to all 383 sources, eccentricity and 13 ball counts through
radius 4,096. Retain the marker matrix, the 256 probe rows (including
the sum of distances to other probes) and graph statistics. Arithmetic
on the devices uses 32-bit integers. The host uses 64-bit sums and
[NumPy](analyze_scale.py) uses double precision for derived quantities.

From the repository root, on Linux with CUDA 12.0.140, GCC 12.4,
OpenMP, Python 3.12.3 and NumPy 2.4.2. The CPU option runs the same
experiment against [ordinary breadth-first search](bfs.hpp). The
GPU code targets compute capability 8.6 and runs on both cards here.
Use a new output path on reruns. The [script](run_scale.sh) runs even
and odd IDs separately and pools by ID.

~~~sh
mountpoint -q /data && bash experiments/u001/run_scale.sh /data/universe/experiments/U-001e.01
~~~

Before production, [test_measure.cu](test_measure.cu) compared 220,978
integer values on each device with CPU search on eleven graphs. This
included repeated markers, a singleton, a path longer than the ball
range, a star, three periodic grids, all four rewrite variants and
a 65,536-site case. Three GPU runs per case agreed exactly. Four
independent trials at ID 3072 through size 65,536 agreed byte for byte
across CPU, RTX 3090 and RTX 4090.
