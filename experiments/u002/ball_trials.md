# U-002a.15 · Can new sites alone still read the old sign?

## Protocol before comparisons

Use the [fan study](fan_trials.md) graph trajectories,
detection and diagnostic assignment, with fresh
IDs and no feedback. Repeat the spatial measurement
on the **same** moving family and compare with the
[best possible reading set](ball.md) for that
one sign at each crossing. Do not demand that a
new circuit agree on every initial sign. Allow
all choices on the snapshot. Keep ages 1, 4, 16,
64, 256 and 1,024 times detection size and all
placement and growth caps.

### Measurements

1. Record the shortest odd length $g$, sites on
   exact minima, near-optimal sites $h$ through
   $g+1$, minimum reading radius $r$, radius at
   the original carried observer, and counts of
   sites able to read at minimum radius, one layer
   more, radius four and radius eight. Measure
   diameter of the family in the whole graph.
   Require $D\ge r$. If an original sign has
   failed, keep the failure even if other tests
   detect something.
2. Exclude from the **reading** every site present
   at placement, keeping the induced links on the
   remainder. Recompute $g$ there. Compare to
   excluding an equally sized uniform sample
   without replacement among live sites, using
   the graph-independent stream `(88,id,age)`.
   This is an intervention on access only. No
   graph change is made. Use distances only in
   the respective allowed set. Missing circuits
   count as loss of access.
3. Contrast availability of a totally new circuit
   with turnover of the entire moving family,
   and with a totally new circuit achieving the
   old optimum length. Compare probabilities of
   missing that optimum against uniform exclusion,
   including all access failures. Each world
   contributes one comparison per age.

### Forecasts

At age 1,024 predict the following separately
in two groups of fresh worlds.

- More than 90% of initial signs survive. Require
  at least 80% of starts eligible for all
  conditional tests. Among survivors, expect
  more than 90% have **no** reading in any ball
  of radius four. Expect a strictly greater mean
  radius at the carried record than at the best
  site and a minimum radius below 75% of the
  moving family's diameter on average, testing
  $r-.75D$.
- Expect both minimum length and $h$ to grow
  from 256 to 1,024 on paired survivors. Expect
  a falling fraction $h/n$. Try the 1.486
  old-distance multiplier for $g$, $r$, the
  original observer radius and $h$, with
  absolute mean paired error plus three standard
  errors below 10% of the observed mean.
- Predict more than 80% of surviving signs can
  still be read after excluding every old site.
  Predict a gain over complete turnover of the
  moving family above 20 percentage points.
  Expect over half of survivors attain the
  unrestricted minimum length on new sites
  alone, and a strictly higher failure to attain
  it than under equally numerous random exclusions.
  Report costs conditional on retaining access
  as descriptive only.

Test signed margins with three graph standard
errors in each group. A constant sample warrants
a count only. No adjustment of forecasts on
unfavorable results. Check IDs 3646–3653 through
age 64 and 3654–3657 through 1,024 on CPU and
both GPUs. For small cases compare with independent
root searches, including both masks. Compare
unchanged measurements with the earlier executable
on the same IDs. Use larger timing IDs 3658–3661
if needed. Freeze group sizes starting at 152000
before running. No growth past the final crossing
in this comparison.

## Methods and validation

Build the two parity copies of each site. Run
integer breadth-first searches from copy zero
of each marked endpoint and reduce the resulting
distances by the [endpoint identity](ball.md).
Batch searches when necessary. For each exclusion,
use ordinary serial searches in the potentially
disconnected allowed cover between the two even
ends of each remaining mark. One plus the best of
those distances is the shortest remaining length.
This follows by cutting a minimum circuit at the
mark. An absent path gives no candidate. Never
assign length zero to an actual reading.

[The code](ball_trials.cu) checks the original
record with the independent ordinary-graph tree
certificate at all sizes. At 300 sites or less,
check every root and compare both restricted
lengths against direct parity searches as well.
Recompute the [family diameters](fan_trials.md)
on all surviving signs. The 56 rows of unchanged
columns matched exactly. CPU and both GPU files
matched. Small checks took 1.15, .31 and 2.06 s.
Full checks took 1.62, .85 and 1.52 s using CPU,
RTX 3090 and RTX 4090 in that order. Final
numbers of marks on the four long controls ranged
from 4 to 123. No size or overflow failure.

Freeze 2,048 histories per group, 152000–154047
and 154048–156095. Use eight host workers per
card and power 16. Keep all registered thresholds
and analyze both groups separately.
