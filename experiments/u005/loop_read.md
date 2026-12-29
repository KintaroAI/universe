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
