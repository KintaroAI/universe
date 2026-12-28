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

## Results

**Expansion persisted.** All 64 inverse runs and 64 reference runs
reached 1,048,576 and retained cycles. Every individual distance
sum increased across each of the last two quadruplings. Means and
one trial standard error follow. $R$ divides by the sum at 127.
The next two columns compare neighboring crossings.

| Start ID | Arm | Final $R$ | 65,536 to 262,144 | 262,144 to 1,048,576 | Adjacent minus 8–15 |
| --- | --- | ---: | ---: | ---: | ---: |
| 256 | Inverse | 6.035 ± .058 | 1.320 ± .005 | 1.325 ± .005 | 3.967 ± .087 |
| 288 | Inverse | 6.119 ± .067 | 1.320 ± .005 | 1.320 ± .005 | 3.968 ± .094 |
| 256 | Reference | 5.408 ± .081 | 1.288 ± .006 | 1.288 ± .005 | 3.333 ± .113 |
| 288 | Reference | 5.495 ± .069 | 1.295 ± .007 | 1.293 ± .006 | 3.246 ± .063 |

Both extrapolations passed the [frozen tests](check_fair_scale.py).
The largest absolute error plus three standard errors was 0.0232
for the late multipliers. The two fractions of accepted inverse
events that split were 0.825034 ± .000045 and 0.825029 ± .000055.
The same runs added about 0.394 sites per attempt or 0.650 per
accepted update. The mean maximum degree was about 131, versus
259–263 in the reference.

**A common scale factor still fails.** All graphs contributed
both bins. In confirmation, adjacent pairs grew 9.406-fold
and the 8–15 bin grew 5.438-fold in the inverse arm. Pairs at
coincident sites made up 0.23%. The mean distance between current
probes was 43.69 ± .42 hops. It measures different pairs.

**Zero qualifying radii** in either cohort or arm. At radii
four and eight in inverse confirmation, all probes were interior.
The medians were 3.13 and 3.82, with 57% and 30% in the broad
interval. At radius 16 coverage dropped to 75% and the median
was 4.08. A factor 1.32 per quadrupling of population is a
growth statistic for old marks. Its logarithm cannot determine
the spatial dimension of the graph.

### Computing checks

On each GPU the million-site validation case matched all 152,051
CPU integers, with three identical launches. First launches took
0.786 s on the RTX 3090 and 0.393 s on the RTX 4090 including
copies. Each cohort split 12 / 20 IDs across the two cards.
Simulation times were 43.18 and 45.25 s. Analysis took 9.27
and 20.00 s. Ledger totals exclude the separate fixed replays.

| Start ID | Arm | Attempts | Births | Mergers | Invalid directions | Empty tails |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 256 | Inverse | 85,162,242 | 42,585,592 | 9,031,192 | 33,545,393 | 65 |
| 288 | Inverse | 85,161,419 | 42,585,980 | 9,031,580 | 33,543,806 | 53 |
| 256 | Reference | 37,278,087 | 35,416,243 | 1,861,843 | 0 | 1 |
| 288 | Reference | 37,284,574 | 35,419,487 | 1,865,087 | 0 | 0 |

Proceed to the merger-location comparison. The two finite
extrapolations required no refitting. Both the scale and the
dimension failures prevent a physical expansion claim.
