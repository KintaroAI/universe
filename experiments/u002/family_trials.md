# U-002a.06 · How much persistence does tracking the whole family buy?

## Protocol before trials

[L-055](../u005/unbounded.md) concerns eventual loss. Test
actual lifetimes and replacement frequencies at finite sizes.
Use [distinct changes](../u001/distinct_growth.md). Start
at one. At the first crossing of 1,024 sites choose 32
triangles uniformly without replacement from those present
using stream `(69, ID, 0)`. Accept overlap. If fewer occur,
use all and report the shortfall. Record the fraction of
worlds with none. A detector can be destroyed on its next
move. No further selection or planting.

For each triangle, compare a single [switching record](tracks.hpp)
using the fair latent parent to the [whole family](descendants.md).
Keep all possible histories of role changes. Exact duplicates
with equal future behavior can be combined for existence
claims. Record whether a descendant has switched all three
roles via splits and has no original corner. Also record
the less restrictive test of simply having no original
corner. Do not count the removal of a corner in a merger
as a split. Do not discard visits below the detection size.

1. Record survival and whether replacement ever occurred by
   first arrivals at 4,096, 16,384 and 65,536. Include every
   initial triangle in each denominator. The single track
   is a member of the whole family while alive. Require
   this pathwise inclusion. Predict a positive difference
   exceeding three graph standard errors for survival at
   16 times detection and for ever fully turning over by
   64 times detection. Expect **less than 10%** of whole
   families to turn over by that point, with a margin of
   three errors. The old 10% theorem applies to a different
   sampling and tracking convention.
2. On the same graph also test [the local restriction](face_rule.md)
   **only from detection onward**. Copy the entire sampler
   and random streams at detection. Before committing to this
   intervention, check that these graphs admit the restricted
   dynamics and that every subsequent state allows a vote.
   If a guarantee is unavailable keep this comparison off and
   log why. A separate comparison from initialization belongs
   to U-002b.03. Do not suppress failed or stuck histories.
3. Use excluded IDs 3070–3077 for implementation checks and
   timing. Compare direct inspection of graph outputs to the
   event tracker, including ambiguous erasures and splits.
   Use 512 worlds per cohort, IDs 28000–28511 and
   28512–29023. Keep the established cap of eight times
   the final size for distinct sampling from one. Withhold
   a pass if any crossing fails or a cohort lacks coverage
   in more than 5% of worlds. Use paired contrasts per world,
   sample standard deviations divided by the square root
   of world count, no pooling. No claim of permanent matter,
   recovery after damage, or physical time from these tests.

## Validation and intervention decision

The [activity proof](face_rule.md) guarantees a legal change
after every detection crossing, even on the unrestricted
graphs. Keep the intervention. Use the eight-times cap on
total steps through both periods. No change to the graph at
detection. Reject an entire proposal when the restriction
fails. The restricted branch reuses the state of each stream,
including the thinning stream.

[The global integer check](test_face.cpp) agreed with
[the local restriction](face.hpp) on 8,666 birth and 2,241
death proposals. It blocked 4,223 and 407 respectively.
Disabling the restriction reproduced the existing distinct
trajectory. The first validation build omitted the earlier
detector's inspection macro. Enabled it for the reference
build. [Actual output inspection](family.cpp) then matched
all indexed updates for 3070–3077 through 4,096 in both
copies. The full eight-ID timing to 65,536 was 4.92 s with
four CPU workers. The [analysis](analyze_family.py) checks
record counts and ledger identities before comparisons.
The family state consists of the ordered triple and three
bits recording switches. Only identical states for the
same initial sample are combined.

## Results

All worlds supplied all 32 triangles and reached every
size. In the original dynamics, taking every possible
descendant significantly improved both registered outcomes.
Even then fewer than one in a hundred families ever replaced
all three corners by the deadline. **The feedback intervention
changed that fraction to about 39%.** Both predictions
for the intervention passed. The rule was imposed at a
particular size in these histories. This cannot establish
self-formation from one quantum under a single rule.

Each entry is a percentage of initial samples, mean ± one
standard error over 512 worlds. Live is measured at 16,384.
Ever and present require complete replacement by or at
65,536 respectively. Present requires the fully replaced
member to be alive at that crossing.

| First ID | Rule after 1,024 | Single live | Family live | Single ever | Family ever | Family present |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 28000 | Original | 1.15 ± .09 | 2.01 ± .11 | .085 ± .023 | .63 ± .06 | .067 ± .020 |
| 28000 | Restricted | 39.84 ± .36 | 80.78 ± .32 | 7.28 ± .20 | 38.67 ± .37 | 35.78 ± .37 |
| 28512 | Original | 1.27 ± .09 | 2.31 ± .11 | .061 ± .019 | .60 ± .06 | .061 ± .019 |
| 28512 | Restricted | 39.82 ± .39 | 81.30 ± .31 | 7.10 ± .20 | 38.57 ± .38 | 35.63 ± .38 |

In confirmation the paired advantage of the unrestricted
family over one trajectory was 1.044 ± .075 percentage
points in survival and .543 ± .057 in turnover. The
effect of the restriction on families was 78.99 ± .34
and 37.97 ± .38 points respectively. Counting only the
absence of original corners gave .60% and 38.98% in the
two confirmation arms. At the last crossing .31% and
81.24% of families still had any member.

| First ID | Rule | Changes | Deaths | Internal redraws | Forbidden births / deaths |
| --- | --- | ---: | ---: | ---: | ---: |
| 28000 | Original | 37,236,740 | 1,841,410 | 11,921,798 | 0 / 0 |
| 28000 | Restricted | 139,449,690 | 52,947,885 | 1,776,443,525 | 1,463,137,741 / 18,066 |
| 28512 | Original | 37,231,920 | 1,839,000 | 11,914,542 | 0 / 0 |
| 28512 | Restricted | 139,482,436 | 52,964,258 | 1,775,547,437 | 1,462,189,970 / 18,318 |

The difference in accepted changes to reach equal sizes
matters. Longer histories create more opportunities for
turnover. No conclusion about the same elapsed internal
time follows from this comparison.

### Reproduction

From `experiments/u002` with g++-12 and Python 3.12.3,
integer trajectories and float64 analysis. NAS
`experiments/U-002a.06/`. Frozen code `16d26a9`. The
cohorts ran in 59.64 and 57.63 s with 40 CPU workers.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-002a.06
b=$w/bin
v=$w/validation
mkdir -p "$b" "$v"
g++-12 -std=c++17 -O3 -Wall -Wextra -Werror test_face.cpp -o "$b/test_face"
"$b/test_face"
for name in normal check; do
  opt=""
  if [ "$name" = check ]; then opt=-DCHECK_FAMILY; fi
  g++-12 -std=c++17 -O3 -Wall -Wextra -Werror -fopenmp $opt family.cpp -o "$b/$name"
  OMP_NUM_THREADS=4 "$b/$name" 3070 3078 12 0 > "$v/$name.csv"
done
cmp "$v/normal.csv" "$v/check.csv"
OMP_NUM_THREADS=4 "$b/normal" 3070 3078 16 0 > "$v/long.csv"
for first in 28000 28512; do
  time OMP_NUM_THREADS=40 "$b/normal" "$first" "$((first+512))" 16 0 > "$w/$first.csv"
  python3 analyze_family.py "$w/$first.csv" "$first" 512 0
done
~~~
