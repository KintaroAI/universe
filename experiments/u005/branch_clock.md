# U-005a.13 · Can one graph predict the next three quadruplings?

## Protocol before trials

Use all three [inverse samplers](../u001/balanced_growth.md).
[L-031](../u003/lineage.md) bounds mean clock readings from
above. Try to predict the actual readings and old distances
without fitting an expansion rate to their future values.

### A count, a clock and a length

At first arrival at 127 place the old markers as before. At
$n_0=16{,}384$ initialize 256 uniform current centers, with
three persistent watches per center. Pick a neighbor uniformly,
or from those of lowest or highest degree with uniform ties.
Choose anew on loss or coalescence. Follow the center through
any external changes.

Count each transfer of a watched link as K. For the original
and matched arms set $X=W=K$. For uniform moves also track the
following two readings.

- **X** counts a transfer that uses one designated sharing
  branch for the acting end. A uniform independent designation
  has conditional hit probability $1/c_v$, where $v$ is the
  parent of the split and $c_v=\max(1,\deg v-1)$. Use deferred
  sampling of the independent uniform match bit only on a
  transfer. This has the same distribution as resampling the
  designation before every event. It uses auxiliary randomness.
- **W** credits $1/c_v$ on the same transfer, with no auxiliary
  draw. It uses the degree just before the split, which the
  transfer preserves. It is a fractional score.

Each X and W has rate $2q$ in the [channel notation](../u003/lineage.md#one-extra-birth-direction-per-site).
They need more information than K in the uniform arm. Use the
uniform-neighbor ensemble to set all clock predictors and retain
the other two for comparison. No clock changes a graph.

### Predictions fixed at clock placement

Use the total birth and merger weights $B,C$ from the same
notation. For a link $e=vw$ write $l_e$ for the sum of the allowed
merger weights in both directions. Let $f_v$ be one for original
and matched, $c_v$ for uniform. For each old pair use the union
$U$ and intersection $I$ of shortest routes and continuation
fraction $h_v$ at each end of an unavoidable link as in
[L-021](../u001/inverse_drift.md). With $D$ the sum of distances,
predict the instantaneous fractional change per **mean** tick

$$
G=\frac{\sum_{\rm pairs}\left[\sum_{e\in I}\sum_{v\in e}f_v(1-h_v)
              -\sum_{e\in U}l_e\right]}{2D}.
$$

Freeze $G_0$ and $P_0=2n_0/(B_0-C_0)$ using only the starting
graph. At the next three quadruplings $n/n_0=4,16,64$ test

$$
\widehat X=P_0\log(n/n_0),\qquad
\widehat D/D_0=\exp(G_0\bar X).
$$

The first holds the relative population drift per tick constant.
The second treats the instantaneous expansion coefficient as
constant. These finite approximations do not follow from the
one-step identity. Also substitute observed mean W, raw K,
and predicted $\widehat X$ separately into the distance forecast.
Keep all outcomes even if a prediction fails early.

### Decisions

1. Use 64 IDs 704–767 for development and 768–831 for confirmation.
   Use [unchanged generators](../u001/balanced_growth.md) and caps,
   plus keys (65,ID,8) for center sampling and
   (65,ID,channel,index,policy) with policies uniform, low and high
   numbered 0–2, and channels 9 and 10 for neighbor and branch draws.
   Require all arrivals. Stop instruments at a singleton and report
   any such failing histories. Check smaller graphs by full
   enumeration of weighted transitions and verify CPU against
   both GPUs on IDs 3006 and 3007 before production.
2. At the last reading, expect a positive high-minus-low K
   difference by three trial standard errors in the uniform arm.
   Flag X or W differences beyond four standard errors in any
   arm. Expect more than a third of individual uniform-arm X
   watches still at zero after the three quadruplings. Show
   the fraction for each arm. Compare the mean of each clock
   increment with the L-031 bound.
3. In each cohort, each arm and at each crossing require the
   absolute mean error in predicted ticks plus three standard
   errors below 5% of the observed mean X. For distance require
   absolute mean relative error plus three standard errors below
   5% and median absolute relative error below 10%. Predict the
   X forecast will satisfy both criteria and raw K will fail for
   uniform moves. Use the same screens for the two other
   forecasts. Do not fit corrections on confirmation IDs.

## Reproduction

[Direct enumeration](check_branch_clock.py) agreed with all
seven weighted coefficients for 8,292 pair or repeated-marker
queries across 771 small graphs. The two old coefficient checks
also passed. CPU, RTX 3090 and RTX 4090 gave identical validation
records at 65,536 sites in 2.72, 1.06 and 1.00 s. Extracting the
[common watch code](watches.cuh) also reproduced both earlier
transfer-clock validation histories. Use the [same toolchain](../u001/fair.md#reproduction)
from `experiments/u005`. CPU and GPU distances and the discrete
readings are integers. Fractional readings, path coefficients
and analysis use float64.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-005a.13
b=$w/bin
v=$w/validation
mkdir -p "$b" "$v"/{cpu,3090,4090}
g++-12 -std=c++17 -Wall -Wextra -O3 check_rate.cpp -o "$b/check_rate"
python3 check_rate.py "$b/check_rate"
python3 ../u001/check_locations.py "$b/check_rate"
python3 check_branch_clock.py "$b/check_rate"
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
  branch_clock.cu -o "$b/branch_clock"
OMP_NUM_THREADS=2 "$b/branch_clock" 3006 3008 16 "$v/cpu" cpu
for card in 3090 4090; do
  export CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
    awk -F, -v card="$card" '$2 ~ card {print $1}')
  OMP_NUM_THREADS=2 "$b/branch_clock" 3006 3008 16 "$v/$card" gpu
  diff -rq "$v/cpu" "$v/$card"
done
for first in 704 768; do
  time bash ../u001/run_fair.sh "$b/branch_clock" "$w/$first" "$first" 64 20
  python3 analyze_branch_clock.py "$w/$first" "$first" 64 20
done
~~~

NAS `experiments/U-005a.13/` contains the [simulator](branch_clock.cu)
records, per-ID predictions, [analysis](analyze_branch_clock.py)
and cohort summaries.

## What survived three quadruplings

**Local degree information restored equality of mean readings.**
At any step, given the graph and the chosen contact, uniform
moves give the two directions transfer weights $c_v$ and $c_w$.
Multiplying each by the reciprocal of its own count gives
$1+1=2$ in expectation for X or exactly in weighted units for W.
An ordinary transfer cannot depend only on the watched end.
The instrument must recognize which end acted and its degree.
The other arms already have weight one in each direction.

For each shortest path, [L-021](../u001/inverse_drift.md)
counts a lengthening only on unavoidable links. A split from
$v$ has $f_v$ units per transfer and the fraction that fails
to bypass the added step is $1-h_v$. A contraction shortens
the path if its link lies on any shortest route. Summing these
contributions and dividing by the two tick channels gives $G$
as a ratio of one-step conditional means for $\Delta D/D$ and
the tick. This argument allows a different $G$ at each step.

All 384 histories reached the target. These are trial means over
64 histories per row. X and W use the uniform renewal policy.
The last column is the fraction of its individual X watches
with no tick. For original and matched, K, X and W coincide.

| First ID | Sampler | Old ratio from 16,384 | Mean K | Mean X | Mean W | Forecast X | Zero X |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 704 | Original | 2.286 ± .008 | 2.644 | 2.644 | 2.644 | 2.640 | 7.10% |
| 768 | Original | 2.292 ± .008 | 2.633 | 2.633 | 2.633 | 2.639 | 7.23% |
| 704 | Matched | 2.511 ± .008 | 2.245 | 2.245 | 2.245 | 2.238 | 10.60% |
| 768 | Matched | 2.535 ± .009 | 2.244 | 2.244 | 2.244 | 2.238 | 10.49% |
| 704 | Uniform | 3.282 ± .008 | 2.824 | .584 | .582 | .584 | 55.66% |
| 768 | Uniform | 3.283 ± .006 | 2.808 | .582 | .581 | .584 | 55.79% |

Uncertainties here and below are one standard error over graphs.
Across both cohorts and all crossings mean X increments per
quadrupling were .869–.886, .739–.753 and .190–.200, respectively,
below the [L-031](../u003/lineage.md) upper bound (at least
$2\log 4$ at these finite sizes). Individual watches need not
satisfy the bound. The high-minus-low differences in uniform K
were .8334 ± .0136 and .8331 ± .0164. They fell to .0063 ± .0078
and .0045 ± .0081 in X, and −.0001 ± .0039 and .0033 ± .0044
in W. All policy comparisons passed. The largest absolute
difference for the other arms was .0173 or less.

### Forecast decisions

Maximum of the preregistered mean-error statistic over the
three sizes, as a percentage. Tick errors use the observed mean
X denominator. All other columns concern distance. Each value
must be below 5%. Median absolute errors for distance also
stayed below 10% except for uniform K, where they already
exceeded 200% at the first crossing.

| First ID | Sampler | Ticks | Distance via X | Via W | Via forecast X | Via raw K |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 704 | Original | 2.44 | **5.66** | **5.66** | **5.21** | **5.66** |
| 768 | Original | 3.99 | **6.30** | **6.30** | **6.01** | **6.30** |
| 704 | Matched | 3.22 | 2.97 | 2.97 | 2.42 | 2.97 |
| 768 | Matched | 3.75 | 4.17 | 4.17 | 2.97 | 4.17 |
| 704 | Uniform | **5.82** | **5.21** | 3.38 | 2.88 | **12,025** |
| 768 | Uniform | **7.68** | 4.87 | 3.72 | 2.86 | **10,607** |

**The joint X prediction failed.** The original missed on
distance at the last crossing. Uniform missed the tick criterion
early and X distance in development. These misses include
sampling uncertainty. For example the last original mean
relative error in confirmation was +2.24% ± 1.35%. Keep the
earlier [shorter forecast](transfer_clock.md) in its original
domain. Matched passed the full test. For uniform moves,
using fractional credit W or the population alone in the
distance forecast passed in both cohorts. Raw K in the same
formula confuses the unit of time with degree-dependent counts.
Success of a mean relation leaves the problem of reading one
noisy clock open. Computing $G$ itself uses the whole graph.

### Cost

Compiled code `cfbfa5a`. The RTX 3090 took 30 IDs and RTX 4090
34 IDs in each cohort. Batches took 82.44 and 78.99 s before
analysis. Entries below are model steps / accepted changes.
Uniform also made 15,200,190 and 15,195,938 internal redraws.

| First ID | Original | Matched | Uniform (all accepted) |
| --- | ---: | ---: | ---: |
| 704 | 170,380,246 / 103,256,900 | 144,468,990 / 77,345,272 | 74,285,946 |
| 768 | 170,351,463 / 103,242,952 | 144,453,709 / 77,339,926 | 74,285,324 |
