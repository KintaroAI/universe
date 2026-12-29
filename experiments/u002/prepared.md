# U-002b.03 · Does protection require a prepared polygon?

## Protocol before histories

Run [the local restriction](face_rule.md) from initialization.
Keep the 32 uniformly drawn triangles at the first crossing
of 1,024 sites and both of the [family detectors](family_trials.md).
Compare a singleton to a bare triangle, testing distinctly
different components. No external damage in this comparison.
Continue to 4,096, 16,384 and 65,536 sites. The simulation
counter is the cost of reaching a size. No calibrated clock
has yet been demonstrated on a protected edge.

### Predictions

- In both arms require agreement with $T=m-n+1$ at every
  crossing. Every proposed recovery in this component should
  satisfy the additional restriction. For the polygon all
  families must survive at every crossing. A single
  disagreement stops interpretation.
- From a singleton expect that by 65,536 at least half the
  initial families are still present and more than a tenth
  have achieved full turnover at some time. Require each
  margin to exceed three graph standard errors. Expect that
  the fraction **currently** represented by a fully replaced
  member exceeds 10% by that same margin. The 10% benchmark
  is a decision threshold carried over from U-002a.06.
  The estimand gives a family credit even if different
  branches made different substitutions. At least one
  descendant must satisfy all conditions on its own.
- Does protection reduce to selecting a parent? Compare
  a single marked triangle with the whole family. Predict
  lower single-track survival at the last crossing by three
  graph errors in each arm. Expect **some** failure of full
  replacement even in the protected polygon, at least 10%
  of families with the same error margin.
- Use IDs 3078–3085 for cost and controls. Before opening
  either production cohort compare the direct and indexed
  trackers in each arm. Use the same cap of $8h$ through
  $h=65{,}536$ including initialization. If a validation
  run misses, preserve that failure and add a second
  budget before production. Freeze the sample count based
  on cost. A production miss withholds a joint pass on
  that cohort. Retain all outputs and report incomplete
  coverage. No equivalence with physical matter follows
  without an independent recovery test.

## Cost failure and second budget

All eight excluded validation runs in each arm missed
65,536 sites by 524,288 changes. The singleton runs
reached 18,925–37,525 sites at the cutoff. No polygon
even reached 16,384. The [original rejection implementation](face.hpp)
took 17.45 and 20.02 s per group of eight with four
workers. Indexed and direct trackers agreed through 4,096.
The finite hitting theorem offers only a quadratic budget.

Keep those failures. To reach the same population, switch
to a faster proposal distribution with the **same exact
votes**. Use one ticket per link for a single common choice,
one per oriented link for possible erasure and the usual
sharing choices on uncovered links. Thin duplicate erasures
and the pair as before. Choose the acting parent fairly on a
common birth. Verify proposal multiplicities against complete
counts and the restricted vote census. Recheck direct tracking.
Allow 256 times 65,536 changes in the singleton arm and
1,024 times 65,536 in the polygon arm. These are computational
ceilings. Do not count either as a guarantee of arrival.
Use separate IDs 3086–3089 for timing and correctness. Record
all misses. Freeze the sample size after timing. Reuse these
same caps for both production cohorts.

## Frozen allocation

The [fast proposal census](test_fast_face.cpp) agreed on
628,523 birth votes and 301,209 death votes, covering
202,246 units of raw uncovered weight. The [optimized
sampler](fast_face.hpp) uses graph keys `(71, ID, 0/4/8)`
and retains the distinct tie stream `(60, ID, 16)`.
The detector key is unchanged. Reference inspection and
indexed records matched on the four new validation IDs
through 4,096. At the second caps all four arrived in
both arms, in 9.97 and 63.10 seconds for singleton and
polygon with four simultaneous workers. Polygon histories
used about six times as many changes.

Use 256 singleton histories per cohort, IDs 30000–30255
and 30256–30511. Use 64 polygon histories per cohort,
IDs 31000–31063 and 31064–31127. Require at least 95%
of each cohort to supply samples and use the graph-level
statistics and checks of U-002a.06. These comparisons use
different sets of histories. Keep the original tests despite
small turnover fractions on the timing IDs. No threshold
changes or extra histories after a miss.

## Results

**Protection from the start preserved almost every family
but missed both turnover thresholds.** In the confirmation
singleton sample the full turnover fraction was 5.48%.
In the polygon it was .34%. At the same final size the
[late intervention](family_trials.md) had produced 38.57%.
That intervention preserved a different initial graph.
The comparison cannot isolate a single cause of the gap.

All histories reached 65,536 within the second budgets.
All supplied 32 triangles. Every tested crossing retained
$J=0$ and every proposed inverse passed the additional
test. Entries below are percentages ± one standard error
over worlds, including every triangle at detection. Ever
and present require all three split switches and no
original corner. Here they agreed at the final crossing.

| First ID | Start | Worlds | One live | Family live | One ever | Family ever and present |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 30000 | One | 256 | .74 ± .10 | 99.80 ± .05 | .34 ± .07 | 5.79 ± .28 |
| 30256 | One | 256 | .89 ± .11 | 99.73 ± .05 | .46 ± .08 | 5.48 ± .28 |
| 31000 | Triangle | 64 | 0 | 100 | 0 | .39 ± .13 |
| 31064 | Triangle | 64 | 0 | 100 | 0 | .34 ± .12 |

The one-record disadvantage in survival passed by a wide
margin in all arms. All 128 polygon worlds kept every
family exactly as predicted. They failed to replace more
than 99% of them even after millions of changes. In the
singleton confirmation cohort, relaxing the turnover
test to just the absence of old corners yielded 5.51%.

| First ID | Changes | Deaths | Internal redraws | Rejected link tickets | Maximum changes | Wall seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 30000 | 545,906,538 | 264,564,789 | 1,137,003,048 | 279,763,935 | 3,159,585 | 138.13 |
| 30256 | 550,037,646 | 266,630,343 | 1,145,496,629 | 281,881,453 | 3,072,031 | 122.04 |
| 31000 | 909,518,752 | 452,662,320 | 1,831,318,395 | 456,768,594 | 15,964,481 | 267.63 |
| 31064 | 909,630,302 | 452,718,095 | 1,831,699,890 | 456,860,861 | 16,356,193 | 212.17 |

### Reproduction

From `experiments/u002` use g++-12 and Python 3.12.3, the
[family tracker](family.cpp) and [analysis](analyze_family.py).
NAS `experiments/U-002b.03/`. Production code `228ba95`.
The first excluded set uses the original sampler in the
[previous commands](family_trials.md#reproduction) with
IDs 3078–3085 and mode 1 or 2. It failed the first cap.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-002b.03
b=$w/bin
v=$w/validation
mkdir -p "$b" "$v"
g++-12 -std=c++17 -O3 -Wall -Wextra -Werror test_fast_face.cpp -o "$b/test_fast_face"
"$b/test_fast_face"
for name in fast direct; do
  opt="-DFAST_FACE"
  if [ "$name" = direct ]; then opt="$opt -DCHECK_FAMILY"; fi
  g++-12 -std=c++17 -O3 -Wall -Wextra -Werror -fopenmp $opt family.cpp -o "$b/$name"
  for arm in 1 2; do
    OMP_NUM_THREADS=4 "$b/$name" 3086 3090 12 "$arm" > "$v/$arm-$name.csv"
  done
done
for arm in 1 2; do
  cmp "$v/$arm-fast.csv" "$v/$arm-direct.csv"
  OMP_NUM_THREADS=4 "$b/fast" 3086 3090 16 "$arm" > "$v/$arm-timing.csv"
done
for first in 30000 30256 31000 31064; do
  if [ "$first" -lt 31000 ]; then
    arm=1; n=256; workers=24
  else
    arm=2; n=64; workers=16
  fi
  time OMP_NUM_THREADS="$workers" "$b/fast" "$first" "$((first+n))" 16 "$arm" > "$w/$first.csv"
  python3 analyze_family.py "$w/$first.csv" "$first" "$n" "$arm"
done
~~~
