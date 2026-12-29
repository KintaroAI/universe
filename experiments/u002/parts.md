# U-002a.09 · Can the graph show a loop without a chosen sign?

## Protocol before tests

Return to the [matter question](../../RESEARCH_PLAN.md#from-geometry-to-physical-laws).
The previous [observer test](../u005/observer_map.md)
asks about *one externally chosen* distinction. Remove
that choice. All tests here concern a fixed snapshot
and use only its unmarked adjacency. They leave the
evolution unchanged.

At each site $v$ form the connected components of
the graph **induced by its neighbors**. Call these
parts. Ask if a simple circuit through $v$ leaves
and comes back through different parts. This is a
one-site test of a given circuit. The site can check
the entrance and exit using links within its own
neighborhood. Finding the circuit is a separate task.

1. Predict that every such circuit is unfilled, meaning
   its edge vector modulo two is outside the span of
   triangles. Show that a binary sign supported on the
   links incident to $v$ is valid exactly when constant
   on parts. Characterize its triviality by deleting
   $v$. Test the local implications in Lean (V-019).
   Compare with the weaker test that at least one link
   of the circuit has no triangle. Count independent
   measurements visible at each site.
2. Resolve each site into one vertex per part. Retain
   all edges at their respective parts. Predict that
   the rank missed by the family of all part tests is
   the [hole count](scar.md) of that resolved graph.
   Obtain a count without enumerating all assignments.
   Distinguish the existence of a local witness from
   recognizing a particular transported old distinction
   or combining local measurements in one place.
3. Predict zero missed rank whenever **every** nonempty
   subgraph has fewer than twice as many links as sites.
   Seek a proof or a smallest counterexample. Test
   whether this holds from one under every split with
   sharing including the leaf and singleton cases.
   Then allow legal erasures. Expect the unrestricted
   claim to fail. Seek a sharp example at equality.
4. Use direct binary elimination and simple circuit
   checks on all connected labeled graphs through five
   sites. Test the least lengths for each site against
   direct enumeration. Hold out six, then examine
   seven up to permutation with a separate check for
   missing cases. Reserve a square with one triangular
   ear on every side, a ring with links one and two
   steps apart, and a clique with a leaf. No random
   seeds. Record misses even if a weaker claim survives.

Before sampling growth with erasures, freeze numbers,
coverage, comparison controls and independent seeds.
A static certificate does not demonstrate delivery in
a changing world, persistence, or self-repair.

## One site

In this note a circuit is simple. For general walks
count visits modulo two. A part at site $h$ is a
connected component of the induced graph on its
neighbors. Two neighbors linked to each other must
have equal sign on their links to $h$ if all other
links have sign zero. This follows from their triangle.
It also suffices for every triangle. Thus the signs
supported on this star have one free bit per part.

The sign is a vertex flip (zero on all closed walks)
exactly if these bits extend to a function constant
on every component of $G-h$. Set the potential at
$h$ to zero. Its values at the neighbors are then
forced, and every other link forces equality. In
particular **some** nontrivial sign exists at $h$
exactly when two parts connect around the outside.
Lean verifies [these equivalences](../../verification/Universe/Parts.lean)
using paths within the two indicated sets.

If $p_h$ is the number of parts and $c_h$ the number
of components after removing $h$, then $p_h-c_h$
independent tests are available at this site. Each
component of the remaining graph touches the site
by original connectedness. The count includes zero
for an isolated singleton. The shortest witness has
length two plus the minimum distance in $G-h$ between
different parts. A shortest connecting path there has
no repeated vertex. Start a breadth-first wave of
distance one from each neighbor, carrying its part.
The least sum of two distances plus one on a link
joining unlike waves gives the length. Each meeting
supplies a route. A minimizing path must have some
crossing of unlike labels, where the computed
distances are no larger than along the path.

A circuit through $h$ tests positive if it enters and
leaves through different parts. It uses an odd number
of links in each of those two parts. No triangle does.
A nonzero result therefore certifies a circuit that
cannot be filled with triangles, **without assigning
any bits in the model**. A closed walk visiting $h$
more than once can cancel its own earlier crossing.
For such a walk count the parity of *all* uses of
each part, instead of stopping on one crossing.

## What pooling misses

Separate the parts, replacing every site by one
vertex per part. Keep each link between its two
corresponding new vertices. Write $n,m$ for original
counts, $P=\sum_h p_h$ and $K$ for the number of
connected components after separation. A singleton
leaves the empty graph. Every triangle is preserved
since its two links at a given corner always belong
to one part. No new triangle appears by separation.

The original even edge sets give the cycle space.
Those that test zero at every part are precisely the
even edge sets of the separated graph. Every triangle
is in this kernel. Write $R$ for the rank of the
triangle boundaries. By [the spanning forest count](scar.md#a-hole-count-that-every-protected-move-preserves)
the numbers of independent unfilled loops visible
and missed by the whole family are

$$
b=m-n+1-R,\qquad b_{\rm missed}=m-P+K-R,\qquad
b_{\rm visible}=P-K-n+1.
$$

Another way to see the last number is to connect
each original site to the separated component of
each of its parts. Give each part its own link even
if this makes parallel links. The resulting connected
bipartite graph has $P$ links and $K+n$ vertices.
Its cycle rank is exactly the visible dimension.
One can compute that dimension without binary
elimination. Individual site ranks cannot just be
summed, since a circuit can trigger several sites.

This is a statement about *all* tests on the same
snapshot. It does not give a site the outcomes at
other sites. Even when no dimension is missed, a
specific old sign may need a combination of many
current tests to reconstruct it.

## A density obstruction

**Claim.** Positive missed rank requires a subgraph
with at least two links per site, counting each link
once. It suffices to look at unions of triangles.

Work in the separated graph. A nonzero unfilled class
admits a binary link functional with even triangle
sums and some odd closed walk. For example, extend a
basis of the triangle span by that class, then to the
full link space, and select its coordinate. Split the
sign on each link between its two ends in any way
whose sum is the sign. Denote the two end values by
$t(v,e)$.

Build an incidence graph with one node per original
link $e$ and one per triangular face $F$, with an arc
for containment. Here links and triangles correspond
one-to-one before and after separation. For a face
choose vertex potentials realizing the three signs,
possible since they sum to zero. On the arc from
$e$ to $F$ put the value

$$
t(v,e)+p_F(v)\pmod 2
$$

using either end of $e$. The two choices agree.
Moving from link $e$ through a face to link $e'$
at their common vertex $v$ thus costs just the sum
of their two end values there. Any two links at the
same separated vertex can be joined in this fashion
by a chain of incident triangles, by definition of a
part. Costs telescope. Replace the turns of the odd
closed walk by these chains. Repeated use of the same
link at a turn needs no chain. This gives an odd closed
walk in the incidence graph.

Take a shortest odd closed walk there. It is a simple
cycle since a repeat would split off a shorter odd
walk. Suppose it uses $k$ faces and $k$ links.

1. There are at least three faces. Distinct triangles
   cannot have two links in common. A chord would
   give two shorter closed walks, one odd. Thus the
   third link of each face cannot already be on the
   cycle. No two of those third links coincide. For
   consecutive faces this would give two common links.
   For nonconsecutive faces a shared third link would
   give a two-arc shortcut between faces otherwise
   at least four arcs apart in both directions. Again
   at least one shorter closed walk would be odd.
   The faces therefore use exactly $2k$ distinct links.
2. The faces use at most $k+1$ vertices. The first has
   three, each successive face through the penultimate
   adds at most one, and the last shares two distinct
   links with earlier faces. Equality would require
   every intermediate addition to be a fresh vertex.
   The two shared links on the last face meet at a
   vertex present in the first and penultimate faces.
   That vertex could never have left and reappeared,
   so it belongs to every face. Every shared link
   would then contain it. The costs computed at that
   same vertex cancel around the whole cycle. This
   contradicts oddness. Hence there are at most $k$
   vertices.
3. Identifying copies of a site can only reduce the
   vertex count and keeps all $2k$ links distinct.
   The required dense subgraph exists in the original.

### From a singleton

Under splits alone every subset of $s\ge2$ sites has
at most $2s-3$ internal links. The two-site case
follows by simplicity. For larger sets containing
the child, remove it and compare with the old
induced graph. At most two internal links are
added unless all three new links are present.
In that case both transferred endpoints lie in
the set and their old link was removed. The net
increase is still at most two. Other sets cannot
gain. The bound holds also for singleton and leaf
moves by the same comparison.

An erasure can add at most one internal link to any
set of survivors. Thus after $d$ erasures the bound
is $2s-3+d$, regardless of intervening growth.
Through the **first two erasures**, every unfilled
circuit must still have a local witness somewhere.
Neither sparsity nor this small erasure budget is
assumed in the general rank formula.

### Checks before six

[Direct enumeration](check_parts.py) gave 21,360
incident assignments, 2,404 simple circuits and 182
independent unfilled dimensions summed over the 728
five-site graphs. All were visible. At this size
even the uncovered-link test attained every dimension.
Reserve six, seven and the larger fixtures to
separate the two tests.

## Held-out results

At six sites the direct calculation agreed on all
26,704 labeled connected graphs, 1,329,888 incident
assignments and 262,744 simple circuits. The part
tests detected all 13,510 unfilled dimensions summed
over graphs. Using only links with no triangle missed
45. A simple illustration is a square with a separate
triangular ear on each side. All four square links
lie on faces, but each square corner distinguishes
two parts.

At seven, just **one** of the 853 connected shapes
missed a dimension. The [orbit generator](../u001/check_detailed_balance.py)
adds a new vertex to every smaller shape in every
connected way. Orbit sizes from stabilizers summed
to 1,866,256, matching the separate labeled count
obtained by conditioning on the component of vertex
zero. Across the 853 representatives the total rank
was 674, the part tests spanned 673, and the uncovered
links spanned 653.

### Sharp failure

On a ring of $k\ge7$ sites join all pairs one and two
steps apart. Every neighborhood is a connected path
of four sites. Each two-step link has its own single
triangle, and these are all the faces. Hence

$$
m=2k,\quad R=k,\quad b=1,\quad b_{\rm visible}=0 .
$$

The ring is a sharp failure at exactly the density
threshold. At seven sites 71 simple circuits were
unfilled, all invisible to this test. The six-site
version has extra faces and zero unfilled dimension.
The rings at eight and twelve also gave the predicted
single miss. A seven-clique with a leaf had none.
The [reachability construction](../u001/reachability.md)
and a separate replay of forward actions reached
the seven-site ring from one in 158 changes with
a peak of eleven sites. The larger witnesses took
185 and 267 changes with peaks of twelve and sixteen.
These are existence witnesses. The construction at
seven uses 76 erasures and says nothing about the
least number needed.

### Reproduction

Code frozen at `97d3a30` before the withheld tests.
The explicit paths were checked afterward. Python
3.12.3 standard library, integer computations.
NAS `experiments/U-002a.09/validation/`. Run from
`experiments/u002`.

~~~sh
python3 check_parts.py 6
python3 check_parts.py held
~~~
