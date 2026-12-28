# U-001e.05 · A second geometry test using diffusion

## Protocol before controls

The [ball-growth test](scale.md) counts all vertices within a given
distance. A walker also responds to how neighborhoods connect to one
another. Check whether these two probes tell a consistent story.
This adds a **diagnostic**, not a law for light, matter or physical time.

Freeze a graph. Start a walker at a uniformly sampled site. Each step
stays put with probability one half, otherwise follows one uniformly
chosen incident link. The stay option avoids a period-two oscillation on
a bipartite graph. Estimate the probability $P_t$ of being back at the
start after $t$ steps, and the finite-time spectral dimension

$$
d_s(t)=-2\log_2(P_{2t}/P_t).
$$

At equilibrium the average over uniform starting sites is $1/N$ since
the stationary probabilities sum to one. Exclude times for which
$P_{2t}<10/N$ or fewer than 2,000 returns remain across a cohort.
Retain the underlying counts and flag excluded times.

### Exact control

On a periodic grid of side $L$ in $d$ dimensions, a step acts on a
Fourier mode with wave numbers $k_i=0,\ldots,L-1$ by multiplication by

$$
\lambda(k)=\frac12+\frac1{2d}\sum_{i=1}^d\cos(2\pi k_i/L).
$$

Each positive or negative unit shift contributes opposite phases.
The uniform average of the return probability is the normalized trace,
hence the mean of $\lambda(k)^t$. Before the walk reaches the periodic
boundary, the quadratic fall of the eigenvalues near zero wave number
gives a region of width proportional to $t^{-1/2}$ in each dimension
that dominates this mean. The resulting $t^{-d/2}$ motivates the slope.
We can check the finite grids by direct summation without relying on
the approximation.

Use sides 4,096 (1D), 256 (2D) and 128 (3D). Test dyadic times from
1 to 4,096. At every time, require the observed return count to be
within five binomial standard deviations of the exact mean or five
counts, whichever is larger. Require the exact slopes at $t=16,32,64$
to recover each supplied dimension to 0.2. Compare complete walk
counts on CPU and both GPUs for identical random inputs on smaller
cases, including an irregular graph. Determine the production walk
budget from device throughput on controls alone and freeze before
measuring the unseeded graphs.

### Prediction

On a graph grown from one site by uniform transfer and sharing, we
expect the 80% and 95% graphs to differ in their return probabilities.
Include the simpler pure-split limit to see which features require
contraction. A match of this slope with three would describe transport
on a frozen graph. It cannot rescue a failed ball-growth test by itself.

### Control allocation

Use $2^{22}$ walks on each grid with ID 500, repeated identically on
both cards. Use cuRAND Philox with seed formed from the trial ID shifted
left 32 bits, dimension shifted left 24 bits and vertex count combined
by bitwise OR. Use the zero-based walk number as subsequence, offset
zero. Rejection sampling gives an unbiased start and choice among
twice the site's degree, with one half of the outcomes assigned to
staying put. Separately replay 4,096 walk histories each on a path
and on an irregular graph using the same raw Philox inputs on the CPU.

## Control results

[Test program](check_diffusion.py) on CPU and [CUDA walk](diffusion.cu),
frozen at `ec29b2c`. Every return mask agreed on 8,192 replayed walks
per card. The three complete counts files were identical across the
RTX 3090 and 4090. The largest absolute count residual divided by its
binomial standard error was 2.002 or less. Every exact slope passed.

| Grid | Slope at 16 | Slope at 32 | Slope at 64 |
| --- | ---: | ---: | ---: |
| 1D | 0.9887 | 0.9944 | 0.9972 |
| 2D | 2.0057 | 2.0012 | 2.0003 |
| 3D | 3.0697 | 3.0232 | 3.0098 |

## Frozen experiment after controls

Use 32 development IDs 512–543 and 32 confirmation IDs 544–575.
For each ID grow a graph from one site with the [isolated-site
action](beginning.md) at 80%, 95% and 100%. All probability choices
are fixed. Keep one uninterrupted growth history from the start with
site and event keys (7, percent, ID, channel), using channels 4 and
0 respectively. Allow four times the largest target in attempted
updates. Sample at $2^{16},2^{18},2^{20}$ and, for the 95% expanding
control only, at $2^{22}$. This last size is a reserved extrapolation.
Use percent instead of dimension in the walk key above. On each
snapshot also repeat the ball and current-distance measurements
with 256 uniform probes and channel 8 followed by size.

At each of the first three sizes use $2^{23}$ independent walks per
trial. At the extrapolation size use $2^{25}$. Thus the expected total
return count per cohort is at least 2,560 under the $10/N$ cutoff,
even at the largest size. Slopes use ratios of cohort mean return
rates. Estimate their standard errors by leaving out one graph at
a time. The graph is the sampling unit.

**Decisions.** Test for a common interval of at least three successive
dyadic times beginning at 16 or later, satisfying
$|d_s-3|+2\,\mathrm{SE}\le0.2$ at both $2^{18}$ and $2^{20}$ in
both cohorts, with both return cutoffs met. We predict no such
interval at 80% or 95%. The pure-split case is exploratory. Predict
lower mean return probability at time 64 for 80% than for 95% at
$2^{20}$ by three independent-sample standard errors. This is a
test for faster spreading, one possible consequence of the high
degrees. Separately, predict that the 95% **mean distance between
current probes** grows by a factor within 5% of 1.29 between the
largest two sizes. This carries the [late growth estimate](offset.md)
to a new population, fresh starts and new graphs. An agreement would
not establish an infinite-size power law.

## Reproduction

Run [the CUDA program](diffusion.cu) with CUDA 12.0.140, cuRAND
Philox, GCC 12.4 and Linux x86-64. Use Python 3.12.3 and NumPy 2.4.2
for [analysis](analyze_diffusion.py). Uniform choices and return
counts are integer operations. Grid sums, ratios and uncertainty
use double precision. [The two device workers](run_diffusion.sh)
claim independent trial IDs and save the card model per trial.
Card order has no effect on seed keys. A trial is marked done only
after both output files close. Use a new directory for reruns.

~~~bash
set -euo pipefail
mountpoint -q /data
out=/data/universe/experiments/U-001e.05
src=experiments/u001
bin=$(mktemp -d)
mkdir -p "$out"
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
    "$src/diffusion.cu" -o "$bin/walk"
for card in 3090 4090; do
    uuid=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
        awk -F, -v card="$card" '$2 ~ card {print $1}')
    CUDA_VISIBLE_DEVICES="$uuid" "$bin/walk" controls 22 500 > "$out/control-$card.csv"
done
cmp "$out/control-3090.csv" "$out/control-4090.csv"
python3 "$src/check_diffusion.py" "$out/control-3090.csv"
bash "$src/run_diffusion.sh" "$bin/walk" "$out/development" 512
python3 "$src/analyze_diffusion.py" "$out/development" 512
bash "$src/run_diffusion.sh" "$bin/walk" "$out/confirmation" 544
python3 "$src/analyze_diffusion.py" "$out/confirmation" 544
~~~

## Results on generated graphs

**The walk and ball tests both failed to find a stable interval near
three.** The 80% graph passed the walk cutoff at a single time on
the largest common size in both cohorts. Neither 95% nor pure
splitting passed there at any tested time. There were no qualifying
ball radii on any of the three models at any size. The two instruments
measure different aspects of the graph.

| Split | Slope at 64 | At 256 | At 1,024 | Mean probe distance at 1,048,576 sites |
| --- | ---: | ---: | ---: | ---: |
| 80% | 2.568 ± 0.004 | 2.984 ± 0.012 | 3.333 ± 0.033 | 10.58 |
| 95% | 2.097 ± 0.004 | 2.220 ± 0.005 | 2.251 ± 0.012 | 39.54 |
| 100% | 2.030 ± 0.002 | 2.117 ± 0.006 | 2.134 ± 0.012 | 52.84 |

Confirmation at $2^{20}$ sites, with one jackknife standard error
across graphs. All three rates met the return-count and saturation
conditions at these times. The observed 80% and 95% return rates
at 64 steps were 0.008405 and 0.011511. Their difference was
−0.003105 ± 0.000011, consistent with the earlier prediction. The
development difference was −0.003119 ± 0.000010. A lower chance of
return does not establish the cause or identify a signal speed.

**A size prediction survived extrapolation.** At 95%, mean distances
between current probes rose from 39.54 to 51.57 hops at 4,194,304
sites. The confirmation multiplier was 1.3044 ± 0.0062, following
1.3139 ± 0.0061 in development. Both were within 5% of the predicted
1.29. The agreement is approximate and specific to this rule.

Each cohort covered 96 independent growth histories and 320 frozen
graphs. Across both cohorts we ran 6,979,321,856 walks, each through
4,096 steps. In each cohort 12 IDs ran on the RTX 3090 and 20 on the
RTX 4090. Per-trial files preserve exact counts. `slopes.csv` includes
unusable times, `volume.csv` contains both ball cutoffs and
`distance.csv` gives the trial means and standard errors. The analysis
was frozen before confirmation at `e8fc386`.
