# U-005a.01 · Can observers measure expansion with local events?

The [clock hypothesis](../../docs/foundations.md#3-what-does-a-clock-measure)
asks whether elapsed time could be reconstructed from interactions.
The [regional test](../u003/exposure.md#result) found different
interaction counts under identical microscopic rates. Test whether
observers can avoid this bias by counting a particular interaction.
This can be studied without a persistent mass. It leaves motion,
signal exchange and gravitational time dilation for later tests.

## Protocol before clock trials

### Two local processes

At a marked site, choose a neighbor uniformly and monitor the contact
between the two marked sites. Follow both through external contractions
and keep them with the parents at splits. **A** records one tick when
the contact disappears or its two sites coalesce. Immediately choose
another current neighbor of the center. **B** counts splits for which
the center itself is the parent. Keep the same center after coalescence.
Neither detector changes the graph.

Under uniform oriented edge sampling, predict the conditional means

$$
\mathbb E[\Delta A\mid G]=1/m,\qquad
\mathbb E[\Delta B\mid G]=p k/(2m)
$$

where $k$ is the center's pre-event degree. The first rate should
be the same at high- and low-degree centers, even if the watched
neighbor was chosen differently. The second should differ. Also
record a diagnostic weighted count **W** that adds $2/(p k)$ per
B event. Its expected rate matches A by construction, at the cost
of using degree and $p$. W is not independent evidence for agreement
between natural clocks.

Check the conditional probabilities by enumeration of every oriented
contact on the small graphs. Compare contact expiration to actual
loss of adjacency. In history tests verify observer positions and
ticks against explicit contact inspection.

### Trial design

- Use the single-site graph, transfer with sharing, uniform edges
  and independent event types. Primary rate 95%. Retain 80% as a
  contrasting growth history. One uninterrupted stream per graph.
  On first reaching 127 sites, mark all of them as **distance probes**.
  Allow the graph to grow to 16,384 before starting the clocks.
- Place 256 timekeepers uniformly without replacement among current
  sites. From the rest take 128 with the highest and 128 with the
  lowest degree. Break ties in shuffled order. These 256 comparison
  observers do not set the measurement times. Keep all observers
  even when several share a site. Count A, B and W separately.
- Measure when the mean timekeeper reading first reaches 0.5, 1,
  1.5 and 2 ticks. Record overshoot and actual site counts. Use a
  safety cap of $2^{21}$ sites or $2^{23}$ attempts. Record every
  capped history and treat a missing reading as a failure to provide
  a complete clock. Population and update counts are diagnostics.
  Reading many observers at once uses an external comparison of
  records. No synchronization mechanism is assumed to have emerged.
- Use IDs 0–127 for development and 128–255 for confirmation. Use
  the [previous generator](../u001/dynamics.md#reproduction) with
  keys (50, percent, ID, channel) for events, sites, placement and
  neighbor choices, channels 0, 4, 8, 9. Give each observer an
  additional final word, its index, on channel 9. Evaluate distances
  by integer breadth-first search on both GPUs, validating a CPU
  replay first.

### Clock decisions

Compute means separately within each graph. At the last reading flag
a high-minus-low A or W difference further than four paired standard
errors from zero. Predict greater B counts in the high-degree group
by at least three standard errors. Record the fraction of comparison
observers with zero ticks on A. This tests how informative a single
observer could be. Shared rates in expectation are insufficient
for a reliable clock or a relativistic time law.

### Expansion prediction using tick counts

Use only the earlier [late multiplier](../u001/offset.md#confirmation-results)
1.29 per population quadrupling and the measured large-graph edge
ratio $m/N\simeq2.013$ at 95%. Approximating the population drift
by 0.90 per event and the tick rate by $1/m$ gives

$$
\kappa=0.90(2.013)\frac{\ln 1.29}{\ln 4},\qquad
R(C)\simeq\exp(\kappa C).
$$

Here $C$ is the **observed** mean timekeeper reading. This forecast
has empirical inputs. The clock itself uses none of them. The
exponential is a benchmark from changing variables, not a dynamical
rule. Also compare the first-order approximation $1+\kappa C$.

For each graph freeze the probe distances at clock start. Follow all
pairs with positive starting distance, counting later coincidences
as zero. Split them into equal-count quartiles by that starting
distance, breaking ties by marker numbers. Compute the ratio of
distance sums within each quartile and overall. Test the prediction
at every reading. Require the absolute mean of the fractional error
$R/\exp(\kappa C)-1$ plus three trial standard errors below 10% for
**each** quartile, each reading and both cohorts. Test the overall
ratio separately. Do not refit on failure. At 80%, predict a final
overall mean ratio below one even after adding three standard errors.

A pass would support an approximate relation between two internal
measurements in a finite graph. It would leave open whether different
kinds of clocks agree and whether physical observers can exchange
and synchronize readings.
