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
