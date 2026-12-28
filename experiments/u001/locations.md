# U-001g.07 · Does it matter which mergers succeed?

## Protocol before the matched replay

[U-001g.06](fair_scale.md) found 82.5% births among accepted
events, yet distances grew faster at fixed population than under
95% unconstrained births. Compare two explanations. The first
uses only the resulting event schedule. The second says the
location of successful contractions also protects long routes.

### Keep the count history

Use fresh [fair](fair.md) inverse histories 320–383 and 384–447.
Copy the entire graph and both neighbor-choice streams at the
first arrival at 127. Use all its live IDs as marks. Evolve
two copies for at most 524,288 total proposals through the first
65,536 sites. The second copy must take every birth, contraction
and null step at exactly the same time as the first. On **accepted
contractions** in the second copy choose an unrestricted link and
orientation with a fresh stream (62,ID,4). Continue the copied link
stream on all nonempty attempts, using its outcomes only for
splits. Use the copied sharing stream when needed. After divergence
the same draw can mean different links or neighbors.

This is an intervention with an externally supplied schedule.
One cannot implement it locally on the second graph alone.
Both copies should have identical population, birth IDs and total
accepted counts after every attempt. In a sham replay use
the original link and orientation for every accepted contraction
instead. Require exact agreement of adjacency, marker identity
and counts. Test this on validation IDs 3002–3003, separately
from the two cohorts. Check CPU against each GPU and compare
path weights with independent direct actions on small graphs.

Measure at 127, 4,096, 16,384 and 65,536. Use each ID once as
an independent unit. Preserve coincidences and incomplete trials.
In **each cohort** predict all arrivals and the following
differences after subtracting three paired standard errors.

1. The final old-distance ratio from 127 under inverse exceeds the
   replay by at least 0.5. The final quadrupling factor exceeds
   the replay's by at least 0.1. A zero denominator fails this test.
2. The unrestricted replay has a larger maximum degree, by a factor
   exceeding two on average. Report the mean of paired log ratios
   against $\log 2$. This probes concentration of links at hubs.

### Keep the graph itself fixed for one step

For every inverse snapshot compare its next proposal with a
hypothetical rule that accepts a merger with probability $r$
independently of the chosen link. Here $r$ is the exact fraction
of legal directions on that graph. Both rules have the same
one-step population law. Use the [signed path formula](inverse_drift.md)
and sum over the 8,001 pairs. Let $D$ be the total distance,
$M=\sum |U|$ and use $S,A_U,A_C$ for the respective sums.

$$
\begin{aligned}
2m\,\mathbb E[\Delta D]_{\rm inverse} &= (S-A_C)-(A_U-A_C),\\
2m\,\mathbb E[\Delta D]_{\rm random} &= S-rM,\\
\Delta_{\rm location}&=(rM-A_U)/D .
\end{aligned}
$$

The final quantity is the advantage per unit $D$ in these
scaled units. Check the nonnegative part and report the
optional loss separately. At 65,536 predict a positive mean
advantage above three standard errors. Also predict a mean
$A_U/(rM)<0.8$ with a three-standard-error margin. This is a
stronger test of protection. Count all graph-level negative means
and pair-level negative contributions separately. At 127 look for
the [prepared failure](inverse_drift.md#all-8001-marker-pairs)
without assuming it is common. Report the effect of weighting
links uniformly on this *same* graph independently of the
many-step comparison. Neither implies the other.

## Reproduction

From `experiments/u001` with the [fair experiment build environment](fair.md#reproduction).
[The shared queue](device_queue.cuh) now also serves the original
program, which reproduced both CPU validation IDs byte for byte.
[The replay](locations.cu) uses integer marker BFS. [Path weights](../u005/rate.hpp)
use integers for twice the eligible weights and double precision
for $S$. Classify a pair as negative only beyond $10^{-10}$ times
its distance. Check the mandatory part against the same tolerance.
[Graph summaries](analyze_locations.py) use float64 and a negative
cutoff of $-10^{-10}$ for normalized rates.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-001g.07
b=$w/bin
v=$w/validation
mkdir -p "$b" "$v"/{cpu,3090,4090,sham}
g++-12 -std=c++17 -O3 -Wall -Wextra ../u005/check_rate.cpp -o "$b/check_rate"
python3 ../u005/check_rate.py "$b/check_rate"
python3 check_locations.py "$b/check_rate"
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
  locations.cu -o "$b/locations"
OMP_NUM_THREADS=2 "$b/locations" 3002 3004 16 "$v/cpu" cpu
for card in 3090 4090; do
  export CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
    awk -F, -v card="$card" '$2 ~ card {print $1}')
  OMP_NUM_THREADS=2 "$b/locations" 3002 3004 16 "$v/$card" gpu
  diff -rq "$v/cpu" "$v/$card"
done
OMP_NUM_THREADS=2 "$b/locations" 3002 3004 16 "$v/sham" gpu sham
python3 analyze_locations.py "$v/sham" 3002 2 --sham
for first in 320 384; do
  time bash run_fair.sh "$b/locations" "$w/$first" "$first" 64 16
  python3 analyze_locations.py "$w/$first" "$first" 64
done
~~~

[Independent checks](check_locations.py) matched all 7,521 pairs
and 771 repeated-marker sums through five sites, as did the
original unrestricted tests. The sham replay reproduced every
draw and the full graphs and marks at crossings. On the altered
merger replay the CPU and both cards gave identical output for
both validation IDs. The two-thread validation times for CPU,
3090 and 4090 were 1.21, 0.91 and 0.82 seconds. NAS
`experiments/U-001g.07/` contains the per-trial ledgers,
coefficients, run logs and `metrics.csv` summaries.

## Results

**Identical population histories gave different distance histories.**
Every trial crossed all four sizes. Values below are means and one
standard error across 64 histories per cohort. Relative distances
include zero-length pairs.

| At 65,536 | IDs 320–383 | IDs 384–447 |
| --- | ---: | ---: |
| Inverse ratio from 127 | 3.481 ± .026 | 3.522 ± .024 |
| Replayed ratio from 127 | 1.177 ± .019 | 1.162 ± .020 |
| Paired difference | 2.303 ± .034 | 2.361 ± .027 |
| Inverse last factor | 1.326 ± .005 | 1.319 ± .004 |
| Replayed last factor | 0.987 ± .009 | 0.999 ± .010 |
| Paired difference | 0.338 ± .010 | 0.320 ± .011 |
| Maximum degree, inverse | 67.8 ± 1.9 | 68.4 ± 2.0 |
| Maximum degree, replay | 557.7 ± 29.9 | 555.2 ± 27.8 |
| Mean log degree ratio | 2.050 ± .054 | 2.046 ± .051 |

Both distance contrasts and the degree contrast passed. No late
growth or decline was established in the replay at three standard
errors. In confirmation, 0.246% of the original pairs coincided
under the inverse rule and 2.647% in the replay. The two copies
diverge in link identity after the first different merger. Holding
the realized count schedule fixed includes all subsequent responses
to that difference.

### Same-state test

The original inverse graphs also discriminate the two rules
without any history divergence. Last-crossing means, with $D$
the sum of old distances, follow.

| Scaled quantity | IDs 320–383 | IDs 384–447 |
| --- | ---: | ---: |
| Fraction of legal directions $r$ | .21209 ± .00008 | .21203 ± .00010 |
| Mandatory contribution $(S-A_C)/D$ | .41593 ± .00349 | .41748 ± .00324 |
| Optional loss $(A_U-A_C)/D$ | .10066 ± .00189 | .09799 ± .00155 |
| Net inverse $(S-A_U)/D$ | .31526 ± .00497 | .31949 ± .00450 |
| Uniform thinning $(S-rM)/D$ | .06875 ± .00615 | .07202 ± .00537 |
| Paired advantage | .24651 ± .00204 | .24748 ± .00175 |
| Relative shortening weight $A_U/(rM)$ | .34653 ± .00378 | .34121 ± .00347 |

Only about **one third** of the shortening weight expected from
uniform thinning was present on the routes. Both predictions
passed. In each cohort four graphs would have negative total
drift under uniform thinning at the last snapshot. No inverse
total drift was negative at either 127 or 65,536, despite the
[explicit counterexample](inverse_drift.md#all-8001-marker-pairs).
Individual negative drifts were common, about 26% of original
pairs at placement and 15% at the last crossing in each cohort.
These are correlated pairs within a graph.

Attempts and accepted updates were 10,645,420 and 6,453,200
in development, then 10,659,025 and 6,458,672 in confirmation.
Each replay cloned the prefix through 127 and matched every
later count. The RTX 3090 / RTX 4090 split was 30 / 34 and
31 / 33 IDs, taking 2.51 and 2.53 s. Frozen code `83f5e14`.

**Decision.** Merger selection matters even at fixed population.
It also changes a local observer's exposure to lost contacts.
Check whether any region can be a net sink, and whether it is
possible to count interactions at an unbiased rate without
observing rejected proposals.
