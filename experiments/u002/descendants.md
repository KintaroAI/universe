# U-002a.05 · Can any descendant of a triangle last?

## Protocol before enumeration

The [one-track turnover bound](inverse_turnover.md) selects
one history for a triangle. Remove the chosen parent and
give a family every opportunity to continue. Under
[distinct changes](../u001/distinct_moves.md) with no ceiling,
start at any triangle on $n\ge4$ connected sites. Keep a
triangle if all its corners and edges survive. On loss of
one edge in a split, take **both** possible daughters if
the third corner was shared. Otherwise the track ends.
If a corner is erased, consider every compatible inverse
parent as its replacement, requiring three separate sites
forming a triangle. Keep multiplicity when histories rejoin.
Do not jump to a neighboring triangle while the original
is intact. Stop all tracks at the first visit to three sites.

Call a triangle special if exactly one outside site touches
it and that site touches at least two corners. Give it weight
11 and every other triangle weight 10. Sum these weights
to obtain $M$ for a family of $m$ tracks. Let $Z'$ count
all next adjacency changes.

1. Predict $Z'\mathbb E[\Delta M\mid H]\le-6m$ on every
   history $H$ before stopping. Check whether equality is
   possible. Require also $M_{\rm next}\le21m$ for every
   outcome. Compare with the unweighted count where the
   upper drift may be zero. Test the counts of losses and
   weight changes separately.
2. Deduce a bound on survival to $j$ [one-channel
   ticks](../u005/distinct_contact.md) and on reaching $g$
   successive generations along any line of descent. Predict
   upper bounds $1.1(7/9)^j$ and $1.1(21/23)^g$ respectively
   before stopping. Count generations on internal split
   success. For the unstopped experiment add $(2/5)^{n-3}$
   for possible boundary visits. No independent clock or
   independent daughter assumption. Check the finite
   probability argument in Lean as V-012.
3. Check directly against all distinct outcomes and all
   triangles on every connected labeled input of four and
   five sites. Reserve all six-site inputs and larger
   pendant, diamond, clique and highly overlapping examples
   until the argument and code are frozen. One violation
   rejects the corresponding claim. No random seeds.

A family that never changes while no observations occur
may still live forever. Bounds on joint events with a
clock do not bound survival conditional on its reading.
The next experiment should measure actual frequencies
and compare to one preselected track.
