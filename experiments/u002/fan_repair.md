# U-002a.12 · What if a circuit can use a new shortcut?

## Protocol before tests

A chord was the main reason that a [tracked perimeter](perimeter_trials.md)
failed. That stopping convention helped isolate a
question about material links. Remove it. Keep
the same graph growth, the same starts and no
feedback. Let an erasure turn a circuit into a
**family** of smaller circuits that use its new
shortcuts. Use adjacency only to decide membership.

Start with one simple chordless circuit of length
at least four without a hub. Keep the earlier rules
for every birth, every erasure that leaves such a
circuit and every shortening to a triangle. On a
chord failure, inspect the circuit immediately after
the erasure.

1. Predict all new chords are incident to a common
   site. Follow all its links to the circuit in
   cyclic order. For consecutive neighbors on the
   opposite path, retain one subcircuit consisting
   of the segment between them and the two links
   to the common site. Test that the pieces are
   chordless and do not depend on parent ties,
   cycle direction or choice of common end when
   only one chord occurs.
2. Discard triangles and circuits with a common hub.
   Keep every other piece including multiplicities.
   Do not jump to a nearby square. Predict the
   **sum** of closed parities over the family equals
   the original on every consistent transported
   assignment. Compare with explicit triangle-even
   sign classes. Does a single graph-based choice
   of one daughter always suffice? Try two equal
   arcs in a hexagon. Look for a more minimal rule
   using only shortcuts across one triangle.
3. Predict that the sum of length minus two over
   living members cannot grow in any erasure. Test
   a conservation identity accounting for the
   discarded pieces, shortenings and extensions.
   Record the exact ancestry to distinguish a
   witness using only new sites from retention of
   the original vertices. A return to a short piece
   whose siblings carry the old distinction need
   not signify return to the same short loop.
4. Enumerate every eligible circuit and every
   distinct change in connected labeled graphs
   through five sites. Keep six, all seven-site
   shapes, the two-arc case and larger fans for
   after the methods are fixed. Try to falsify
   a local length-only return bound on the **shortest**
   available circuit. Test a graph with multiple
   independently shortenable cycles, and separately
   growth without erasures.

Only after the checks, freeze a comparison of life,
turnover and the number of pieces, on fresh paired
histories with the original stop rule as control.
Check every simulation against the parity and
perimeter identities. A rule for tracking does not
affect the graph. A long-lived family only qualifies
as a localized pattern if its physical support and
what a site can detect are also controlled.

## Exact family rule

Use the [erasure cases](circumference.md#one-change).
If a rim member vanishes, suppression of a repeated
corner shortens the circuit by one. A compatible
replacement uses the single outside neighbor of the
erased site. The two possible parents give the same
unoriented circuit when both are eligible. Before
testing chords, the resulting list has distinct
members. When the erase was off the rim, only the
restored link can be a chord. When a replacement
was on it, every chord runs to the replacement.
Shortening only links the previous and following
corners, so creates no chord on the shortened list.

For a chorded result write the common site as $c$ and
the other rim sites in order as $a_1,\ldots,a_s$.
List the indices $1=i_0<i_1<\cdots<i_j=s$ where
$c$ touches $a_i$. For each consecutive pair use

$$
c,a_{i_{l-1}},a_{i_{l-1}+1},\ldots,a_{i_l},c .
$$

Each segment has no chord along the path and no
further link to $c$. There is no choice of crossing
order. With one chord choosing the other end yields
the same two subcircuits. Without a chord keep the
original result as the sole piece. Discard triangles
and pieces with a common hub. Reversal and cyclic
rotation affect neither the family nor its counts.

### Two accounts of a change

Each interior chord appears exactly twice in the
pieces. Adding all their edge vectors modulo two
recovers the circuit before subdivision into pieces.
A triangle's parity is zero. So is that of any rim
with a common hub, by summing all the triangles to
the hub. Contraction maps, the triangle slides and
any birth insertions preserve parity on any assignment
that [survives the move](holes.md#birth-and-erasure).
Consequently the sum of the closed parities on the
whole family equals the original, for every such
transported assignment. This is an identity of
tests against all consistent old assignments. It
need not specify a single current assignment or
recover the old circuit from the present graph.

If a circuit has length $k$ let its excess be $k-2$.
The pieces have excess $i_l-i_{l-1}$. Their sum is
$s-1$, exactly the excess of the undivided result.
For initial family excess $X_0$, at any later time

$$
X=X_0+I-S-A .
$$

Here $I$ counts actual insertions, $S$ actual
shortenings by one and $A$ sums the excesses of
discarded pieces. Count all with multiplicity,
including a shortening to three followed by discarding
its one unit. Slides and equal-length replacements
cost zero. Every retained piece has excess at least
two. This bounds the number of live pieces by $X/2$
and the total perimeter by $2X$.

### Two policies using no sign

When exactly one piece has length above three, and
it passes the hub test, keep it. This can also be
implemented by removing a run of successive triangles
at the common site. Call this the triangle repair
policy. If there are two or more long pieces it
stops, even if one has a hub. The full family policy
keeps all eligible pieces. Neither method looks at
the parity when choosing.

Predict the single-daughter guarantee fails. Start
with a hexagon and an outside site linked to corners
zero and three. Add one more site touching the
outside site and corner zero only. Erase the outside
site into zero and restore the diagonal to three.
This makes two squares. A sign on a single outer
link of either arc is valid, remains valid, and
gives one on only its own daughter. No one of the
two works for both assignments. Reserve this example,
larger pairs and an erasure with three surviving
pieces. Test for any smaller instance as well.

## Shortest circuits and the choice of history

### Growth alone

Use uniform distinct births only. Fix any current
nonzero assignment on any finite graph and carry
it forward. The least odd length $g$ cannot decrease
by contraction back to the old graph. Every new
odd circuit of the **old minimum length** must
project to a simple odd circuit of that length.
A collapsed link, repetition with a shorter odd
subwalk, or a chord would contradict the minimum.

There is at most one such new circuit per old
minimum circuit. If the subdivided link is absent,
the old circuit remains. A new one using the child
cannot project there. To keep length it cannot use
the parent-child link, and must therefore use the
transferred link on projection. If the subdivided
link was on the circuit, equal length requires
replacing the acting parent by the child. This is
possible precisely when sharing the other rim
neighbor. The alternative of inserting the child
costs one. All minimum circuits are chordless and
have no common hub.

Once the graph has more than $g$ sites, each old
minimum circuit has at least two possible births
losing that length, one on either adjacent link
at a corner touching the exterior. The old number
of such circuits cannot increase. If it was $m$
on entry, expected one-channel ticks before the
minimum rises are at most $m/2$, plus an initial
$1/(2g)$ for a bare circuit if necessary. Sum the
negative conditional drift up to finite horizons.

For this birth-only control the [exposure proof](../u005/unbounded.md#a-discount-for-pairs-of-high-degrees)
still applies. Keep the birth contribution alone,
replace the vote total by the birth count $B$ and
drop the nonnegative upper bound on death terms.
The resulting numerator bound is $10B+72DB$ in
that notation. The same divergent exposure argument
forces eventual increase at every finite level.
Consequently **every old nonzero distinction
eventually needs arbitrarily long walks** under
birth-only growth, even if representatives can be
reselected each time. This says nothing against
new small loops forming later.

### With erasures

The [length-only price](circumference.md#return-to-shorter-length)
for a particular rim may fail for the minimum over
all eligible circuits. Before checking, predict a
decrease in the expected minimum on two disjoint
equal odd cycles with an ear on each and connected
by a bridge. Try lengths at least five. A split
cannot remove both. Separately use $r\ge2$ paths
of length $k-1$ between the endpoints of a **single**
marked link, otherwise disjoint. Put ears on disjoint
pairs of internal vertices along each. Predict
$2r$ extension votes, and $2r\lfloor(k-2)/2\rfloor$
shortening votes. Test both counts on reserved
fixtures. An a priori local price cannot simply be
transferred from one problem to the other.

### Checks through five

On five sites 4,140 circuit changes passed 10,080
transported sign checks including 4,740 positive
ones. The 180 chord cases left no piece longer than
a triangle. No branching occurred here. In addition
2,940 comparisons of old nonzero assignments and
births passed the shortest-circuit projection test.

### Correction before reserved runs

The initial $2r$ forecast counts transfers of the
common link but overlooks the choice of third site.
Each such choice lies on one of the shortest cycles.
That cycle admits an equal-length slide. Revise the
extension prediction to **zero**, retaining the
original as a negative control. Freeze lengths 5,
6, 9 and 14 with 2, 3 and 5 paths. For the two
disjoint cycles expect zero extensions and four
shortenings.
