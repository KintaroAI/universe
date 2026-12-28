# U-002b.01 · Does slowing changes on redundant links stabilize a pattern?

## Protocol before feedback runs

[Uniform sampling](support.md#result) gave no reliable protection to a
triangle sharing one edge with other triangles. Change just **one**
assumption. A direct link with $c_e$ common neighbors has one direct
and $c_e$ two-hop routes between its endpoints. Give the link selection
weight $w_e=1/(1+c_e)$, the same for splits and mergers. This tests
a local slowing mechanism. It is an added rule. It has no fitted
coefficient, supplied coordinates or knowledge of the detector.

Draw the event type with the original 95% split probability. Propose
a uniform edge. Accept it if a uniform integer from 0 through $c_e$
is zero. Otherwise repeat the edge draw **without** resampling the
event type. Orient accepted splits uniformly. The resulting edge
probability is $w_e/Z$ where $Z=\sum_f w_f$. A rejected proposal
changes no graph or measurement counter. Keeping event types fixed
preserves the population process.

### Exact prediction

Write $e=ij$ for an edge in a tracked triangle. Its two orientations
can switch a corner with conditional probabilities $1/(k_i-1)$ and
$1/(k_j-1)$ on a split. Thus, for a fixed triangle and for a switching
triangle respectively, the next-event loss probabilities are

$$
\sum_{e\in T}\frac{w_e}{Z}, \qquad
\sum_{ij\in T}\frac{w_{ij}}{Z}
\left[1-\frac{p}{2}\left(\frac{1}{k_i-1}+\frac{1}{k_j-1}\right)\right].
$$

For degree-matched triangles in the same graph all the bracketed
terms agree. Each isolated edge has weight 1/2. One supported edge
has weight at most 1/3. The instantaneous advantage is **put in**
by the new rate and cannot count as evidence of self-maintenance.

### Test and ablation

Run from one site with the new rule before and after detection.
Remove the weight for a matched, independently repeated uniform arm.
Use the [same detectors, damage and three decision thresholds](support.md)
at 8,192 sites, 32 pairs per graph, 1,024 graph histories per arm
per cohort. Use IDs 4,096–5,119 and 5,120–6,143. Pair event types by
ID, so the population paths are identical. The accepted sites and
eventual matched triangles can differ. Keep matching within worlds.
If fewer matches are available record the shortfall. Treat a lack of
any matches as a failed feasibility test.

We predict improved switching survival at 16× for initially supported
versus isolated triangles under weighting. We do **not** predict that
all three tests will pass. A pattern advantage attributable to the
new rule needs all three outcomes to improve within the weighted arm
and each supported-minus-isolated difference to exceed its uniform
counterpart by three paired standard errors in both cohorts. Report
the two comparisons separately. Preserve null and negative effects.
Check one-step weighted choices by sampling on a graph with several
common-neighbor counts, including zero. Compare with exact probabilities
before production. Also repeat the independent tracking check under
the changed dynamics. A failure would bound what can be achieved just
by suppressing updates. It would leave other structures and feedback
rules open.
