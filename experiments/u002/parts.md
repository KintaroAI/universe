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
