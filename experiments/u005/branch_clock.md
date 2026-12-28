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
