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
