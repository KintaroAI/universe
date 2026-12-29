# U-001e.06 · Does diffusion recover a three-dimensional interval?

## Protocol before trials

[The new inverse graphs](balanced_growth.md) and
[the neutral preparation](ordinary.md) failed the radius
screen. Check the independent [return-probability measurement](diffusion.md)
without changing its criteria. The walk is a probe on a
frozen graph. Its step count is an instrument setting.

Use four arms, original inverse (code 61), matched neighbor
(62), uniform legal from one site (63) and ordinary uniform
from the complete graph on five sites (64). Use existing
history streams and the same cap of eight times final size.
On each graph at 65,536, 262,144 and 1,048,576 use $2^{23}$
lazy walks of 4,096 steps per size with the earlier Philox
key using arm code instead of percent. Use existing
`(7, code, ID, 8, n)` probe keys for 256 current probes.
Use IDs 7400–7431 and 7432–7463. Verify all controls and
CPU reproduction on both cards. Compare validation IDs
3030 and 3031 on both devices before production. Any arrival
failure or CPU discrepancy blocks interpretation.

- Keep the same thresholds for $d_s(t)=-2\log_2(P_{2t}/P_t)$.
  Require three adjacent powers of two starting at $t\ge16$
  with $|d_s-3|+2\,\mathrm{SE}\le .2$, $P_{2t}\ge10/n$ and at
  least 2,000 returns at $2t$. Require the same interval
  in both cohorts and at both largest sizes. Predict failure
  in all four arms. Keep every scale and the radius results.
- At a million predict larger $P_{64}$ for uniform legal
  than for original inverse. The motivation is the previously
  observed larger typical separation and smaller maximum
  degree. Require a difference over three paired graph SE.
  Neither property alone guarantees the sign. Predict the
  neutral and full uniform $P_{64}$ agree to 5%, including
  three paired SE in the absolute difference, relative to
  the full mean. Preserve failures and report mean current
  distances. One positive comparison would be specific to
  this size and walk. No walk controls graph growth.

## Controls and reproduction

Both cards reproduced the earlier three grid controls
byte for byte. Largest count residuals were 2.00, 1.85
and 1.30 standard errors. The validation batches took
12.12 and 13.79 seconds. Both devices reproduced every
walk, probe and ledger record. CPU reconstruction of 4,096
walks on each of eight nonregular snapshots per device
matched every GPU return mask. The two [earlier fixtures](diffusion.md)
provided another 8,192 CPU comparisons per device.

[Shared kernels](walk.cuh) use CUDA integer walks, the
[history driver](inverse_diffusion.cu) uses one walk batch
at a time per card and [analysis](analyze_inverse_diffusion.py)
uses float64. Run in `experiments/u001` with the [standard
toolchain](fair.md#reproduction). The NAS path is
`experiments/U-001e.06/`.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-001e.06
b=$w/bin
v=$w/validation
mkdir -p "$b" "$v"/{3090,4090}
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
  inverse_diffusion.cu -o "$b/inverse_diffusion"
for card in 3090 4090; do
  export CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
    awk -F, -v card="$card" '$2 ~ card {print $1}')
  "$b/inverse_diffusion" controls > "$v/control-$card.csv"
  OMP_NUM_THREADS=2 "$b/inverse_diffusion" 3030 3032 16 "$v/$card" gpu
done
cmp "$v/control-3090.csv" "$v/control-4090.csv"
python3 check_diffusion.py "$v/control-3090.csv"
diff -rq -x device.txt "$v"/{3090,4090}
for first in 7400 7432; do
  time OMP_NUM_THREADS=4 bash run_fair.sh "$b/inverse_diffusion" "$w/$first" "$first" 32 20
  python3 analyze_inverse_diffusion.py "$w/$first" "$first"
done
~~~

## Results

**Neither measurement recovered an interval near three.**
All growth histories reached all sizes. In both cohorts,
none of the four arms qualified at even one walk time or
one ball radius at any sampled size. The return estimates
below all passed the two sample sufficiency checks. Entries
are confirmation means at 1,048,576 sites. Slope errors are
one delete-one-graph jackknife standard error.

| Rule | Mean current hops | $P_{64}$ | $d_s(64)$ | $d_s(256)$ | $d_s(1024)$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original | 43.71 | .011661 | 2.082 ± .003 | 2.197 ± .008 | 2.266 ± .010 |
| Matched | 52.57 | .012064 | 2.041 ± .003 | 2.126 ± .006 | 2.146 ± .013 |
| Uniform | 70.29 | .009575 | 2.170 ± .003 | 2.178 ± .007 | 2.157 ± .012 |
| Neutral | 65.58 | .009550 | 2.162 ± .003 | 2.191 ± .009 | 2.190 ± .015 |

**The sign prediction was wrong.** The uniform sampler had
the largest mean separation but fewer returns at 64 than
the original. Paired differences were −.002109 ± .000008
and −.002085 ± .000009. The direction was clear in both
cohorts. A long global distance does not fix how often
a local walk returns.

Neutral and uniform agreed within the registered 5% band,
with scores of .295% and .569%. Development slopes at time
64 were 2.086, 2.043, 2.167 and 2.173 in table order. A
spectral slope near two on this finite range does not
establish a two-dimensional underlying space.

![Neighborhood slopes cross three at isolated radii. Return slopes stay near two across the displayed steps.](inverse_diffusion.png)

The [figure](plot_inverse_diffusion.py) compares confirmation
at the largest size. The shaded interval is only one part of
each test. The radius test also requires at least 75% of
interior slopes within half a unit of three. Rebuild with
Matplotlib 3.11.2 from this directory.

~~~sh
python3 plot_inverse_diffusion.py /data/universe/experiments/U-001e.06/7432 inverse_diffusion.png
~~~

### Cost

Frozen analysis and device code `1da397f`. Each cohort used
384 snapshots from 128 graph histories with 3,221,225,472
walks. The RTX 3090 handled 12 IDs and the 4090 handled 20
in both, taking 251.86 and 250.82 s before analysis. Cells
report attempts / accepted graph changes. Uniform redraws
are additional internal draws.

| Rule | First 7400 | First 7432 | Redraws per cohort |
| --- | ---: | ---: | ---: |
| Original | 85,146,032 / 51,603,642 | 85,169,850 / 51,619,602 | 0 / 0 |
| Matched | 72,214,430 / 38,672,064 | 72,217,183 / 38,667,524 | 0 / 0 |
| Uniform | 37,147,170 / 37,147,170 | 37,147,032 / 37,147,032 | 7,596,560 / 7,595,110 |
| Neutral | 37,142,742 / 37,142,742 | 37,137,460 / 37,137,460 | 7,587,212 / 7,583,771 |
