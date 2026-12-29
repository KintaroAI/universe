# U-002a.07 · Does a loop persist after replacing all its sites?

## Protocol before testing

The [conserved hole count](scar.md) needs a restriction
that prevents any holes from forming from one. Remove it.
Use [distinct changes](../u001/distinct_moves.md) from
one, no feedback, extra labels, altered rates or planting.
Ask how many independent properties of old cycles can
still be detected on later graphs. The passive labels
in the test must never affect a vote.

At 63 sites consider binary-valued sums around loops
that give zero on every triangle. Two edge labelings
represent the same property if they agree on every
closed walk. Each birth contracts back to its input.
Pull a labeling forward by this contraction. On an
erasure demand consistency with the reverse. Retain the
space of **all** old linear combinations that can pass
through every intermediate graph. Measure its dimension
$D$ and these observable subspaces.

- Rank visible on loops using only sites born since
  detection, $D_{\rm new}$. Compare deleting the same
  number of uniformly random current sites instead of
  all old survivors. Use sampling without replacement
  with `(74, ID, crossing)`.
- Rank detectable by walks of at most 4 and 8 links,
  both on the whole graph and on the new sites alone.
  These test bounded support, a separate condition
  from retaining a global distinction. Include the
  unrestricted length rank at each crossing.

First prove independence of the carrier convention,
local consistency test and rank measurements. Check
against complete enumeration of edge assignments on
tiny histories and independent cycle measurements.
Test loss and survival, including one death for which
the rank drops while the graph stays connected. Test
short walks against direct simple-cycle enumeration.
Reserve new larger fixtures or independent trajectory
seeds after implementation checks. Any rank disagreement
blocks numerical claims.

### Predictions

Use the original distinct graph streams and cap of
eight times the target of 16,128 sites. Record population
multipliers 1, 4, 16, 64 and 256. Use IDs 3110–3117
for checks and timing. Run 256 independent histories in
each cohort, IDs 46000–46255 and 46256–46511. Test ratios
to $D_0$ in each graph. If $D_0=0$, keep that frequency
and exclude from ratios. Require positive $D_0$ in
at least 95% of worlds, all crossings, and agreement
with all exact rank bounds.

At the last crossing predict that over half the old
rank survives. Expect more than a quarter of the old
rank detectable on entirely new sites, yet less than
after matched random deletion. Expect less than 5% of
old rank detectable within eight links even allowing
old sites. Require a margin of three graph standard
errors for each separate contrast in each cohort.
Keep all failures. The claim is about the rank of
distinctions between closed walks. It does not track
an individual knot, bound its size or imply physical
matter or memory.

## Meaning of the rank

Give every link a bit and add modulo two along a walk.
A valid assignment has zero sum on every triangle.
Flipping all bits incident to any one vertex leaves
every closed sum unchanged. Conversely, fix any spanning
tree and work outwards from its root, flipping child
vertices until each tree link is zero. The remaining
bits are the sums on the fundamental cycles. Two assignments
with equal closed sums therefore coincide in this gauge.
There are $\mu=m-n+1$ free cycle coordinates before
imposing the triangle equations. Their dimension afterward
is [the hole count](scar.md) $b=\mu-R$.

Treat the original free bits as variables and retain
one linear form per current link. Maintain a growing list
of linear constraints, starting with the original face
equations. A label at a later time represents how to
evaluate a closed walk as a function of initial bits.
The graph dynamics never use these variables.

### Birth and erasure

For a birth on $vx$ with child $w$ and third site $y$,
choose parent $v$. Assign

$$
a_{vw}=0,\qquad a_{wx}=a_{vx},\qquad a_{wy}=a_{vy}.
$$

Retain all unchanged links. Omit the last formula with
no third site. This is contraction of the new walk back
to the old one. Each new triangle maps to a collapsed
walk or a previous triangle. Every old walk lifts by
subdividing its uses of $vx$, preserving its sum. Thus
old classes inject. Two compatible choices give the
same class, since their assignments differ by flipping
at most the child using $a_{vx}$, with the old triangle
equation ensuring agreement on $wy$. A change of gauge
at old sites simply lifts to a change of gauge at new
sites. The singleton birth has only zero closed sums.

For an erasure restoring $vx$, set
$a_{vx}=a_{vw}+a_{wx}$. Check every resulting triangle
through $vx$, adding its equation. No other triangle
can be new. These conditions are necessary and sufficient.
If they hold, lifting the candidate back recovers the
old labels after a possible flip at $w$. Agreement at
$wy$ follows from the triangle through $v,w,y$ before
erasure. The two-site boundary erases a leaf and makes
no new cycle. This proves uniqueness on classes and
independence of all carrier ties. It also proves that
the full rank of the surviving old classes cannot drop
in a birth and cannot increase in an erasure.

One loss is easy to see. On the square 0–1–2–3–0
subdivide 01 with 4 sharing 2. Then erase 4 into 2
and restore 02. This closes a previously unfilled
cycle and kills the old distinction. Conversely, one
can grow a square of entirely new sites that still
carries the old sum. In order from 0 to 3 subdivide
the edge to the predecessor on the current square,
sharing the successor. The child takes that corner's
place on the square and keeps the same closed sum.

### Which walks still distinguish the assignments?

Add the rows of the desired walk sums to the constraint
matrix **on a copy**. The rank increase is the number
of independent outputs as the still-admissible initial
bits vary. For a subgraph it suffices to add the
fundamental cycles of a spanning forest. For all walks
of length at most $k$, run breadth-first search from
every root out to radius $\lfloor k/2\rfloor$. For each
link add the walk up one tree path and back along the
other when $d_u+1+d_v\le k$. Tree paths can overlap.
Every sum added is a valid short walk. Conversely, for
a simple cycle of length at most $k$, root at one of
its sites. On any of its links the two endpoint distances
are bounded by the complementary routes along the cycle
avoiding that link. The test therefore includes all
its link rows. Adding them cancels every tree path
twice. General closed walks decompose into simple cycles
of no greater length. Run this calculation again on the
graph induced by new sites for the replacement test.

## Controls and reserved tests

The first validation aborted on the link-count check.
The contraction event returned no shared-neighbor field
even when the inverse test had found one. Retained that
pre-change value for the observer in [the filter](face.hpp).
The earlier family detector used the other endpoint and
ambiguity bit only. No probability or graph transition
changed. The initial Python reader also iterated the
filename instead of its contents. Fixed before comparisons.

[Independent assignment lists](check_holes.py) matched
[the linear observer](holes.hpp) on 44 states and 34
changes, including six ambiguous cases and two losses.
The original traces had no positive new-only measurement.
Added the square replacement test described above. It
gave a positive short new-only rank. The eight timing
worlds at full sizes took .25 s together on four CPU
workers. Reserve IDs 3118–3149 for the same exhaustive
assignment comparison, including all possible parent
maps. Retain the two production cohorts from the protocol.
