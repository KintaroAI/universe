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
