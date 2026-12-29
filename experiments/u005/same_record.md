# U-005a.24 · Can the same late record still see a local square?

## Protocol before testing

Four late returns could reflect a shortage of communication
opportunities in the [single-bit test](loop_bit.md).
At the delayed launch inspect the existing graph within
two links of the carrier. Find all incident links without
a common neighbor that belong to a simple four-cycle.
Choose one uniformly over eligible links sorted by
the other endpoint's identity, with key `(78, ID)`.
Put a fresh one there in a separate passive instrument.
This creates a valid nontrivial labeling on the same
graph. Both observers now start at the same site and
have the same waiting, transfer, handoff and broadcast
opportunities, for exactly the same changes. They differ
only in the assignment being probed. The old sign can
already have been erased. No requirement of statistical
independence of the two signs.

Use the first eligible birth after reaching 63 as above,
launch both probes at size multiple 64 and read at 256.
Keep both sets of deadlines. Report coverage over all
worlds. For the main comparison require a qualifying
local link and survival of both signs through the final
reading. Include all failures in a separate count of
successes over all worlds. Measure whether the two signs
give the same sum on at least one witness square, and
whether the old one is readable on any such square.

1. Forecast over 10% of starts eligible with both signs
   surviving. Among those expect fresh broadcast to beat
   old by over 20 percentage points, old broadcast below
   5% and fresh broadcast beating fresh selected contacts.
   Require three history standard errors for all four
   comparisons in both groups. Report if fewer than
   200 pairs qualify and withhold a pass.
2. Verify the square test against a direct walk enumeration
   with independent checks of triangle incidence at
   the root. Compare delayed measurements to the original
   instrument for identical IDs 3252–3267, then reserve
   3268–3299 for repetition. Freeze 2,048 worlds per group,
   IDs 61000–63047 and 63048–65095. No reuse of earlier
   production worlds. Use the same order and random
   streams as U-005a.23. Do not assign a result to a
   rejected pairing beyond the stated coverage statistic.

## Exact check and failure conditions

On an edge $hx$ incident to the current record $h$,
exclude any common neighbor. Check every neighbor $z$
of $x$ other than $h$ for a neighbor $y$ linked to $h$
with $y\ne x$. This lists all witnesses $h,x,z,y,h$.
The assigned one on $hx$ makes each of these odd with
all triangle sums zero. Local adjacency lists suffice.
The [program](loop_bit.cpp) also tests all choices by
walking in the opposite direction and trying every
live vertex as an intermediate. It compares the entire
candidate set and old odd-sum flags, distinguishing
matching the new one on **some** witness from matching
the entire labeling. If the old sign has been lost
there is no old sum to compare. The original output
columns must remain byte-identical with and without
the control. IDs 3252–3267 passed in .106 s with
eight CPU workers. No protocol changes.

## Results

**The observer still had opportunities to read a local
sign.** In 1,395 matched confirmation histories it read
670 fresh signs by broadcast but only four older ones.
Three histories yielded both. All four forecasts passed
in both groups. This test changes the support of the sign
as well as its age. It cannot attribute the difference
to age alone.

| First ID | Starts | Eligible link | Old sign survives | Fresh survives | Both survive |
| --- | ---: | ---: | ---: | ---: | ---: |
| 61000 | 2,048 | 1,551 | 1,933 | 1,522 | 1,424 |
| 63048 | 2,048 | 1,542 | 1,926 | 1,494 | 1,395 |

At launch, 1,452 and 1,441 records had both an eligible
link and a live old sign. In each group just **one**
old sign was odd on any witness square. In both cases
the chosen link had such a witness too. This helps
explain why the same local test treats the signs so
differently. It also suggests how to [test the role
of length directly](return_length.md).

| First ID | Denominator | Old selected | Old broadcast | Fresh selected | Fresh broadcast | Both broadcasts |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 61000 | 2,048 | 1 | 10 | 84 | 709 | 6 |
| 61000 | 1,424 | 0 | 8 | 77 | 654 | 6 |
| 63048 | 2,048 | 0 | 4 | 93 | 725 | 3 |
| 63048 | 1,395 | 0 | 4 | 84 | 670 | 3 |

The second line per group restricts to pairs with both
signs surviving. The two paired broadcast advantages of
fresh over old were 45.37 ± 1.33 and 47.74 ± 1.34
percentage points. The corresponding advantages of
broadcast over selected links on the fresh signs were
40.52 ± 1.30 and 42.01 ± 1.32 points. Errors are one
standard error across the paired worlds.

### Reproduction

[Implementation](loop_bit.cpp) and [analysis](analyze_same_record.py)
frozen at `3dafc4f`. The 32 withheld paired controls
passed in .177 s including all square and gauge checks.
Unpaired columns matched the earlier executable exactly.
Integer histories and float64 analysis with g++-12 and
Python 3.12.3. Runs took 1.98 and 1.91 s on 36 CPU
workers each. Totals 37,895,962 and 37,863,372 changes,
1,892,749 and 1,890,278 erasures, 12,195,980 and
12,180,741 redraws. NAS `experiments/U-005a.24/`.
Run from `experiments/u005`.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-005a.24
mkdir -p "$w"/{bin,validation}
g++-12 -std=c++17 -Wall -Wextra -O3 -fopenmp -Werror loop_bit.cpp -o "$w/bin/loop_bit"
git show 32676e3:experiments/u005/loop_bit.cpp > "$w/validation/original.cpp"
g++-12 -std=c++17 -I. -O3 -fopenmp "$w/validation/original.cpp" -o "$w/bin/original"
export OMP_NUM_THREADS=8
for first in 3252 3268; do
  end=3300
  if [ "$first" = 3252 ]; then end=3268; fi
  "$w/bin/original" "$first" "$end" > "$w/validation/$first.old"
  "$w/bin/loop_bit" "$first" "$end" validate > "$w/validation/$first.csv"
  cut -d, -f1-11 "$w/validation/$first.csv" | cmp - "$w/validation/$first.old"
done
for first in 61000 63048; do
  time OMP_NUM_THREADS=36 "$w/bin/loop_bit" "$first" "$((first+2048))" pair > "$w/$first.csv"
  python3 analyze_same_record.py "$w/$first.csv" "$first" 2048
done
~~~
