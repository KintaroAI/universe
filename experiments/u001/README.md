# U-001 · Can a growing graph expand?

[Research plan](../../RESEARCH_PLAN.md) · [Tree simulation](geometry.py) · [Single-event proof](rewrites.md) · [Dimension controls](calibration.md) · [Current step](../../AGENTS.md#current-step)

**The choice of connections changes even the sign of the result.** With a
60% split probability, both rules grew the graph from 63 to about 75 nodes
on average. The original markers got **30% closer** with the first rule
and **19% farther apart** with the second.

This pilot tests one prerequisite for expansion. It leaves the emergence of
three dimensions and a physical clock open.

Later tests give an [exact formula for graphs with loops](drift.md),
compare [four update rules](dynamics.md#results) and test [larger
sizes](scale.md). The results below describe the original tree pilot.

## Reproduce the experiment

From the repository root, run the following with Python 3. The results below
use Python 3.12.3 and the standard library.

~~~sh
python3 experiments/u001/geometry.py
~~~

Start with a complete binary tree of 63 nodes and put one passive marker on
each. Measure distance by counting links on the shortest path. Keep the
original 1,953 pairs throughout, including pairs whose markers merge and
have zero separation. This avoids substituting newly created distant nodes
for the original observers.

Each run consists of 60 events. With probability $p$, split according to
one of the following rules. Otherwise contract a uniformly sampled link,
combining its endpoints and retaining their markers and other connections.

- **Leaf** picks a node uniformly, then adds a new neighbor connected only to it. This implements the simplest graph split in the [article](https://kintaroai.com/blog/2026/02/06/universe-2.0-concept/).
- **Insert** picks a link uniformly, then splits one endpoint so that the new node lies between the two old neighbors. This transfers one connection to the new node.

On a split the original marker stays with the old node. Markers never
affect event selection. Time here counts updates. The experiment has no
background coordinates, mass labels, prescribed expansion rate for
distances or local feedback.

For each $p$, use 1,024 paired trials. Trial $i$ from 0 to 1,023 uses seed
$2i$ for the event sequence shared by the two rules and $2i+1$ for site
selection in each run. The 50% case checks balanced events. The 100% case
isolates splitting.

## Results

$D$ is mean distance across the fixed marker pairs within one run.
The table reports the mean of $D_{\rm final}/D_{\rm initial}$ across trials,
its standard error across trials and the analytical expectation averaged
over the sampled event sequences.

| Split probability | Rule | Mean final nodes | Distance ratio | Standard error | Prediction |
| ---: | --- | ---: | ---: | ---: | ---: |
| 0.5 | Leaf | 63.352 | 0.6177 | 0.0029 | 0.6171 |
| 0.5 | Insert | 63.352 | 1.0041 | 0.0060 | 1.0057 |
| 0.6 | Leaf | 75.104 | 0.7007 | 0.0027 | 0.7012 |
| 0.6 | Insert | 75.104 | 1.1934 | 0.0062 | 1.1952 |
| 1.0 | Leaf | 123.000 | 1.0000 | 0.0000 | 1.0000 |
| 1.0 | Insert | 123.000 | 1.9728 | 0.0060 | 1.9677 |

## Why the sign changes

A pair at distance $d$ in a tree with $m$ links has a unique path of $d$
links. A uniformly chosen link lies on that path with probability $d/m$.

- Contracting a link on the path shortens it by one.
- Attaching a leaf never changes the path.
- Inserting a node on the path lengthens it by one.

For one random event the expected changes follow immediately.

$$
\mathbb E[\Delta d\mid d,m]_{\rm leaf}=-(1-p)\frac{d}{m},
\qquad
\mathbb E[\Delta d\mid d,m]_{\rm insert}=(2p-1)\frac{d}{m}.
$$

The same equations apply to the mean over pairs by linearity. For a
fixed sequence of events, multiply the current expected distance by
$1-1/m$ for a merge, $1$ for a leaf split, or $1+1/m$ for an insertion.
The insertion model's factors telescope to $m_{\rm final}/m_{\rm initial}$.
The simulator computes distances from the actual tree. A separate function
computes the prediction from the event sequence alone.

## What remains open

Both rules preserve a tree. Neither can create a loop from this seed.
Subdivision also makes the distance grow in proportion to link count in
expectation. A uniform three-dimensional expansion at fixed volume per
quantum would instead give a characteristic length proportional to $N^{1/3}$.
A growing mean distance is only a first check.

The [follow-up test](rewrites.md) showed how to create a loop and lengthen
an old distance in a single split. Testing sustained expansion requires
multiple seed graphs and sizes.
Measure the number $B(r)$ of nodes within $r$ hops of a typical node and
estimate $d_{\rm eff}=d\log B/d\log r$ away from the single-link and
finite-size limits. Look for a stable range near three that widens with
system size. Check whether marked pairs at different initial separations
share a common fractional growth rate, and repeat with alternative marker
inheritance rules.
