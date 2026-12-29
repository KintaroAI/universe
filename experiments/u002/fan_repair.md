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
