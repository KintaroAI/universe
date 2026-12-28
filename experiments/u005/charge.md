# U-005b.01 · What can the interior moves conserve?

## Protocol before calculation

[Full reachability](../u001/reachability.md) prevents any
nonconstant function of unmarked shape from being conserved
by every move. Separate ordinary splits with sharing and their
inverses from the boundary actions at leaves, the pair and
singleton. This is an algebraic restriction on allowed moves.
Do not add labels or field variables. Keep connected simple
shapes on at least three sites.

1. Predict $D=2n-m$ classifies the connected components for
   ordinary moves. Any two graphs with the same $D$ should
   be connected with one spare site beyond the larger size.
   Test all pairs through five sites and the first counterexample
   to this prediction if any.
2. Look for an additive local representative. Allow general
   symmetric link weights depending on the two endpoint degrees,
   plus constant coefficients times the number of triangles
   and the number of bridges. This includes all sums of vertex
   functions of degree, by distributing each contribution over
   its incident links. Predict a single nontrivial direction,
   proportional to $\sum_v(4-k_v)=2D$. Test the linear constraints
   by exact elimination on finite degrees before using them
   as a general argument. Verify every local transfer and the
   exceptions using the actual output of the graph rewrite.
3. Restore a fallback in a path and require the same conservation.
   Predict the only solution vanishes. Check a wrong degree
   offset as a negative control. If local continuity survives
   only in the interior, test whether a simpler dynamics using
   just those moves can reproduce any earlier predictions.

Call the proposed signed sum **charge** for this calculation.
The name denotes a conserved count. No force, energy,
gravitational mass or electric charge is identified with it.
