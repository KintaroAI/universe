# U-002a.13 · Can repairs keep the same loop small?

## Protocol before tests

The [shortcut rule](fan_repair.md) can add pieces.
A growing total perimeter could be an artifact of
counting the same sites multiple times. Count the
**distinct sites** used now. Allow the set to move
and replace its entire membership. Keep uniform
distinct changes with no size cap. Use the same
birth lifts. Require a piece untouched by an
erasure to continue, with the option to stop the
entire test. At an affected piece allow any subset
of the eligible daughters chosen using the history
so far, even none. In particular allow selecting a
single surviving piece with advance knowledge of
one initial sign, or following just the odd daughters.
Stop such tests when that sign fails.

For a nonempty family write $U$ for the union of
member sites, $k=|U|$ and

$$
s=\sum_{v\in U}(\deg v-2).
$$

1. Predict every birth preserves or increases $k$,
   and every insertion on **any** one circuit adds
   exactly one to $k$. Count votes $F$ for at least
   one insertion and $H$ for an erasure of a site
   in or adjacent to $U$. Test $F\ge s$ and
   $H\le4s$, regardless of overlaps, multiplicity,
   initial graph or size. For $s=0$ predict a bare
   cycle whose every change increases $s$.
2. Fix $K\ge4$. Stop on loss or on exceeding $K$.
   Score active states by $6^{k-4}$ when bare and
   $2\cdot6^{k-4}$ otherwise. Give either exit
   $2\cdot 6^{K-3}$. Predict gain summed across
   votes at least two. Test the worst possible
   erasure responses as well as the actual full
   family. Derive a bound on expected ticks for
   the first exit and check the finite core with
   Lean (V-023). Try to reduce the base.
3. Enumerate all nonempty subsets of eligible
   rims up to five labeled sites. Check direct
   lifts under every distinct move and both
   possible parent conventions. Include repeated
   circuits. Hold back all six- and seven-site
   shapes, overlapping cycles on many parallel
   paths and examples forcing a slide and an
   insertion from the very same move. Check every
   subset through seven if feasible, otherwise
   freeze a smaller collection before testing.
   Use integer comparisons. Keep any failure.

This question concerns a family followed through
the actual changes. A bound on the number of sites
does not impose a bound on the number of different
representatives one could try in a snapshot or
identify their minimum diameter through the full
graph.

## Stronger forecast before enumeration

### Count the overlaps

One birth can subdivide a link shared by several
members. If their lifts all slide, the displaced
site is always the **same** endpoint. Indeed a
slide requires the third site to touch just one
endpoint, since the other contact would be a
chord. If even one member inserts, both endpoints
are still used, including any site dropped in a
different member. All other old union sites are
unchanged. The union then gains the newborn. There
is no decrease on births.

Choose any one reference rim through each $v\in U$.
It has exactly two links touching $v$. For every
remaining incidence at $v$, use the neighbor there
as third site in a split of either of these two
links. Each of these $2s$ choices gives an insertion
on the reference rim. Each vote can be charged
at most twice, once at each end of the transferred
link. Call $a$ the number of sites inside with
two erasure votes. Each has degree three with the
third neighbor linked to precisely one of the two
reference neighbors. One of its two insertion
charges cannot be paired with another charge.
This yields

$$
2F\ge 2s+a .
$$

Let $b$ count outside sites with exactly one
contact in $U$ and $c$ count those with more.
Then $b+2c\le s$. A site in $U$ has degree
at least two. Degree two gives no erasure.
At degree three an outside neighbor from the
$b$ group precludes erasure since no pair of
neighbors is linked. Higher degrees give no
erasure. Thus insiders have at most $s-b+a$
erasure votes. Outsiders in range have at most
$2(b+c)$ by the [distinct inverse
count](../u001/distinct_moves.md). Consequently

$$
H\le s-b+a+2(b+c)\le 2s+a\le2F.
$$

Try equality with an even cycle, an ear on each
of a collection of disjoint links covering all
vertices and a private leaf on every ear. Predict
$F=3k/2$ and $H=3k$. This would show sharpness
for this comparison which counts every nearby
erasure as dangerous.

### A base of three

Replace six by three throughout the score. When
$s>0$ let the current score be $P$. Every insertion
adds $2P$ up to and including the upper exit. No
birth can make the whole graph a bare cycle. In
fact, with $s>0$ it either has a site outside the
union which stays outside, or already has more
links than sites. Any erasure away from $U$ and
its neighbors leaves the family untouched and
cannot change $s$. Other erasures cost at most
$P-1$, even if an arbitrary subset is kept at
affected pieces. The gain over the vote list is
at least $2FP-H(P-1)\ge2F\ge2$.

When $s=0$, connectedness makes the graph one
cycle. There are $2k$ slides, no erasures, and
every slide leaves a triangle with one vertex
outside. The gain summed across votes is at
least eight. Test both scores and both vote
bounds. Use $K=k$ to stress the upper exit.
Keep the equality examples at lengths 4, 8,
16 and 64 for the reserved test.

For this bound, a piece is untouched when the
erased site and its neighbors all lie off it.
Allow discarding any touched piece even in an
otherwise harmless change. Include the two simple
policies above. Keep all subsets through seven by
caching each single-circuit transition. Duplicate
every member of the full family as a separate
multiplicity check. In the worst erasure control
use the score floor of one when no untouched
member remains. For many parallel paths use all
circuits together, the first alone, and pairs that
share one or two endpoints. Test shapes with
$3,6,12$ internal sites each joined to both poles.

### Initial checks

Fixed a mismatched bracket in the subset generator
before any check ran. All 295 families of cycles
on four and five labeled sites passed 5,664 moves.
In 360 of these the same birth both slid and
inserted. No positive equality $H=2F$ yet.
