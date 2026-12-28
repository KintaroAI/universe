# U-002a.01 · Can a triangle persist while its sites change?

## Protocol before enumerating local events

A graph cycle is the simplest closed route in this model. A triangle
is also created directly by a local split, so finding one in a snapshot
has little evidential value. The question is whether a **particular**
local arrangement remains identifiable as the sites change.

Use the uniform-edge transfer and sharing rule with probability $p$
of splitting at a successful event. Start with an unordered triangle,
assigning each corner a role only for tracking. Retain each role on
its old site when possible. External contractions carry the affected
role to the merged site. A contraction that identifies two roles ends
the track. When a split breaks a triangle edge, allow the role on the
splitting parent to move to its child **only** if this restores the
triangle immediately. Otherwise end the track. Do not search for a
new nearby triangle after losing the old one.

Call this the **switching** tracker. Compare it to the **fixed**
tracker in which no split can move a role. Neither can influence
the graph. Count a switch only on a successful move to a new child.
A mere change of vertex name on a merger is insufficient for turnover.

### Prediction and decision

For any marked triangle with corner degrees $k_i$ in a graph with $m$
edges, predict these conditional probabilities of losing the triangle
during the next event,

$$
P_\text{fixed}=\frac{3}{m},\qquad
P_\text{switching}=\frac{3-p\sum_{i=1}^{3}1/(k_i-1)}{m}.
$$

We also predict that corner $i$ switches with probability
$p/[m(k_i-1)]$. Check against actual split and merge outcomes on
every triangle in every connected labeled graph with 3–5 sites. Use
rational probabilities and compare both event types separately.
Seek a proof or retain the first failure.

The switching tracker has an advantage by construction. Beating
the fixed tracker cannot by itself establish stability. If the
formulas hold, use them to match degree profiles when comparing
different surrounding structures. Require an additional perturbation
test before interpreting lifetimes as evidence for a candidate
matter pattern. Persisting roles still have ancestry in the original
sites. This tracker measures replacement of graph vertices. It leaves
open how much history the pattern retains.

## Proof and enumeration

A fixed marked triangle survives every operation away from its three
edges. This includes a contraction joining one corner to an external
site. Its image is still a triangle on three distinct sites. Splitting
one of the triangle's edges removes a required link and contracting
one identifies two corners. Both choices of event select each edge
with the same probability. The conditional failure probability for
the fixed tracker is therefore exactly $3/m$, independent of $p$.

For the switching tracker, take an oriented triangle edge from corner
$i$ to another corner. Transferring it moves the link to the child.
The remaining two corners retain their mutual link, so the child can
fill the parent's role if and only if the third corner is shared.
The chance of sharing it is $1/(k_i-1)$. Exactly two orientations
start at $i$, each with probability $p/(2m)$. Their contributions
give the predicted switch probability. The three possible switches
are mutually exclusive. Subtracting their total probability from the
fixed failure rate proves the second formula.

For example, a single triangle has three degree-two sites. A pure
split always breaks the fixed triangle and always preserves a
triangle with one child substitution. A merger destroys both. This
shows why persistence depends on the definition of identity.

[Exact enumeration](check_triangles.py) agreed on all 1,149 marked
triangles, including triangles with other routes between their sites.
Run `python3 experiments/u002/check_triangles.py` from the repository
root with Python 3.12.3, standard library. The prediction was frozen
at `ec29b2c`. The NAS transcript is `experiments/U-002a.01/enumeration.txt`.
These probabilities condition on the graph **before** one event.
We cannot multiply them along an arbitrarily selected surviving
history and call the product an unconditional survival probability.
