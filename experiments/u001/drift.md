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

## Result and proof

**The prediction holds.** A merge has more ways to shorten a distance
than an insertion has to lengthen it. Even a very high split probability
can be insufficient for distant sites.

**Contraction.** Contracting an edge on a shortest path removes one
step. Conversely, lift a shorter path from the contracted graph. It can
visit the merged vertex only once. At most one link is needed to reconnect
the two sides or to recover a marker at an endpoint. Thus the shorter
path must have length $d-1$ and its lift is a shortest path containing
the contracted edge. Exactly $M$ of the $m$ choices shorten the distance.

**Transfer.** Splitting at $v$ sends its neighbor $x$ to a new child $w$.
The replacement $v,w,x$ costs at most one extra step. Projecting $w$
back onto $v$ gives an old walk no longer than the new path. An
unchanged-length path must therefore project to an old shortest path
with no collapsed step. When the transferred edge can be avoided, an
unchanged path already exists. Otherwise every shortest path uses that
edge, so transfer alone must increase the distance.

**Transfer with sharing.** For an unavoidable edge the only possible
lift of the same length replaces $x,v,y$ by $x,w,y$ (in either order).
Here $y$ has to continue an old shortest path from $v$. This cannot work
at a marked endpoint because its marker stays at $v$. Of the other
neighbors available at $v$, exactly the fraction $h_v$ permits this lift.
The two orientations are equiprobable. Their mean failure probability
is $1-(h_v+h_x)/2$. Summing over the unavoidable edges proves the
formula. Leaf and share preserve every old path.

An independent reviewer derived the same result before seeing the
prediction. Coincident markers stay together. With no links, edge
sampling is undefined.

### Why the initial graph matters

For distinct sites the drift is positive exactly when $S>0$ and
$p>M/(M+S)$. For the combined rule the threshold equals $1/2$ only
for adjacent sites. Equality requires a unique shortest path and no
chance of sharing a continuation, impossible with an internal vertex.

On a tree $M=d$. Each internal path vertex contributes twice to the
sharing correction, once from each incident path edge. Hence for both

$$
S=d-\sum_{v\text{ internal to the path}}\frac{1}{\deg v-1}.
$$

An internal vertex of degree two cancels a whole unit of potential
growth. A vertex of degree three cancels half a unit. On a simple path
even $p=0.95$ gives **negative** initial drift for $d>19$ and zero
at 19. A path of the same length through degree-three branch points
has $S=(d+1)/2$ and positive drift at $p=0.95$. Neither conclusion is
a prediction that the sign stays fixed as the graph changes.

### Exhaustive check

[check_drift.py](check_drift.py) lists shortest paths by permutation.
It then runs the actual rewrites and measures every pair by breadth-first
search, weighting split choices with exact fractions. All five coefficients
agreed on **7,521 pairs in 771 graphs**. The last four columns partition
pairs by $S$ under the combined rule.

| Vertices | Graphs | Pairs | Zero | Between 0 and 1 | One | Above 1 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 1 | 1 | 0 | 0 | 1 | 0 |
| 3 | 4 | 12 | 0 | 0 | 12 | 0 |
| 4 | 38 | 228 | 12 | 0 | 180 | 36 |
| 5 | 728 | 7,280 | 740 | 120 | 4,680 | 1,740 |

Run `python3 experiments/u001/check_drift.py` from the repository root
(Python 3.12.3, standard library, CPU). The omitted intermediate class in
the command output is the remainder of each row. The transcript is in
`experiments/U-001d.02/enumeration.txt` under the NAS root.
