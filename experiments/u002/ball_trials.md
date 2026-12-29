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

## Results

**Turnover of the measurement can look much
better than turnover of a tracked family.**
At age 1,024, 3,848 of 4,096 signs were still
present. In 3,809 of those worlds a circuit
using new sites alone could read the sign,
compared with 751 in which **all** sites on
the tracked family were new. Yet only **ten**
of the 3,848 admitted a reading in any ball
of radius four, even using all sites. Static
replacement and local accessibility diverge.

![The proportion with a reading on new sites grows towards one as the proportion with a radius-four reading falls towards zero. The best radius rises from two to twelve.](ball_trials.png)

Each cell lists the two groups in order. Counts
and means after excluding sign loss use all
worlds with a surviving sign at that crossing.

| Age | Surviving | Any ball of radius 4 | Read on new sites | Attain old optimum there | Entire family new |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 2,048 / 2,048 | 2,048 / 2,048 | 0 / 0 | 0 / 0 | 0 / 0 |
| 4 | 1,929 / 1,934 | 1,918 / 1,922 | 98 / 103 | 10 / 10 | 2 / 3 |
| 16 | 1,925 / 1,924 | 1,337 / 1,340 | 1,172 / 1,213 | 149 / 144 | 40 / 39 |
| 64 | 1,925 / 1,924 | 354 / 366 | 1,692 / 1,707 | 482 / 478 | 104 / 110 |
| 256 | 1,925 / 1,923 | 42 / 48 | 1,866 / 1,855 | 937 / 963 | 222 / 219 |
| 1,024 | 1,925 / 1,923 | 6 / 4 | 1,911 / 1,898 | 1,375 / 1,379 | 383 / 368 |

### Exclusions, size and reach

All registered comparisons passed. ± indicates
one standard error over independent worlds.
Final survival was 93.99 ± .53% and 93.90 ± .53%.
Final access on new sites conditional on survival
was 99.27 ± .19% and 98.70 ± .26%, an advantage
of 79.38 ± .92 and 79.56 ± .92 percentage points
over complete turnover of the family.

New sites attained the unrestricted minimum in
71.43 ± 1.03% and 71.71 ± 1.03%. With uniformly
chosen exclusions of equal count, 1,924 and 1,923
retained access and **1,895 in each group**
still attained the optimum. The paired differences
in failure to achieve it were 27.01 ± 1.07 and
26.83 ± 1.06 percentage points. Among those
retaining access, old exclusions added .74 ± .04
and .75 ± .04 links on average. Random exclusions
added .027 ± .006 and .030 ± .007 links. Neither
intervention changed any graph update.

| Final mean | 152000 | 154048 |
| --- | ---: | ---: |
| Shortest detecting length | 25.14 ± .14 | 25.14 ± .15 |
| Minimum reading radius | 12.32 ± .07 | 12.32 ± .07 |
| Radius at the carried record | 14.63 ± .08 | 14.67 ± .09 |
| Diameter of the family | 22.44 ± .14 | 22.33 ± .15 |
| Sites on a shortest circuit | 39.60 ± .47 | 39.25 ± .47 |
| Sites within one link of optimum length | 97.61 ± 1.28 | 96.73 ± 1.26 |
| Sites at optimum radius | 67.67 ± 1.17 | 68.43 ± 1.16 |
| Sites within one extra radius layer | 302.90 ± 4.45 | 302.82 ± 4.47 |

Radius eight admitted at least one reading in
207 and 221 final worlds. The penalty at the
carried record was 2.32 ± .05 and 2.35 ± .05
links. Three quarters of family diameter exceeded
the optimal radius by 4.51 ± .08 and 4.43 ± .08.
The last quadrupling added 7.63 ± .06 and
7.65 ± .06 to the minimum length and 31.73 ±
1.31 and 32.84 ± 1.24 near-optimal sites. Their
share fell .249 ± .005 and .238 ± .005 percentage
points. Both length and reach grew together in
these snapshots. Neither limit is decided by
the observed range.

| Forecast from 256 | Error and score, 152000 | Error and score, 154048 |
| --- | ---: | ---: |
| Minimum length | +.89 ± .06, 4.18% | +.84 ± .05, 4.01% |
| Minimum radius | +.33 ± .03, 3.39% | +.29 ± .03, 3.09% |
| Record radius | −.12 ± .03, 1.48% | −.10 ± .03, 1.35% |
| Near-optimal sites | +.29 ± 1.54, 5.02% | −1.78 ± 1.43, 6.29% |

The [1.486 distance multiplier](../u001/distinct_growth.md)
passed the 10% score in each row, with bias still
visible. It describes a finite interval. It has
no established value as a physical expansion law.

### Reproduction

Frozen `b7cd5b6`, g++-12, CUDA 12.0, Python 3.12.3
and matplotlib 3.11.2. Integer paths, double
precision [means and errors](analyze_ball_trials.py).
NAS `experiments/U-002a.15/`. Queues took 187.59
and 139.24 s including file checks, analyses 2.89
and 1.57 s. The RTX 3090 took 971 and 987 IDs,
the 4090 took 1,077 and 1,061. All targets and
checks passed. Totals were 151,354,958 and
151,491,108 changes, of which 7,482,151 and
7,481,618 were erasures. Additional internal
redraws were 48,451,502 and 48,504,657. Use
fresh directories from `experiments/u002`.

~~~sh
mountpoint -q /data || exit 1
root=/data/universe/experiments
w=$root/U-002a.15
b=$w/bin; v=$w/validation
mkdir -p "$b" "$v"
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra ball_trials.cu -o "$b/ball_trials"
mkdir "$v/control-small" "$v/control-full"
old="$root/U-002a.12/bin/fan_trials"
time OMP_NUM_THREADS=8 "$old" 3646 3654 12 "$v/control-small" cpu
time OMP_NUM_THREADS=4 "$old" 3654 3658 16 "$v/control-full" cpu
for tag in small full; do
  if [ "$tag" = small ]; then
    opts="3646 3654 12"; export OMP_NUM_THREADS=8
  else
    opts="3654 3658 16"; export OMP_NUM_THREADS=4
  fi
  for card in cpu 3090 4090; do
    d="$v/$tag-$card"
    mkdir "$d"
    if [ "$card" = cpu ]; then
      "$b/ball_trials" $opts "$d" cpu
    else
      uuid=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader | awk -F, -v c="$card" '$2 ~ c {print $1}')
      CUDA_VISIBLE_DEVICES=$uuid "$b/ball_trials" $opts "$d" gpu
      diff -rq "$v/$tag-cpu" "$d"
    fi
  done
done
python3 analyze_ball_trials.py check "$v"
for first in 152000 154048; do
    date -u
    time OMP_NUM_THREADS=8 bash ../u001/run_fair.sh "$b/ball_trials" "$w/$first" "$first" 2048 16
    time python3 analyze_ball_trials.py "$w/$first" "$first" 2048 16 > "$w/$first.txt"
    date -u
done
python3 plot_ball_trials.py "$w" ball_trials.png
~~~

### Final CPU replay of exceptional histories

Repeated all final surviving cases with a
radius-four reading or no access on new sites,
plus all [fan cases](fan_trials.md) where a
nonzero old response required more than one
piece. Every recorded field at every crossing
matched the original GPU files byte for byte.
The [replay](replay_rare.py) took 3.88 s for
20 and 29 ball histories and two fan histories
in each group. From `experiments/u002` with
both production datasets available run

~~~sh
mountpoint -q /data || exit 1
OMP_NUM_THREADS=1 python3 replay_rare.py /data/universe/experiments
~~~
