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
