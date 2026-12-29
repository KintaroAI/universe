# U-002a.12 · How much does shortcut repair recover?

## Protocol before simulated comparisons

Continue from a square chosen by the same [unmarked
detector](perimeter_trials.md) with the same graph and
choice streams. Use fresh worlds. Compare three policies
on the **same** changes.

- Stop on the first chord as before.
- Permit removing triangular detours if exactly one
  piece longer than three remains and that piece
  has no common hub. Stop at a further ambiguity.
- Keep the full [family](fan_repair.md), including
  distinct histories yielding the same circuit.
  Discard triangles and pieces with a common hub.
  Track the first genuine fork into two or more
  retained pieces. Record the first chord even if
  no piece survives.

### Old information

Use a separate [binary observer](holes.md), initialized
on the entire graph at detection. In a tree gauge
represent each old link as a linear form and keep
adding the consistency constraints at erasure. Record
the sum around the starting square. Reduce this
original row and the current row of each live piece
by the **same** constraints at every crossing.
Require the binary sum of current rows to equal the
reduced original. Also require odd total when the one
sign on $wx$ of the [previous study](perimeter_trials.md)
is still present. No assignment or row enters the
choice of an update or the decision to keep a piece.

When the original row has not reduced to zero,
ask if a single piece still gives that entire
response. Count whether **every** longest piece does.
Measure how many pieces are zero on **all** allowed
old assignments. A piece can be unfilled today and
still play no role in these tests. Do not mistake
a count of branches for old information.

### A test for spurious branches

Before simulation, start at consecutive rim members
$a,p,x$ and try these five legal changes. Slide on
$px$ sharing $a$ to give child $w$. Slide on $wx$
sharing $a$ to give child $y$. Insert $b$ on $ay$
sharing $p$, then insert $c$ on $ab$ sharing $p$.
Erase $w$ into $a$ restoring $ay$. Predict that there
are two unfilled daughters for an initial bare square.
Expect one to give zero against **every** initial
assignment and the other to give the original response.
Check the recipe also on a longer rim. Verify a
genuine two-piece information split separately.

### Eligibility, validation and forecasts

Use age 1, 4, 16, 64, 256 and 1,024 times detection
size. Include older records entering a piece again in
an erasure. At each crossing measure joint status
of all policies, current family size, total and
largest perimeters, unique membership, whole-graph
diameter of that union, fraction born after detection
and complete turnover. Turnover requires all members
of all active pieces born after detection. A lost
family counts zero. Keep the earlier caps, require
all targets and no rank or perimeter disagreement.

1. On validation IDs 3634–3641 through age 64 and
   3642–3645 through 1,024 compare every recorded
   field to CPU on both GPUs. Compare unmodified
   stop, sign and event fields with the original
   executable on identical graph streams. Include
   a deterministic reconstruction of chords with
   branching and known parity as well as random
   tests. Use checked integer arithmetic. Freeze
   sizes from 143000 in two consecutive groups
   before production.
2. By age 1,024 predict over 90% family survival,
   at least 20 percentage points of improvement
   over stopping on a chord, and survival above
   80% with triangle repairs alone. Test for
   positive additional gain from keeping all
   pieces. Require full turnover of the family in
   over 10% of all starts and more than with the
   original stopping policy.
3. Predict a nonzero original row in over 90% of
   starts. On those worlds predict at least one
   matching piece in over 95%, and agreement by
   every longest member in over 90%. Separately
   test whether over half of live families with
   **multiple** pieces have a piece with zero
   old response. Require 50 such families per
   group for this conditional prediction.
4. Test whether the earlier 1.486 distance multiplier
   also predicts the diameter of the entire family
   from 256 to 1,024. Try it for total perimeter
   too. Use paired final survivors, with the same
   10% score as previously. Use one observation
   per graph, at least 80% eligible in comparisons
   except the multiple-piece question, and three
   standard errors for each registered margin in
   both groups. Record failures and inadequate
   coverage. Constant samples give finite counts
   without a precision claim.

If actual branchings are scarce, report them and
keep the engineering decision distinct from the
exact impossibility of a general single-piece rule.
Test any larger size in fresh worlds after recording
the first results.

## Controls and allocation

[The five-change example](test_fan.cpp) worked at
lengths 4, 5, 8 and 17. The first two slides leave
$w$ off the rim touching $a,p,y$. The two insertions
give the segment $a,c,b,y$. Restoring $ay$ closes
a fresh square and a rim of the original length.
The link $by$ is uncovered. The other circuit has
untouched uncovered links. Yet if an old assignment
has value $t$ on $ap$, the link $by$ and restored
$ay$ both have value $t$, while $ac$ and $cb$ have
zero in the birth gauge. **The square always evaluates
to zero** against the old assignments. At initial
length four the two pieces tie. Reinitializing the
binary observer immediately before the erasure yields
two independent current responses. The date of the
measurement matters.

[Branch tracking](fan.hpp) shares the earlier
single-circuit steps until a loss. Only then are the
chords extracted and the new members computed. Keep
an integer excess ledger at every change. Compare
the entire [linear response](fan_trials.cu) at
every change for small checks, after every chord
and at each measurement for production. Check no
overflow and stop on any invalid dimension. Compute
distances on the original, unmodified graph.

[All 56 rows](analyze_fan_trials.py) matched on
the unaffected columns against the previous executable.
The seven earlier movement and count diagnostics
and both response and loss timing were checked on
each, plus membership size, new count, perimeter
changes and distances whenever the old policy
continued. Files on CPU, RTX 3090 and RTX 4090
matched exactly. The small tests took 1.17, .31
and 3.87 s including startup and I/O. The full-size
tests took .50, .55 and .51 s. Two of those four
had repaired a chord, none had multiple live pieces.

Freeze 4,096 worlds per group, 143000–147095 and
147096–151191, at power 16 (age 1,024). Use eight
workers per card. Preserve the 50-world minimum for
the multiple-piece prediction.

## Results

**Shortcut repair recovers most apparent losses.**
The same square and graph can look short-lived
or long-lived depending on which later circuits
count as continuations. All 8,192 worlds reached
the final crossing. There were no ledger or binary
response discrepancies. Percentages use one
independent graph per observation and ± one
standard error. All changes to survival are
paired in percentage points.

| At 1,024 times placement size | 143000 | 147096 |
| --- | ---: | ---: |
| Stop at first chord | 2,161 (52.76 ± .78%) | 2,188 (53.42 ± .78%) |
| Peel triangles only | 3,288 (80.27 ± .62%) | 3,317 (80.98 ± .61%) |
| All pieces | 3,891 (95.00 ± .34%) | 3,922 (95.75 ± .32%) |
| Gain over stopping | 42.24 ± .77 | 42.33 ± .77 |
| Gain over peeling | 14.72 ± .55 | 14.77 ± .55 |
| Family lives with no old site | 761 (18.58 ± .61%) | 745 (18.19 ± .60%) |
| Gain in that turnover over stopping | 7.81 ± .42 | 7.59 ± .41 |
| One chosen sign survives | 3,856 (94.14 ± .37%) | 3,884 (94.82 ± .35%) |
| Original row nonzero | 3,889 (94.95 ± .34%) | 3,914 (95.56 ± .32%) |

The forecast that the triangle policy alone clears
80% remains **inconclusive**. The lower limits
were 78.41% and 79.14%. All other registered
unconditional survival, gain, turnover and
nonzero-row margins passed. No policy added
feedback to the graph. The different measurements
are visible even on a single history.

### Which piece carries the old information?

In the first group there were 3,889 nonzero
original responses. In 3,887 at least one piece
gave that entire response. In 3,871 **every**
longest piece did. The corresponding figures
in the second group were 3,914, 3,912 and 3,895.
Matching rates were 99.949 ± .036% and 99.949 ±
.036%, respectively. Longest agreement rates
were 99.54 ± .11% and 99.51 ± .11%. Both
forecasts passed.

There were four exceptions to a perfect single
choice, IDs 145489, 145654, 148003 and 148264.
Each had two independent responses to old
assignments. Among the 595 and 599 multiple-piece
families, 595 and 598 had a piece responding to
**none** of the old assignments. The second
cohort passed the conditional margin. The first
had zero sample variance, so under the registered
rule we report its count without a precision
claim. At the endpoint two and eight surviving
families had zero initial response. These are
different kinds of failure. One can retain a
circuit without retaining its old information,
or retain the information only in combination.

### Size

| Age | Live families | Mean distinct sites | Mean whole-graph diameter |
| ---: | ---: | ---: | ---: |
| 1 | 4,096 / 4,096 | 4 / 4 | 2 / 2 |
| 4 | 3,904 / 3,931 | 6.96 / 6.93 | 3.21 / 3.18 |
| 16 | 3,892 / 3,923 | 12.22 / 12.20 | 5.55 / 5.57 |
| 64 | 3,891 / 3,923 | 21.73 / 21.70 | 9.21 / 9.19 |
| 256 | 3,891 / 3,922 | 38.95 / 38.90 | 14.58 / 14.54 |
| 1,024 | 3,891 / 3,922 | 70.25 / 70.23 | 22.35 / 22.27 |

Means use families alive at the stated age. The final
site means had errors .51 and .50. Final diameter
errors were both .10 links. Of these sites 97.74%
and 97.77% on average were born after placement.
Mean summed perimeter reached 70.74 ± .52 and
70.70 ± .51. The paired 1.486 diameter forecast
missed by −.69 ± .03 and −.66 ± .03 links. Scores
of 3.44% and 3.33% passed. For perimeter it missed
by −12.53 ± .16 and −12.58 ± .16, failing with
scores of 18.36% and 18.45%. The diameter is the
maximum distance between occupied sites using
routes anywhere in the full graph.

This survival test allows substantial physical
spread. A [membership bound](family_size.md)
rules out permanent confinement to a fixed number
of moving sites for this policy. Test what changes
when [choosing again anywhere](reselect.md).

### Reproduction

Frozen code `7844e2a`, CUDA 12.0, g++-12, Python
3.12.3. Graph, path and response measurements
use integers. Means and errors use double precision.
The earlier unmodified executable was from
[U-002a.10](perimeter_trials.md#reproduction).
NAS `experiments/U-002a.12/`. The two queues took
329.64 and 337.42 s including file checks. Separate
analysis took 13.29 and 6.18 s. The RTX 3090 took
2,037 and 2,032 histories, the 4090 took 2,059
and 2,064. Counts were 302,739,454 and 302,696,776
successful changes, including 14,966,783 and
14,964,388 erasures, with an additional 96,912,761
and 96,915,007 internal redraws. Use fresh output
directories from `experiments/u002`.

~~~sh
mountpoint -q /data || exit 1
root=/data/universe/experiments
w=$root/U-002a.12
b=$w/bin; v=$w/validation
mkdir -p "$b" "$v"
g++-12 -std=c++17 -Wall -Wextra -O3 -Werror -fopenmp test_fan.cpp -o "$b/test_fan"
"$b/test_fan"
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra fan_trials.cu -o "$b/fan_trials"
mkdir "$v/control-small" "$v/control-full"
old="$root/U-002a.10/bin/perimeter_trials"
OMP_NUM_THREADS=8 "$old" 3634 3642 12 "$v/control-small" cpu
OMP_NUM_THREADS=4 "$old" 3642 3646 16 "$v/control-full" cpu
for tag in small full; do
  if [ "$tag" = small ]; then
    opts="3634 3642 12"; export OMP_NUM_THREADS=8
  else
    opts="3642 3646 16"; export OMP_NUM_THREADS=4
  fi
  for card in cpu 3090 4090; do
    d="$v/$tag-$card"
    mkdir "$d"
    if [ "$card" = cpu ]; then
      "$b/fan_trials" $opts "$d" cpu
    else
      uuid=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader | awk -F, -v c="$card" '$2 ~ c {print $1}')
      CUDA_VISIBLE_DEVICES=$uuid "$b/fan_trials" $opts "$d" gpu
      diff -rq "$v/$tag-cpu" "$d"
    fi
  done
done
python3 analyze_fan_trials.py check "$v"
for first in 143000 147096; do
    date -u
    time OMP_NUM_THREADS=8 bash ../u001/run_fair.sh "$b/fan_trials" "$w/$first" "$first" 4096 16
    time python3 analyze_fan_trials.py "$w/$first" "$first" 4096 16 > "$w/$first.txt"
    date -u
done
~~~
