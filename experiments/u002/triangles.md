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
