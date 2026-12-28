# U-005a.06 · Can a local signal catch a receding target?

## Protocol before signal trials

So far, comparison across clocks has required an outside observer.
The graph rule specifies no message. Add a **passive diagnostic**
asking how far one bit could spread if it were copied at interactions.
This adds a memory and transmission rule. The bit cannot affect the
graph. It does not establish a physical signal, a universal speed
or a mechanism for storing information in the unmarked dynamics.

### Selected-edge relay

Start with one marked sender and an unmarked target. On an event,
if either end of the selected edge has the bit, give it to **both**
ends and the new child on a split, or to the survivor on a merger.
All other sites keep their state. Follow the target at its old
parent on a split and through any merger. A merger with a carrier
counts as delivery, so record how often it causes first receipt.
No signal crosses any other link during that update. Use uniform
edge selection. Begin on the transfer-only tree.

Let $d$ be the shortest distance from any carrier to the target.
For $d>0$, predict that the conditional probabilities of a one-hop
increase and decrease per graph event are respectively

$$
p(d-1)/m,\qquad [1+(1-p)(d-1)]/m.
$$

Predict that an initially adjacent target always receives the bit.
Beyond one hop, for $p>1/2$ we expect **nonzero probability of
permanent failure** on a tree even though every waiting step is
local. At pure splitting predict eventual receipt from $d_0=2$
with probability $1-e^{-1}$ and from $d_0=4$ with probability
$1-2.5/e$. At or below half splitting predict certain delivery.
Compare a frozen connected tree, where eventually every target
should receive the bit.

### Checks and decisions

- Independently enumerate every labeled tree of two through five
  sites, every nonempty connected set of carriers and every outside
  target. Compare all actual rewrites to the proposed changes.
  Include both orientations for each subdivision. A counterexample
  invalidates the reduction.
- Derive eventual receipt and the finite probability $F_L(d)$
  of delivery before first reaching separation $L=12$. Check
  $F_L$ independently by rational elimination. Test actual graph
  updates on paths and binary trees of size 15. Use sender 7 and
  the lowest numbered site at distance 1, 2, 3, 4 or 6. Set
  $p=0.50,0.80,0.95,1$. Stop on delivery, at $L$, or after
  1,024 events, whichever occurs first. Preserve unresolved runs.
  Give delivered trials score one and barrier hits zero. Score
  unresolved trials by $F_L(d)$ at cutoff. Require each score mean
  to agree with its initial $F_L$ within five standard errors or
  five counts, whichever is larger. Also report raw lower and upper
  bounds from treating unresolved runs as failures or successes.
  The infinite-time result must come from proof.
- Frozen control on the same starting trees, 64 uniform edge
  selections without graph changes, passing the bit along each
  selected edge. Compare arrival fractions with the binomial
  tail for at least $d_0$ successes with probability $1/14$.
  Require agreement within five binomial standard errors or five
  counts. This control has no geometry change and no barrier.
- Use 16,384 trials per cell in development, IDs 0–16,383, and
  again in confirmation, IDs 16,384–32,767. Use
  [standard generator keys](../u001/dynamics.md#reproduction)
  (54, shape, initial distance, percent, ID, channel), with shape
  0 for path and 1 for tree, channels 0 for events and 4 for sites.
  For the frozen case use percent 0. A finite delivery deficit in
  a graph with loops will need a separate test and proof.
