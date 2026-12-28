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

## Reproduction

Use [the same environment](scale.md#reproduction). A new optional
argument to [scale.cu](scale.cu) selects an intervention. For parent
sampling, rejection of retired birth IDs gives a uniform live site.
Periodic runs draw the initial phase from the event stream. Inheritance
adds an independent stream with channel 9. Each split consumes one coin
even if no marker is present. The experiment still samples all original
pairs, including coincident pairs.

~~~bash
set -euo pipefail
mountpoint -q /data
src=experiments/u001
out=/data/universe/experiments/U-001e.03
bin=$(mktemp -d)
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
    "$src/scale.cu" -o "$bin/scale"
bash "$src/run_sensitivity.sh" "$bin/scale" "$out/development" 192
python3 "$src/analyze_sensitivity.py" "$out/development" 192
bash "$src/run_sensitivity.sh" "$bin/scale" "$out/confirmation" 224
python3 "$src/analyze_sensitivity.py" "$out/confirmation" 224
~~~

Before the large runs we repeated the CPU and GPU comparison on ID
3072 through size 65,536 with each arm. All files agreed byte for
byte. The unchanged control also reproduced the earlier four control
filesets. [Reference tests](test_network.cpp) replayed 21,912 events
using both parent samplers. [Analysis](analyze_sensitivity.py) repeats
the existing screens within each arm and writes matched differences
to `contrasts.csv`. Device assignment follows [run_sensitivity.sh](run_sensitivity.sh).

## Results

**Changing the conventions changes how much expansion we measure.**
Across 1,024 completed trials all 16 cells at 95% passed the growth
test, and all 16 at 80% failed it. These counts include both cohorts,
two starts and the four arms. No cell passed the single scale-factor
test. The common range for three dimensions remained empty at all
five sizes in every arm. No signed reflection alarm occurred.

The table gives the confirmation ratio at a million sites, with the
paired gain over the last population quadrupling in parentheses.
Each mean uses 32 independent histories.

| Start | Split | Control | Uniform parent | Periodic order | Coin inheritance |
| --- | ---: | ---: | ---: | ---: | ---: |
| Path | 80% | 0.851 (−0.104) | 0.351 (−0.116) | 0.894 (−0.097) | 0.962 (−0.081) |
| Tree | 80% | 1.379 (−0.126) | 0.592 (−0.168) | 1.261 (−0.176) | 1.890 (−0.021) |
| Path | 95% | 5.206 (+1.146) | 2.734 (+0.219) | 5.112 (+1.147) | 5.306 (+1.179) |
| Tree | 95% | 7.161 (+1.634) | 3.960 (+0.334) | 7.116 (+1.628) | 7.599 (+1.784) |

### Parent sampling

At 95%, uniform parent selection reduced the mean ratio by
2.472 ± 0.055 (path) and 3.201 ± 0.118 (tree), with paired standard
errors. Mean current probe distances fell by 104.3 ± 2.7 and 27.1 ± 0.9
hops. The largest degree increased by 54 ± 11 and 59 ± 11. The late
multiplier dropped from about 1.29 to about 1.09. Thus [L-007](../../LAWS.md#replicated-observations-in-finite-graphs)
does not transfer unchanged to the new sampler.

At 80% the largest degree increased by 2,548 ± 288 and 5,732 ± 588.
Removing the preference to split high-degree parents actually produced
**larger** extremes. [The local identities](degree.md) explain why
the parent weight alone cannot settle the question. The degree gain
goes to a shared neighbor and also depends on the degrees of neighbors
during contractions. We have not derived the distribution of the maximum.

### Event order and inheritance

Periodic ordering preserved both signs. The change in the final
ratio was under 2.4 paired standard errors in every confirmation cell.
This checks one alternative schedule only.

The two inheritance policies had identical non-marker CSVs in all
256 matched graph pairs. Moving markers particularly affected adjacent
pairs. Absolute relative changes, averaged over confirmation trials,
were as follows. The last column uses a paired standard error.

| Start | Split | Adjacent | Farthest | Near minus far, percentage points |
| --- | ---: | ---: | ---: | ---: |
| Path | 80% | 175.95% | 6.75% | 169.20 ± 5.34 |
| Tree | 80% | 179.94% | 30.56% | 149.38 ± 4.11 |
| Path | 95% | 39.39% | 0.97% | 38.42 ± 1.25 |
| Tree | 95% | 48.83% | 4.27% | 44.56 ± 1.10 |

All four paired contrasts exceeded three standard errors in both
cohorts. The 80% tree with coin inheritance has a late gain of
−0.021 ± 0.021. Its sign is unresolved even though it fails the
growth test. This is a concrete reason to derive a physical observer
rule before treating a passive marker as a ruler.

**Decision.** Retain uniform oriented edges with independent event
types and fixed-parent markers as the reference. At 95% that model
had the clearest sustained separation increase in the original tests.
The outcome depends on how sites are sampled and tracked. No arm
resolved the dimension problem. Proceed to [one-site starts](origin.md).
