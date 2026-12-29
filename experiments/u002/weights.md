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

## Removing the possibility of a frozen list

The active score gets mean gain at least
$1/(3Z)$ in either regime after the chosen
normalization. In a nonbare state use $A\ge2/3$
and $P\ge1/2$. In a bare one each of the $2g$
slides weighs at least $1/2$. Thus in expectation
the sum of $1/Z$ up to exit is finite.

For either special case below this sum would
diverge on an infinite run staying inside, so
either exit or loss happens almost surely. For
this argument the process can be continued
after stopping with the same type of bounds,
for example by suppressing all erasures. At
one site use weight one for the boundary birth.

1. If births each weigh one, repeat the
   [harmonic discount](../u005/unbounded.md#a-discount-for-pairs-of-high-degrees)
   with $B$ here the erasure weight cap. Write
   $S$ for degree square sum and $D=1+H_L$
   as there. For at least two sites the total
   birth weight lies between $S/4$ and $S$.
   In the upper bound for the potential, increase
   the erasure term from $2DS$ to $2BDS$ since
   no site has more than two erasures and
   unchanged links only lose weight. The other
   terms use births alone. Conditional gain of
   the original potential is at most
   $(82+64B)D$ per change. Also $Z\le(1+2B)S$
   off the singleton. The same horizon bound
   gives $\mathbb E Z_j=O((j+1)\log(j+2))$
   and the same Cauchy–Schwarz argument gives
   divergent exposure.
2. When birth weights are at most the sum of
   the compatible reciprocal degrees, each
   site contributes at most $\max(1,k-1)$
   across all its directed instructions at
   degree $k$. This is at most $k$ for $k\ge1$.
   With $e$ links and $n$ sites the total
   $Z\le 2e+2Bn$ away from the singleton.
   One step adds at most two links and one
   site, so this time a deterministic linear
   upper bound gives divergent exposure.

This permits erasure suppression based on
the graph, including trying to forbid every
loss of information. It still does not give
an indefinitely bounded $h$. Variable weights
on both directions outside these two cases
need only satisfy the earlier list result.

### Held-out weights

Both weight caps passed all 5,486 vote tests
in 89 sign cases on six-site shapes, including
4,718 changes to the list and 178 negative
contributions. The three-path shared junction
passed 182 comparisons including ten negative
ones. The test extremizes each vote separately
for the signed linear comparison at fixed score,
before dividing by the positive normalization.
The [Lean file](../../verification/Universe/Weights.lean)
checks the reciprocal-degree inequality, choice
of exponent, budget for altered lists, product
estimate and a short-walk integer identity. The
graph and probability parts remain written proofs.

## A compact moving square when some births are forbidden

Let $G_n$ on indices $0,\ldots,n-1$ have links
at differences three and four, and three more
links joining consecutive indices among the
last four. At $n=4$ this is the original square.
In a change from $n$ to $n+1$ put
$u=n-4$, $v=n-3$ and $t=n-1$. Subdivide $uv$
from $u$ sharing $t$. This removes the oldest
consecutive link and adds one link of each
length four, three and one in the index.
It gives exactly $G_{n+1}$. Index differences
here describe the construction only. The
actual distances are counts of graph links.

### The rule can use adjacency alone

For $n\ge11$ the only triangles are
$\{i-3,i,i+1\}$ for $i=n-4,n-3,n-2$.
Indeed a triangle needs two allowed positive
differences adding to a third. Only one plus
three gives four. The consecutive pair has to
be at the high end, since there is no index
four ahead of its lower member. Only $t$ among
these triangle sites has degree three. Its
two neighbors in the triangle are $n-2$ in
two triangles and $n-5$ in one. Its remaining
neighbor is $u$. The only neighbor of $u$
lying in two triangles and touching $n-2$ is
$v$. Thus the proposed observation selects
one move without any label or external
schedule. By induction it works forever on
this preparation.

![One slide replaces A by E. Four slides replace all four vertices. The earlier corners remain in the growing graph.](tip.png)

### Exactly what turns over

As a diagnostic, mark links whose endpoint
residues modulo four are zero and three in
either order. This initially marks 03. The
new site has the same residue as $u$, so
the assignment is exactly the result of
transport, including zero on the length-four
link. Equivalently, project indices modulo
four onto an ordinary square. A length-three
link moves one position backward, a length-four
link stays put, and a consecutive link moves
one position forward in increasing index order.
A walk reads odd if it winds around the square
an odd number of times.

The final four sites give a square reading the
original sign, renewed by a slide on every move.
A birth cannot increase the number of minima
at length four by the [projection argument](fan_repair.md#growth-alone).
Hence this is always the unique shortest reading.
**All four sites are replaced after four moves.**
The earlier active square is no longer complete.

A closed walk of at most five links without a
consecutive link has equal numbers of steps in
both directions of each index difference. In
fact $3a+4c=3b+4d$ requires a nonzero imbalance
to use at least seven steps. Such a walk has
zero winding. Thus a short detecting circuit
touches the last four sites. Every vertex on
it lies at most two links away along the circuit,
hence among the final twelve sites. This already
proves $h\le12$. The induced final twelve sites
have exactly the form of $G_{12}$. Rotating
residues preserves closed winding parity, so
the finite enumeration through twelve proves
$h=8$ for all $n\ge8$. The four length-five
circuits, writing sites as positive offsets back
from $n$, are

~~~text
8  4  3  2  5
7  3  2  1  4
6  2  1  4  3
5  1  4  3  2
~~~

The older part of the graph still carries
longer readings. For example a sequence of four
steps of size three and three backward steps of
size four closes with odd winding if all sites
exist. Shortest-witness turnover is compatible
with old information in the trail.

### Failure cases and scope

All forty relabeling checks passed. The exact
counts at each reserved size were eight sites
and four five-link circuits in addition to
the square. A single external leaf at $t$ stalled
the degree test. No other single attachment did
so at either size 11 or 32. Joining two copies
at their oldest sites gave two admissible moves.
Each can recur, but one must specify how competing
events are scheduled.

This control requires a prepared strip, exclusive
growth at the selected triangle configuration
and no erasures. It is outside the lower weight
condition. The rule uses no parity in choosing
moves, but it was designed for that preparation.
Growth extends the tip into new sites. Motion
through an independently growing space, recovery
from damage and natural formation remain separate
tests. There is no evidence for a particle here.

### Reproduction

Python 3.12.3, exact integers and fractions.
[Weights](check_weights.py) and [strip checks](check_tip.py)
at `617f735` plus the leaf and double-strip
checks in the final version. NAS
`experiments/U-002b.07/validation/`. The reserved
weights took 2.36 s and permutations and large
sizes took 2.63 s. From `experiments/u002` run

~~~sh
python3 check_weights.py small
python3 check_weights.py held
python3 check_tip.py small
python3 check_tip.py held
~~~

Rebuild the [illustration](plot_tip.py) with
`python3 plot_tip.py tip.png` and matplotlib 3.11.2.
Only links among the named sites are shown.
