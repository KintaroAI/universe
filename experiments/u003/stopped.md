# U-003b.04 · Can a crooked emission cloud be invisible outside?

[Local current](current.md) · [Direction problem](cloud.md) · [Probe rule](../u004/response.md)

## Protocol before exact examples

The previous angular design suggests using the same links
for emitted disturbances and ordinary current. Test whether
this removes the need to prepare an isotropic shell at all.
No symmetry assumption about the emitter's surroundings.

Start with a finite connected network, symmetric positive
conductance on each edge, and nonempty clamped outer boundary.
Use the steady linear current from rest. Send a mark from the
core. At each visited site choose whether to stop **before**
the next direction is drawn. If continuing, use the current
conductance to each neighbor divided by the site's total.
It may be an irregular region, a time limit, or a decision
depending on the entire past. Keep all flights off the clamped
boundary. Assume finite expected number of steps. A mark passes
without transferring inventory and ends in one local merge.

1. Predict that the difference between steady potentials for
   unit point loss and for expected terminal loss equals
   expected departing visits divided by total conductance at
   each site. All sites with zero such visits should see
   identical potential, and every bond between them identical
   current. Try to prove this for arbitrary stopping policies.
   Test immediate stopping, one hop, two hops, first exit
   from an asymmetric set and a decision using previous sites.
2. Try to reverse this result. Given a positive distribution
   of terminal losses, is exact exterior equality sufficient
   for such a mark process? Predict that nonnegative potential
   difference everywhere is necessary and, with support
   away from the boundary and no leakage, sufficient. Look
   for exterior equality masking an impossible interior.
   A successful converse must actually construct the process.
3. Start on paths, a small two-dimensional grid and an
   asymmetric weighted graph. With exact rationals compare
   transition trees, an absorbing chain and independently
   solved stationary fields as applicable. Reserve a nonconvex
   stopping region, a nonsymmetric graph with a cycle and nonuniform
   conductances, targets with mass at the core, two origins
   and controls using prospective direction selection or
   different transport weights. Seek the smallest offending
   graph by increasing size under stated boundary tests.
   Reject the claim on any unexplained nonzero exterior
   residual or failed reconstruction within its assumptions.
4. Keep a finite-time control. A delayed collision cannot
   reproduce the turn-on of an instantaneous sink. Seek a
   leading correction that a measurement can separate from the
   static degeneracy. Leave that comparison to a new test.

No random sampling or fitted mass. V-030 will check the finite
identity independently of any physical identification.
