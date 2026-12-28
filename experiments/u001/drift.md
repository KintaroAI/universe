# U-001d.02 · What sets the direction of distance change?

## Prediction before enumeration

Consider a pair of distinct sites $a,b$ in a connected, finite, simple
graph. One operation follows the [four-rule protocol](dynamics.md)
with split probability $p$. The pair follows the original vertices at
a split. Write $m$ for edge count and $d$ for initial hop distance.

Let $M$ count the edges on **any** shortest path between the pair. Let
$C$ consist of the edges on **every** such path. For $e$ in $C$ and an
endpoint $v$, count the distinct links $k_v$ that can continue from $v$
away from $e$ along a shortest path of the pair. A terminal site has
$k_v=0$. Set $h_v=k_v/(\deg v-1)$ with $h_v=0$ at degree one. We predict

$$
m\,\mathbb E[\Delta d\mid G,a,b]=p S-(1-p)M,
$$

where $S=0$ for leaf or share, $S=|C|$ for transfer and
$S=\sum_{uv\in C}[1-(h_u+h_v)/2]$ for both. In particular,
$0\le S\le d\le M$. On a path we expect $S=1$ for both regardless of
distance, so a split must have probability above $d/(d+1)$ for positive
expected one-step drift. No such inference about late dynamics follows
without tracking how the geometry changes.

### Falsification test

Compare the expression computed from path membership with all actual
single-event distances on every connected labeled graph with 2–5
vertices. Check every unordered pair, uniform orientation and admissible
choice of second neighbor using integer or rational weights. Test the
split and merge coefficients separately. Preserve the first counterexample
if any. Look for an independent argument or counterexample on larger
graphs before claiming a general law. If confirmed, use the identity to
diagnose how paths can grow more slowly than trees under the same event
schedule.
