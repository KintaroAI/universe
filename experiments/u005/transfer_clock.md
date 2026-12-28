# U-005a.11 · Can a local clock ignore rejected proposals?

## Protocol before measurements

[The inverse rule](../u001/fair.md) permits equal proposal rates
and unequal rates of contact loss. [L-023](../u003/local.md)
bounds an average over fresh neighbors. An observer who keeps
watching the same neighbor might see something different.

### Instrument and prediction

Choose one adjacent pair before each attempt and follow both
through external contractions. Keep the same pair until contact
loss. Record **A** for either kind of loss. Record **K** only
when the link was transferred, observable as a disappearance
while its two marks remain distinct. Record coalescence separately
as **M**. Renew on both kinds of loss. Thus $A=K+M$. The observer
must distinguish loss of adjacency from coincidence. Nobody counts
rejected attempts.

For a nominated link $e$, let $a_e$ be the fraction of its two
legal contraction directions. Under fair inverse proposals,
predict conditional tick rates per attempt

$$
\mathbb E[\Delta K]=1/(2m),\qquad
\mathbb E[\Delta M]=a_e/(2m).
$$

K should give equal **mean** readings over a shared bounded
interval for any two choices of link based on the past. A need
not. Test whether K also permits a short forecast of expansion.
Both its fluctuations and the need to compare records from many
places matter to the physical interpretation.

### Trial design

- Start with [the same inverse process](../u001/fair.md) on fresh
  IDs 448–511 and 512–575. Place all 127 old marks as before.
  At 16,384 sites sample 256 current centers uniformly without
  replacement with key (63,ID,8). Each keeps **three** watches.
  Choose neighbors uniformly, uniformly among those minimizing
  $a_e$, or uniformly among those maximizing $a_e$. Break ties
  with keys (63,ID,9,center index,policy), policies 0,1,2.
  Reassess eligibility only on renewal. Follow the same center
  through contractions in all policies. No selection on future
  behavior or on surviving sites.
- Stop to measure when the mean K of the uniform watches first
  reaches 0.5, 1, 1.5 and 2. Include overshoot. Keep all centers
  including duplicates. Comparison across sites uses an external
  record reader. Stop early at a singleton, $2^{21}$ sites or
  $2^{23}$ total attempts. Count any incomplete history as a
  failure to furnish the instrument. Preserve partial results.
- In each cohort require mean A for high minus low eligibility
  greater than zero by three paired trial standard errors at the
  last reading. Flag K if the analogous difference is more than
  four standard errors from zero. Check K similarly for the top
  versus bottom 64 **initial** degrees on uniform watches, breaking
  ties by sampled index. Compare the mean K with the accumulated
  diagnostic exposure $\sum 1/(2m)$ at the same stop. Record the
  fraction of individual watches that never tick on K.
- For IDs 3004 and 3005 require the same results using CPU and
  both GPUs. On the CPU explicitly check contact membership
  after the first 4,096 attempts following clock placement,
  including rejections. Require the detector to distinguish
  transfer, coalescence and no loss exactly.

### Expansion forecast

The [preexisting measurement](../u001/locations.md#same-state-test)
of $(S-A_U)/D$ was about 0.32 on late graphs. From L-021 the
ratio of the conditional means of $\Delta D/D$ and $\Delta K$
is exactly this coefficient. Holding it constant is a new
approximation. With $D$ the sum of all old distances predict

$$
D/D_0\simeq\exp(0.32\,\bar K).
$$

Here $D_0$ is taken when the clocks start. For each reading in
each cohort require absolute mean relative error of prediction
plus three standard errors below 5%. Use actual ensemble ticks
including overshoot. Also test replacing 0.32 by each graph's
own initial coefficient with no ensemble calibration. For that
second forecast require the same mean test and independently a
median absolute per-history error below 10%. Preserve failures at
each reading. A useful fit cannot by itself establish physical
time, synchronization or a common scale factor.

## Derivation and limit

A transfer of the nominated link separates the old marks into
two distinct, nonadjacent sites. Both orientations always succeed.
A contraction of that link leaves coincident marks. A different
contraction can change the names of the ends or cause duplicate
links, but the two marks remain distinct and adjacent. Thus the
two nonzero readings in the table below exhaust the observable
losses under [L-021](../u001/inverse_drift.md#clocks-and-denominators).

| Observation | Probability at the current graph | K | M |
| --- | ---: | ---: | ---: |
| Distinct, no longer adjacent | $1/(2m)$ | 1 | 0 |
| Coincident | $a_e/(2m)$ | 0 | 1 |
| Still adjacent | $1-(1+a_e)/(2m)$ | 0 | 0 |

For **any** two such instruments on the same history, the
conditional expected change of the difference in K is zero.
Before every attempt it is already known whether the common
bounded stop has occurred. Multiply by the indicator of taking
the attempt, average and sum. The expected readings at the
stop are equal, even if the decision to stop depends on one
instrument or the two watches overlap. This argument presumes
a contact exists for each watch at every included attempt.
On the next accepted update at a fixed graph both rates divide
by $(1+r)/2$, so equality for K remains.

For any fixed additive score $uK+vM$ the rate is
$(u+v a_e)/(2m)$. There are realizable values $a_e=0$ and
$a_e=1$ even at the [same site](../u001/inverse_drift.md#clock-and-acceptance-controls).
A rate independent of the contact therefore requires $v=0$.
This uniqueness is restricted to two event scores constant
across environments, with zero score for no visible change.
It does not guarantee individual accuracy or agreement with a
different physical clock.

## Reproduction

Use the [fair simulation environment](../u001/fair.md#reproduction)
from `experiments/u005`. The [simulator](transfer_clock.cu)
uses the original graph and proposal streams. Its counters and
GPU distances are integers. Rate and [statistical calculations](analyze_transfer_clock.py)
use double precision.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-005a.11
b=$w/bin
v=$w/validation
mkdir -p "$b" "$v"/{cpu,3090,4090}
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
  transfer_clock.cu -o "$b/transfer_clock"
OMP_NUM_THREADS=2 "$b/transfer_clock" 3004 3006 14 "$v/cpu" cpu
for card in 3090 4090; do
  export CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
    awk -F, -v card="$card" '$2 ~ card {print $1}')
  OMP_NUM_THREADS=2 "$b/transfer_clock" 3004 3006 14 "$v/$card" gpu
  diff -rq "$v/cpu" "$v/$card"
done
for first in 448 512; do
  time bash ../u001/run_fair.sh "$b/transfer_clock" "$w/$first" "$first" 64 14
  python3 analyze_transfer_clock.py "$w/$first" "$first" 64
done
~~~

Validation matched byte for byte across CPU, 3090 and 4090,
including the explicit loss check in the CPU replay. Timings
were 7.51, 3.65 and 3.57 seconds for the two held-out histories.
NAS `experiments/U-005a.11/` retains all clock, stopping and
cohort records.

## Results

**The two kinds of loss make different clocks.** All 128 histories
provided the four readings before a cap. At two mean K ticks
the three renewal policies at the same centers gave these paired
contrasts. The value after ± is one trial standard error.

| Final reading | IDs 448–511 | IDs 512–575 |
| --- | ---: | ---: |
| A, maximum minus minimum eligibility | .2682 ± .0146 | .3046 ± .0160 |
| K, maximum minus minimum eligibility | −.0042 ± .0137 | .0247 ± .0140 |
| M, maximum minus minimum eligibility | .2725 ± .0048 | .2799 ± .0051 |
| K, high minus low initial degree | .0439 ± .0341 | .0437 ± .0337 |
| Mean uniform K minus diagnostic exposure | .0055 ± .0097 | −.0089 ± .0100 |
| Fraction still at zero on uniform K | .1336 ± .0020 | .1370 ± .0023 |

All planned contrasts passed. On confirmation, choosing the
most eligible contact on renewal gave 2.352 losses on average,
compared with 2.047 for the least eligible choice and 2.160 for
a uniform choice. This is a change in the instrument at a common
site. Counting only transfers removes the systematic difference
under the stated assumptions. About one observer in seven had
no such tick at the end of the experiment.

### Two-tick expansion

Mean ratios to the old distance sum at clock placement and the
relative errors of the 0.32 forecast follow. Positive error means
the prediction was too high.

| Uniform K | Development ratio | Confirmation ratio | Development error | Confirmation error |
| ---: | ---: | ---: | ---: | ---: |
| .5 | 1.173 ± .003 | 1.173 ± .004 | 0.07% ± .29% | 0.13% ± .33% |
| 1 | 1.370 ± .006 | 1.375 ± .005 | 0.64% ± .42% | 0.27% ± .39% |
| 1.5 | 1.604 ± .007 | 1.607 ± .006 | 0.91% ± .46% | 0.68% ± .38% |
| 2 | 1.872 ± .009 | 1.883 ± .008 | 1.46% ± .50% | 0.83% ± .45% |

Both forecasts passed. The largest absolute mean error plus
three standard errors was 2.97% with the earlier coefficient,
4.16% using only each initial graph. In the latter case median
absolute errors at two ticks were 5.70% and 3.98%. The initial
graph supplies the instantaneous rate exactly. The exponential
forecast assumes it remains representative. It uses a sum over
distant pairs and records from 256 clocks, which one observer
has no demonstrated way to collect.

The two cohorts used 62,199,867 and 63,592,987 attempts including
preparation, with 37,703,443 and 38,539,188 accepted events.
They ended at means of 383,087 and 391,394 sites. The RTX
3090 / 4090 split was 32 / 32 and 31 / 33 IDs. The simulation
times were 9.63 and 10.27 s. Frozen program `bbe2c27`.
Next test messages and the time measured by the sender alone.
