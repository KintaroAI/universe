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
