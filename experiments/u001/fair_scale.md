# U-001g.06 · Does the fair rule still expand at a million sites?

## Protocol before production

Freeze the [three-arm study](fair.md) at its planned size. Take
only its inverse and 95% reference arms into this new test. The
unrestricted fair arm did not reach 4,096. Its [analytical bound](../../verification/population.md#unrestricted-fair-control)
makes a million-site crossing even less likely at eight attempts
per site.

Use IDs 256–287 and 288–319. Keep the same generator, live marker
identities, first passages and dimension screen. Extend to 262,144
and 1,048,576. Cap at 8,388,608 attempts. Predictions in both
32-ID cohorts and both arms follow.

1. All histories reach the final size with cycles. For each of the
   last two sizes the mean ratio from 127 exceeds one by three trial
   standard errors. Require the same margin on **each** of the last
   two quadruplings relative to the preceding crossing. The earlier
   80% [scale reversal](scale.md) makes the last interval important.
2. A more precise prediction for the final quadrupling uses rounded
   factors 1.32 (inverse) and 1.295 (reference) from the earlier
   data. Require absolute mean error plus three standard errors
   below 0.05 in each arm. A failure here can coexist with growth.
   Test the inverse split fraction among accepted events similarly
   against 0.825 with tolerance 0.005. These are finite extrapolations.
3. Expect no widening range passing the [dimension test](scale.md#dimension)
   and unequal growth by separation. Compare initially adjacent
   pairs to those 8–15 links apart where both exist. Require the
   mean paired difference minus three standard errors to be positive.
   Report missing bins and every late decline.

Check the accelerated integer measurements against CPU at a million
sites on a validation graph first. If expansion survives, hold
the entire realized acceptance schedule fixed and change only
how merger edges are chosen. Independently retest contact rates.

## Reproduction

Use the [same build](fair.md#reproduction) from `experiments/u001`,
with unchanged code `1213422`. Keep output on the NAS at
`experiments/U-001g.06/`. Use each device UUID in turn for the
calibration. Then use the shared driver for the paired runs.

~~~sh
mountpoint -q /data || exit 1
root=/data/universe/experiments
bin=$root/U-001g.04/bin
v=$root/U-001g.06
mkdir "$v"
for card in 3090 4090; do
  export CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
    awk -F, -v card="$card" '$2 ~ card {print $1}')
  "$bin/test_measure" 1048576
done
for first in 256 288; do
  time bash run_fair.sh "$bin/fair" "$v/$first" "$first" 32 20
  python3 analyze_fair.py "$v/$first" "$first" 32 20
  python3 check_fair_scale.py "$v/$first"
done
~~~
