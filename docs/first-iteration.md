# What grew, what got closer, and what an observer could measure

[Universe 2.0](../README.md) · [Exact results and limits](../LAWS.md) · [Full log](../RESEARCH_LOG.md) · [Next experiment](../experiments/u001/fair.md)

**First iteration, 28 December 2026.** A graph can grow from one site
and expand old distances. Under the same local rule it can also grow
while old distances shrink. The difference depends on how the shortest
routes change. We can calculate that competition directly. We have
yet to recover a physical law or a stable three-dimensional geometry.

## What went into the model

A site has no coordinates. Two neighboring sites share a link.
A split creates a child next to the parent. In the main experiment
one old link moves from parent to child and another, if available,
is shared by both. A merger contracts one link and removes duplicate
connections. The first split needs a special rule since an isolated
site has no link to choose.

We count sites, measure distance in hops and follow old marks through
mergers. A mark stays at the parent during splitting. Each is a
choice of measurement. [Changing the observer convention](../experiments/u001/sensitivity.md#results)
changed growth, particularly at short separations. We left the physical
volume of a site open.

## Expansion and dimension separated

On a tree, a unique path connects any pair. On a graph with loops,
a split can lengthen a pair's separation only when every shortest
route needs the moved link. A merger can shorten it by removing
one step on **any** shortest route. This asymmetry yields an
[exact expected change](../experiments/u001/drift.md) for each
pair. The calculation passed all 7,521 small-graph pairs.

![Old distances initially grow on prepared graphs, then turn down at 80% splitting. The measured dimension changes with radius.](../experiments/u001/scale.png)

[Prepared starts](../experiments/u001/scale.md#results) above. In a
separate [one-site test](../experiments/u001/origin.md#results) the
127 original probes had the following mean distance multipliers by
1,048,576 sites. Errors are one standard error across independent
graphs. Merged pairs count as zero.

| Split probability | Distance multiplier | What happened to the old markers |
| --- | ---: | --- |
| 80% | 0.558 ± 0.019 | They got closer together. |
| 95% | 5.425 ± 0.058 | They spread apart. |

Neither ball counts nor [6.98 billion simulated walks](../experiments/u001/diffusion.md#results-on-generated-graphs)
showed a sustained three-dimensional range. Walks share underlying
graphs. Their number measures computational work, while the number
of independent graphs sets the replication count.

## A forecast and its failure

Watch one contact until it disappears, count a tick, then watch
another. Under uniform link selection, every such clock has the same
conditional tick probability. Combining that probability with the
shortest-path calculation predicts a rate per mean contact tick.
Holding that rate fixed over a finite interval is an approximation.

At 95% splitting, the [initial links predicted](../experiments/u005/forecast.md#growth-from-shortest-paths)
a multiplier of **1.403** over one mean tick of 256 clocks.
The held-out mean was **1.402 ± 0.005**. The calculation used
the known split probability, with no fitted growth rate. An
earlier constant fit still predicted individual runs better.

![A large change in the split rate moves the mean close to the one-tick prediction, but reverses the predicted sign by two ticks.](../experiments/u005/switch.png)

After [switching from 95% to 80%](../experiments/u005/switch.md#results),
the forecast based on the initial links predicted 0.9% growth
over two ticks. Measured distances **fell 5.7%**. The geometry
had changed enough to reverse the mean rate by a quarter tick.

## A local observer faces a different problem

One clock can wait an exceptionally long time. In the simpler tree
model, an off-path contact at 95% splitting gives a [first-tick
distance](../experiments/u005/first_tick.md) with mean ten times the
initial distance and infinite variance. This proof applies to trees
without sharing. Even in graphs with loops, [discarding slow clocks](../experiments/u005/forecast.md#one-observer-versus-many)
changed the measured expansion.

The graph has no built-in messages. We added a passive bit that
spreads across a selected link. This supplied a way to test whether
two observers could exchange readings.

- On a tree at 95% splitting, a target four hops away has only an
  [11.80% chance of ever receiving the bit](../experiments/u005/signal.md#eventual-delivery).
  With sharing on an initially branched tree, [36.95% had already
  received it](../experiments/u005/relay.md#finite-results) by three
  units of exposure, the accumulated conditional tick probabilities.
- On graphs grown from one site, [5,169 of 8,192](../experiments/u005/echo.md#confirmation-counts)
  four-hop targets received the message by the same exposure at 95%.
  Only 207 distinct replies had reached the sender. A [longer wait](../experiments/u005/late.md)
  recovered some replies. The completed round-trip reading still
  failed to measure initial distance reliably.
- A [moving contact clock](../experiments/u005/race.md#proof) cannot
  have a systematic mean rate difference from a stationary one under
  uniform sampling and a common stop of finite expected exposure.
  Conditioning on which observers happened to move can create an
  apparent shift.

## Why gravity and later tests remain open

[Local feedback](../experiments/u002/feedback.md#result) prolonged
triangle lifetimes. The triangles failed the joint tests of survival,
replacement of constituents and repair. A deficit of about nine
births near one group was [predicted by differences in link exposure](../experiments/u003/exposure.md#result).
The unexplained difference was $0.074\pm0.226$ sites. There is no
verified persistent body or source for a free-fall or orbit test.

## What can we remove next?

The 95% split probability was an input. If contractions are allowed
only when they reverse a legal split, a fair coin can already produce
growth in **site count**. At three or more sites [at most two thirds](../experiments/u001/bias.md)
of proposed directed contractions can succeed. This gives a minimum
expected gain of one site per six attempts. Retaining rejected
proposals is essential to the result.

[U-001g.04](../experiments/u001/fair.md) will test whether that simpler
choice can also grow old distances and sustain cycles. The unrestricted
fair coin and the 95% reference will be the controls.
