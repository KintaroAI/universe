# U-001e.03 · Which assumptions change the result?

## Protocol before new runs

Keep the [large-size design](scale.md), both probabilities, all five
sizes, the same CPU and GPU checks and all original thresholds. Use
fresh IDs 192–223 for the comparison and 224–255 for confirmation.
The original graph is the control. Change one convention per arm.

| Arm | Single change | What stays paired |
| --- | --- | --- |
| Parent | Sample a uniform live vertex and then one of its neighbors for a split. | Event types and probe random streams. Merges still use a uniform edge. |
| Clock order | Take four splits per merge at 80%, or 19 per merge at 95%, with a uniformly random initial phase. | Site-selection and probe streams. The event count to reach a target can differ. |
| Inheritance | At each split, give all markers at the parent a joint 50% chance of going to the child. Keep coalesced markers together. | Identical graph and origin samples. Use an independent coin stream. |

The second arm tests periodic ordering only. There is no physical
clock here. The last arm changes what a tracked object follows.
The first arm probes feedback implicit in edge sampling, since the
original probability of selecting a parent is proportional to degree.

**Predictions.** The control should repeat the large-size sign of
expansion in U-001e.01. Periodic ordering should preserve that sign.
A change of inheritance should affect adjacent pairs more strongly
than distant pairs. Sampling parents uniformly could alter the degree
distribution, and hence the sign of the distance change through
[L-006](drift.md). We make no directional prediction for that arm.
We expect no arm to pass the three-dimensional test.

### Decisions

Apply the original growth, held-out scale and dimension screens to
each arm, with replicated results required for a positive claim.
For the inheritance prediction use the mean over trials of the
absolute difference between the arm and control final bin ratios
divided by the control bin ratio. Compare the nearest bin with the
farthest bin using a paired difference and three standard errors.
Require a positive lower bound on both starts and at both probabilities
in both cohorts. Compare the maximum degree, old distance ratio and
mean current probe distance against control at $2^{20}$ with paired
standard errors. Preserve failed and inconclusive effects. Verify
identical graphs for the two marker policies by comparing every
non-marker output. Report any stalled run before interpreting results.

A reproducible expanding control can be tested from one quantum even
if the dimension screen fails. If changing a convention removes a
discrepancy, first check which measurements improved or worsened on
the other tests.
