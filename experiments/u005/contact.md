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

## Proof of the clock rates

A contact between two distinct adjacent sites disappears precisely
when its own link is selected. A transfer removes that link, even
if there is another two-hop route. A merger identifies the two
sites. Every other event leaves the two sites distinct and adjacent.
There are $m$ equally likely links, so the tick probability is
$1/m$. Selecting one particular site as the parent of a split
requires a split and one of its $k$ outward orientations among $2m$.
The B rate and the W correction follow directly. They are conditional
means, without a claim that increments are independent.

[Enumeration](check_contact.py) agreed for all 8,588 oriented
contacts across 771 small graphs. For validation IDs 3000–3001 at
both probabilities, CPU inspection checked the actual adjacency
after every one of the first 4,096 clock events for all 512 observers
per graph. The full CPU and both GPU runs produced byte-identical
clock, checkpoint and distance files.

## Reproduction

Run the [driver](run_contact.sh) with an empty output directory.
The [simulation](contact.cu) uses CUDA 12.0.140, GCC 12.4, OpenMP
and the same integer searches as U-001e.01. Even IDs used the RTX
3090 and odd IDs the RTX 4090. The [analysis](analyze_contact.py)
uses Python 3.12.3 and NumPy 2.4.2. Counts and distances are
integers. W and the analysis use double precision.

~~~sh
mountpoint -q /data && bash experiments/u005/run_contact.sh /data/universe/experiments/U-005a.01
~~~

In the CSVs, reading numbers 0–4 denote half-tick increments.
Indices 0–255 are the timekeepers, 256–383 are the initially
lowest-degree comparison group and 384–511 the highest. Error
columns with suffix 0 summarize all distinct probe pairs. Suffixes
1–4 indicate the four quartiles in order of increasing separation.

## Results

**The ensemble forecast worked. Single clocks were noisy and a
different local interaction gave a different reading.** All 512
graphs reached all four clock thresholds. No history hit either cap.
The prediction was set before trials and the implementation frozen
at `b4dff5c` before confirmation.

![Mean distance follows the forecast at 95% splitting and contracts at 80%. Many comparison observers have yet to register a contact tick at the final reading.](contact.png)

Left, means over 128 confirmation graphs per rate with three standard
errors. Right, 32,768 individual comparison readings at 95%. Rebuild
with Matplotlib 3.11.2.

~~~sh
python3 experiments/u005/plot_contact.py /data/universe/experiments/U-005a.01/confirmation experiments/u005/contact.png
~~~

### Clock agreement

Numbers below are confirmation means when the 256 timekeepers averaged
two ticks. Differences compare the initially high and low degrees
within each trial, with one standard error.

| Split | Reading | Low | High | High minus low |
| --- | --- | ---: | ---: | ---: |
| 80% | Contact loss A | 1.990 | 2.008 | +0.018 ± 0.015 |
| 80% | Parent splits B | 21.82 | 133.87 | +112.05 ± 2.98 |
| 80% | Corrected W | 1.974 | 1.996 | +0.022 ± 0.013 |
| 95% | Contact loss A | 2.004 | 2.006 | +0.002 ± 0.015 |
| 95% | Parent splits B | 3.79 | 34.73 | +30.94 ± 0.25 |
| 95% | Corrected W | 1.998 | 2.006 | +0.008 ± 0.009 |

Neither cohort triggered the A or W alarms. Both showed the predicted
B disparity. At 95%, 13.6% of comparison clocks still had zero ticks.
The mean within-graph standard deviation of A was 1.41. The analogous
zero fraction at 80% was 13.3%. A shared conditional mean does not
synchronize the individual clocks.

### Distance prediction

The frozen rate was $\kappa=0.332783$ per mean contact tick. It used
the previous population-based fit, not the new clock observations.

| Mean ticks | Predicted factor at 95% | Measured factor ± SE |
| ---: | ---: | ---: |
| 0.5 | 1.181 | 1.184 ± 0.003 |
| 1.0 | 1.395 | 1.405 ± 0.005 |
| 1.5 | 1.647 | 1.651 ± 0.007 |
| 2.0 | 1.946 | 1.953 ± 0.009 |

The largest absolute mean error plus three standard errors across
readings was 1.78% overall and 7.66% across quartiles, versus 2.47%
and 7.91% in development. The first-order approximation underpredicted
the final overall ratio, with measured/predicted minus one equal to
17.23% ± 0.55 percentage points. The shortest and longest quartiles
gave 2.066 and 1.904 at two ticks. Approximate scaling leaves a
measurable separation dependence. At 80% the final mean was
0.795 ± 0.009, agreeing with the predicted direction and the
development value 0.796 ± 0.009.

The clock checks are independent of population in the stopping rule.
They still compare many histories at a common graph update, and
the measurement of shortest paths assumes access to the graph.
Neither a physical time standard nor cosmic acceleration follows.
Test how changing the number of observers changes the prediction.
