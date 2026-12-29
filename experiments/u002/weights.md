# U-002b.07 · Can adjusting the rates keep a measurement local?

## Protocol before tests

Earlier [local changes](face_rule.md) could
protect a formation at the cost of a special
starting state or a fixed hub. Before tuning
feedback, ask which adjustments **cannot**
retain a small, continually renewed reading
of the same old distinction.

Use the same legal graph changes. Give each
distinct vote a nonnegative weight, chosen
using the entire past if desired. Normalize
by total weight $Z$. Test conditions that
allow any suppression of erasures, even
suppressing all of them. Use arbitrary initial
connected graphs with at least one detectable
old sign, and permit measurement on any member
of a fixed list of consistent old assignments,
discarding lost assignments without adding
new ones. Stop on losing all access or when
[near-optimal membership](reselect.md) $h$
exceeds an arbitrary fixed $M\ge4$.

1. At every step allow a common rescaling of
   all weights to meet these bounds. At every
   birth require weight at least $1/d$ for
   **each** compatible acting endpoint of degree
   $d$. Require all slides on minimum circuits
   and all erasures to have weight at most a
   fixed integer $B\ge1$. An action affecting
   several circuits gets one weight. No upper
   bound on other births. Assume a finite positive
   total and use one fresh identity for candidate
   births.
2. Count the number of changes to the **entire
   set of minimum detecting circuits** as sets of
   links on permanent identities. Count a slide
   replacing a corner even if the length stays
   unchanged. Predict finite expected count to
   the stop, regardless of whether the stop ever
   happens. Thus if $h$ remains bounded and some
   sign survives indefinitely, the entire set of
   shortest circuits must eventually stop changing
   almost surely. This would rule out continued
   turnover even when any chosen external clock
   can run down. No claim about turnover on longer
   circuits.
3. Predict actual exit almost surely in two
   subclasses. Allow any bounded erasure weights
   in both. First take all births at weight one.
   Then take birth weights no higher than the
   sum of reciprocal degrees of compatible
   parents, retaining the lower bounds. Test the
   relation with [exposure](../u005/unbounded.md).
4. Check a rational drift proof in Lean (V-026)
   and enumerate extremal weights separately for
   **each** vote. Check through five labeled sites
   and reserve six-site shapes, the shared junction
   example and a deliberately ineligible rule
   suppressing every insertion at zero weight.
   Use $B=1,3$ in exact tests and no random seeds.
   Keep any negative example even if the upper
   bound on expected changes can be repaired.

## Candidate bound

Use $m$ for the number of unoriented minimum
circuits and $g$ for their length. For a birth
vote $i$ let $d_i$ count these circuits which
lose minimum length in the lift. Put

$$
A=\sum_{\text{births }i} w_i d_i/m,\qquad
N=M!,\qquad c=3MB+1,\qquad
Q=N+(N+1)3MB.
$$

Use the [multiplicity score](reselect.md#proof-allowing-erasures)
with this $c$ and $R=(c+1)N^c$. Stop at the
same upper score $R^{M-3}$. Score gain below
is relative to the value before the change.

### Births and erasures

Away from a bare cycle each minimum has a site
with degree $k\ge3$. For each neighbor off that
cycle, the site can transfer either of its two
cycle neighbors and share the outside neighbor.
These $2(k-2)$ distinct insertions have total
weight at least $2(k-2)/k\ge2/3$. It does not
matter that a vote can simultaneously affect
several minima. Sum over minima and divide by
$m$. Thus $A\ge2/3$.

Each birth gains at least $c d_i/m$. The
erasure votes capable of decreasing the score
weigh at most $2hB$. Thus summed weighted
relative gain is at least $cA-2MB\ge A$.
On a bare graph every allowed vote is a slide
that at least doubles the score.

### Count changed lists, including replacements

Let $W$ be the sum of weights of votes that
change the list of shortest circuits, including
complete destruction. At a stop on excessive
$h$ count a change only if the list actually
changes. On nonbare graphs,

- Births with $d_i>0$ weigh together at most
  $mA$. Other births that change the list
  have to slide on a shortest circuit, giving
  at most $2gm$ votes of weight at most $B$.
- For an erasure to remove a shortest circuit,
  the erased site must lie on one, or an old
  sign must become inconsistent. The latter
  requires a positive four-link circuit through
  the site. To introduce a shortest circuit
  at the same or smaller length requires the
  site to be in $U$ by the earlier lift.
  These exhaust changes, even for a pooled list.
  The allowance is at most $2MB$.

Consequently $W\le NA+2MB(N+1)\le QA$.
Use $P\ge1/2$ to get the single comparison

$$
\sum_i w_i(P'_i-P) \ge W/(2Q).
$$

On a bare cycle the inequality follows immediately
from doubling. This proof uses no lower bound on
the chance of observing **any** change of the
list in a given number of graph updates.

Dividing by $Z$ and summing conditional means
to a finite horizon, the expected number of
list changes until exit is bounded by
$2Q(R^{M-3}-P_{\rm start})$. Pass to the
limit as in the [finite score argument](family_size.md).
The count is finite almost surely. Taking all
integer caps and all finite starting times
shows that **bounded near-optimal membership
and perpetual replacement of the shortest
witnesses cannot coexist**, except on a null
event. This includes all policies with uniformly
positive and bounded birth weights and bounded
erasure weights. Multiply by a common constant
and increase $B$ if needed.

### Tests to try to break it

For each vote use the smallest permitted birth
weight or zero at erasure when the comparison
has nonnegative slack. Use $B$ when the slack
is negative. Require nonnegative slack on every
birth without a slide in a nonbare graph, since
it has no upper limit. On the bare graph all
births are slides. Check $M=h$, the certificate
for the scalar counts, and the actual comparison.
For a check outside the conditions, keep only
the two slide choices per rim link on a single
square, suppress all erasures and repeat. Test
that there is always one shortest square and
decide whether $h$ can remain bounded too. A
growing number of five-link walks would defeat
that part of the example.

## Revised control before checking

A deterministic schedule can test the necessity
of some birth pressure without using a clock.
Start with the square 0,1,2,3 in order and
mark 03. At size $n$ slide the oldest active
corner $n-4$ to $n$, transferring its link to
$n-3$ and sharing $n-1$. Give no weight to
other actions. Predict that the links are
exactly **all** pairs at index differences
three and four, plus the three consecutive
links inside the last four sites. Expect the
original response on the last four and
$h\le20$ forever. Test every size to 256 before
trying larger examples.

Also try removing the schedule on this prepared
family. At $n\ge11$ look for a degree-three site
$t$ with one triangle, whose two triangle neighbors
appear respectively in two and one triangles.
Take its remaining neighbor $u$ and look for
a neighbor $v$ of $u$ in two triangles adjacent
to the two-triangle neighbor of $t$. Predict
that this chooses exactly $t=n-1$, $u=n-4$
and $v=n-3$. Subdivide $uv$ sharing $t$ from
$u$. This test uses degrees, links and triangles,
with no starting sign, identity or time input.
If it succeeds, test relabelings, growth past
256, complete turnover and influence of an
unrelated surrounding graph separately. The
example supplies a special start and suppresses
all other changes.

### Small checks

The first price test tried to compare sets of
mutable edge sets. Changed to immutable keys
and restarted. Both weight caps passed in all
195 cases through five labeled sites, with
6,768 individual comparisons, including 480
negative contributions. The scheduled example
passed through 256. From eight sites it had
exactly **eight** nearly optimal sites, one
shortest square and four five-link witnesses.
The unmarked choice was unique throughout the
test from 11.

Hold back sizes 11, 32, 257, 4,096 and 16,384
with eight permutations at each (random seed
92). Test a single additional leaf at each
possible attachment at 11 and 32. Expect the
rule to stall when the leaf touches the latest
site and to ignore attachments far behind.
Also try inserting a second identical tip
connected by an edge between the two oldest
sites. Expect two possible moves. The conflict
would require a scheduler or an explicit choice
of how to run simultaneous local events.
