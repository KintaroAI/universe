# U-005a.25 · What sets the length of a return?

## Next question

[Two signs](same_record.md) on the same graph had
very different probabilities of receipt. The fresh sign
had a four-link witness by design. Can the length of
an available circuit explain the difference without
appealing to an intrinsic effect of age?

1. At each launch site $h$, measure the length $L_h$
   of the shortest closed walk starting there with odd
   assigned sum. Construct the graph of pairs of a site
   and a parity, and compute the distance from $(h,0)$
   to $(h,1)$, allowing infinity. Verify against direct
   enumeration on small graphs. A shortest odd walk
   can repeat vertices on the way to a distant cycle.
   A search restricted to simple cycles through the
   starting vertex can miss it. Include a square with
   a tail, a zero assignment and random vertex flips.
2. Try a bound relating this snapshot distance to the
   number of actual transmissions needed. Check the
   smallest counterexamples first. A single broadcast
   can cover two old links, waiting can preserve an
   arrival, the source can move, and an erasure can
   shorten a later route. State exactly what is being
   counted. If a universal speed fails, retain the
   counterexample and use the snapshot only as a predictor.
3. Keep the two original instruments, but also create
   a fresh comparison sign on an eligible uncovered
   incident link with a longer return. Report the entire
   set of available lengths at each carrier. Compare
   old and new signs of the same $L_h$ on identical
   histories. If overlap is scarce, preselect earlier
   growth factors such as 4 and 16 for the next cohorts.
   Check variation in the number of short routes and
   actual communication opportunities. Report coverage,
   survival and unmatched records. Do not extrapolate
   between disjoint ranges of lengths.
4. Before a production run freeze separate IDs, deadlines,
   coverage, a quantitative prediction and the minimum
   precision needed to support equivalence. Test both
   a size window and readings of the same local watch.
   Preserve all nonresponses. Use the passive sign as
   a diagnostic only. To justify matter, one would still
   need a localized, self-maintaining pattern visible
   without assigning an external label.

## U-005a.25 and V-018 · Exact protocol

Preserve the [one-bit updates](loop_bit.md). A sign on
a link is zero or one and has the same value in either
direction. Add signs modulo two. A valid assignment
has even sum on every triangle. Every graph in this
check is finite, simple, connected and undirected.
Lengths are unit link counts. Only observations change.

1. Predict that the shortest odd return to $h$ has the
   length of the shortest path from $(h,0)$ to $(h,1)$
   when each signed link $uv$ joins $(u,b)$ to
   $(v,b\mathbin{\oplus}a_{uv})$ for both parities $b$.
   Count shortest returns, distinguishing both directions.
   Require invariance of length and count under vertex
   flips and independent agreement with direct walk
   enumeration. Treat an unreachable copy as infinite.
2. Predict two alternative formulas. One minimizes cycle
   length plus twice the distance from the record to an
   odd simple cycle. The other uses a single ordinary
   breadth-first tree. Let $d_u$ and $p_u$ be the depth
   and path sum from $h$ to $u$. Predict

$$
L_h = \min_{uv:\ p_u\oplus a_{uv}\oplus p_v=1}
   (d_u+1+d_v).
$$

   Use infinity on an empty minimum. Try either order of
   neighbors. Verify the tree certificate in Lean. Also
   predict that marking just one uncovered incident link
   $hx$ gives $1+d_{G-hx}(h,x)$, including bridges.
3. Check a square with a tail of one link, zero signs
   and all connected labeled graphs through five sites,
   every assignment modulo flips, each source, and a
   new pseudorandom flip per assignment. Use Python's
   `Random(79+n)` for size $n$. Keep six sites, a longer
   tail, a figure eight and multiple shortest routes
   for a check after code and proof freeze. Use direct
   enumeration of closed walks at the minimum through
   five sites, then simple cycles and both tree orders
   on all larger graphs. Any disagreement invalidates
   the corresponding computation. No production run
   until these checks and prospective coverage estimates.
4. Separately challenge a transmission bound with both
   a moving and a stationary observation site. Keep
   erasures, waiting and the two observation rules
   explicit. The static length calculation alone has
   no implied unit of elapsed time.

## What a snapshot can tell us

The lift is a bookkeeping device for paths. Given any
walk from $h$, there is exactly one walk upstairs starting
at $(h,0)$ with that projection. Its second coordinate
is the sum so far. Thus the endpoint $(h,1)$ tests
odd return. Flipping a subset of sites, with indicator
$f$, changes an open sum by $f(\mathrm{start})\oplus
f(\mathrm{end})$. For closed walks the two terms cancel.
The shortest length and its multiplicity are unchanged.
Use the number of shortest directed routes to the other
copy, including a route and its reverse separately.
They cannot coincide because a walk equal to its reverse
would have even sum on a loopless graph. A shortest
route cannot repeat a lifted vertex. When finite it
therefore takes at most $2n-1$ links.

### A certificate on the original graph

The path to $u$, link $uv$ and reversed path from $v$
provide an odd walk of length $d_u+1+d_v$ whenever
the tree sums disagree across that link. Conversely,
an odd walk contains a mismatching link. If all links
agreed, their sums would telescope. For a mismatch
traversed from $u$ to $v$, the two remaining segments
of the walk cost at least $d_u$ and $d_v$. This proves
the tree formula for every choice of shortest paths.
The proof never requires path uniqueness or a triangle
condition. It also tests equivalence of two assignments.
Use their sum as the label. No mismatch means they
differ by vertex flips alone. Since every mismatch
witnesses a difference on some loop, the converse holds.

[V-018](../../verification/Universe/Return.lean)
proves the result as an equivalence for **every** finite
threshold, covering absence of any odd return. Its
hypotheses require symmetric labels, a zero root depth,
depth increasing by at most one across any link and
one actual path of the declared depth and parity to
each site. A breadth-first tree supplies these data.
The additional flip theorem maps a path to another
of the same length in the relabeled graph. The first
Lean draft left the precedence of binary XOR implicit
in several equalities. Its types did not express the
intended test. Parentheses in the definitions and
[independent contracts](../../verification/Contracts.lean)
make the parity comparisons explicit.

### Cycles, tails and one marked link

For any odd simple cycle $C$, take a shortest route
to it, go around once and retrace the approach. This
gives the upper bound $2d(h,C)+|C|$. Conversely, take
a shortest odd walk and split out the segment between
a first repeated vertex and its previous occurrence.
That segment is a simple cycle or a two-step reversal.
An even segment could be removed, so it is an odd
simple cycle. Both remaining segments cost at least
the distance to the cycle. Hence

$$
L_h=\min_{C\ \mathrm{odd\ simple}} (2d(h,C)+|C|).
$$

For a square with a one-link tail whose free end is
$h$, the answer is six. There is no simple cycle through
the source. This is the smallest such example when
triangles are even. With only $hx$ marked, every odd
simple cycle contains $hx$, hence contains the root.
Its best cost is one plus the shortest alternate route
from $h$ to $x$ with that link deleted. A bridge there
gives no signal. An incident link with a common neighbor
would put a one on a triangle and is excluded when
choosing a fresh sign.

### Checks through five

[The test](check_return_length.py) uses one representative
per assignment after setting a spanning tree to zero
by vertex flips. It enumerates the remaining bits subject
to the triangle equations. On 728 labeled graphs of
size five, 4,600 source and assignment cases passed
every check, including 60 finite cases with no simple
odd cycle through the source and 180 with more than
one pair of shortest routes. The direct enumeration
omits immediate reversals since removing one preserves
parity. The zero assignment needs no search. No prediction
changed. Reserve the full six-site set and fixtures.
