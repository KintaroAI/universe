# U-005a.22 · Can one local record actually read a persistent loop?

## Protocol before checks and histories

Return to [distinct changes from one](../u002/holes.md)
without protection. The previous loop tests allowed a
snapshot of the entire graph. The [strip](strip_relay.md)
shows why a route on that graph might never carry a signal.
Test whether directed paths through the *actual sequence
of changes* can return different binary sums to one record.
The trial is generous. Allow parallel copies, indefinitely
long memory, and a record handed to the surviving parent
on erasure. No change depends on any message.

At 63 sites choose one uniform live site by the extra key
`(76, ID)`. Place a single zero message there. Add link
labels modulo two while copying. A message can wait at
any surviving site. Compare [selected transmission](relay.hpp)
and broadcast as before. Each participant can send to
each allowed output in that change. Forward both possible
parities when both are present. Do not send a second
time during that change.

For each still-consistent old assignment, the local
question is whether both parities have reached the record.
Measure how many independent linear comparisons these
arrivals provide over that space of assignments. Separately
pool comparisons made at **any** site at any prior event.
Pooling requires an outside archive. It need not be available
at the original record. Compare both to the static rank.

1. Derive an exact propagation rule using a representative
   route and the span of differences between routes. Show
   independence of label gauge and containment of selected
   comparisons in broadcast using the same carrier tie
   choices. Check every site against direct route sets on
   tiny worlds. Include a positive square with a loop of
   deliveries and loss under an incompatible erasure.
   Withhold fresh IDs for verification.
2. Return to the size multiples 1, 4, 16, 64 and 256 under
   the same graph keys and cap. Require all worlds to arrive.
   Report zero initial or surviving ranks. Use ratios to
   positive **initial** rank, including zero delivery.
   Use two groups of 512 histories, IDs 56000–56511 and
   56512–57023, timing IDs 3172–3179 and additional small
   validation IDs 3180–3211. Do not reuse timing IDs to
   support a forecast.
3. At 16,128 sites predict retention over 90%, under 10%
   readable at the source by selected links, more readable
   there by broadcast, and a larger rank in the outside
   archive than at the source for both instruments.
   Require three history standard errors on each contrast
   in each group. Also test whether broadcast alone recovers
   at least **half** at the source. Treat that as a separate
   proposed capability and preserve any failure. Never infer
   a law of wave motion from a passive label experiment.
   A negative result here cannot rule out later arrival.

## An exact finite observer calculation

Use the pre-change values from [the binary observer](../u002/holes.hpp).
A route ends with a linear form in the original bits.
Waiting at a vertex costs zero. For a split take the
surviving parent $v$ as reference. At $v,x,y$ the costs
to that reference are $0,a_{vx},a_{vy}$. For the child
the cost is zero, by the choice of gauge in the birth
formula. For an erasure, write $w$ for the removed site,
$v$ for the chosen survivor, $x$ for the restored other
end, $y$ for the third participant. The respective costs
at $v,w,x,y$ are $0,a_{vw},a_{vw}+a_{wx},a_{vy}$.
Omit missing sites. Using the erased site as the reference
gives identical transfer sums on admissible assignments
by the triangle equation on $v,w,y$. The new link has
the required sum too. At a singleton the new link has
zero cost. Selected transmission uses only the transferred
ends and child in a split, or $v,w$ with output $v$ in
a death. Broadcasting uses all indicated sites with
output at every survivor and newborn involved.

For each output collect every input route plus the input
and output costs, adding modulo two. Other sites keep
their routes. A change of gauge at an intermediate vertex
cancels between arrival and departure. Changes at the
initial or final vertex shift all routes by the same
amount. Thus the differences evaluated at one site are
independent of the gauge. The selected route set is a
subset of the broadcast set by induction with the same
tie decisions. The record follows a valid route too.

### Keeping just what can be compared

For a nonempty set keep one actual value $b$ and the
linear span of every $p+b$ for values $p$ in it. Shifting
a set by a cost shifts only $b$. A union takes the two
old spans and adds the difference of the two representatives.
Every new difference decomposes that way. Every generator
is a difference in the union. Thus this rule gives exactly
the rank of possible comparisons, even when most elements
of the affine span are unreachable as single paths.

Add each new comparison space to an outside archive. At
a checkpoint evaluate both source and archive **modulo**
all consistency equations accumulated so far. The rank
increase when the comparison rows are appended to those
equations counts independent comparisons. A later equation
can remove a comparison. Since the source never loses a
waiting path except when it is carried to the survivor,
a readout rank cannot decrease by more than the simultaneous
loss of admissible dimension. The same holds for the archive.
One choice of actual binary labels might display just one
parity difference. The rank counts independent responses
across all admissible choices. It does not endow an observer
with an arbitrary number of physical memory bits.

### Implementation checks

[Explicit sets](loop_read.cpp) retain every distinct
reachable form in short histories and use a different
star center on death. A comparison of raw representatives
initially failed. Two routes round the same triangle
can differ by an equation. Corrected the check to require
a matching **actual** representative and equality of the
whole comparison spaces modulo the current equations.
No trajectory or delivery changed. Checked every site
and archive at 518 changes on the square controls and
IDs 3172–3179. This included 5,511 positive site checks
and two losses. The four positive square splits circulate
around its four original edges. A separate one-insertion
square demonstrates the incompatible erasure. The timing
histories took 1.35 s on four workers. They brought
selected readout close to the 10% threshold. Keep the
original test. There is a hard error if more than 64
initial free cycle coordinates are needed.

## Results

The withheld direct checks agreed at 2,054 changes,
36,311 positive site comparisons and four losses,
including fixtures. All histories reached the deadlines.
Every world had positive rank at each reading.
All registered comparisons passed twice. A single
broadcast record had access to over half the initial
rank by 16,128 sites. The selected links alone fell
far short. Pooling results over all sites would have
given a very different answer.

Percentages are fractions of initial rank per world,
then mean ± one standard error over 512 independent
worlds. E uses the selected edge, B uses all participants.
Every readout was zero at the initial placement.

| First ID | Multiple | Static | E at source | B at source | E pooled | B pooled |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 56000 | 4 | 98.36 ± .10 | .19 ± .04 | 4.29 ± .26 | 1.35 ± .12 | 19.20 ± .72 |
| 56000 | 16 | 98.27 ± .11 | 1.46 ± .12 | 21.91 ± .72 | 13.17 ± .56 | 67.86 ± 1.04 |
| 56000 | 64 | 98.27 ± .11 | 4.06 ± .21 | 42.14 ± .95 | 33.18 ± 1.04 | 89.57 ± .74 |
| 56000 | 256 | 98.27 ± .11 | 6.54 ± .28 | 58.76 ± .99 | 51.03 ± 1.24 | 95.64 ± .45 |
| 56512 | 4 | 98.17 ± .11 | .13 ± .03 | 3.43 ± .21 | 1.38 ± .12 | 17.10 ± .67 |
| 56512 | 16 | 98.05 ± .11 | 1.31 ± .12 | 19.10 ± .64 | 12.36 ± .56 | 66.08 ± 1.07 |
| 56512 | 64 | 98.03 ± .11 | 3.62 ± .20 | 39.73 ± .93 | 30.79 ± .99 | 89.24 ± .71 |
| 56512 | 256 | 98.03 ± .11 | 6.09 ± .27 | 55.49 ± .97 | 48.80 ± 1.20 | 95.47 ± .42 |

In confirmation the same original site still carried
the record in 478 worlds. At the last crossing 379
records could distinguish at least one bit on selected
links, 508 by broadcast. Only three reached full surviving
rank by broadcast. The paired source advantage of broadcast
was 49.40 ± .92 percentage points. An observer starting
at that late time has no such history for free.

### Reproduction

[Program](loop_read.cpp), [analysis](analyze_loop_read.py)
at `bf2a142`, g++-12, Python 3.12.3. Integer updates,
float64 summaries. NAS `experiments/U-005a.22/`.
Wall times 2.46 and 2.53 s. The cohorts used 9,174,038
and 9,171,200 changes including 458,507 and 457,088
merges, with 2,950,121 and 2,954,376 internal redraws.
From `experiments/u005` run

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-005a.22
mkdir -p "$w"/{bin,validation}
g++-12 -std=c++17 -Wall -Wextra -O3 -fopenmp -Werror loop_read.cpp -o "$w/bin/loop_read"
"$w/bin/loop_read" 3172 3180 test
"$w/bin/loop_read" 3180 3212 test
OMP_NUM_THREADS=4 "$w/bin/loop_read" 3172 3180 > "$w/validation/timing.csv"
for first in 56000 56512; do
  time OMP_NUM_THREADS=36 "$w/bin/loop_read" "$first" "$((first+512))" > "$w/$first.csv"
  python3 analyze_loop_read.py "$w/$first.csv" "$first" 512
done
~~~
