# U-005a.03–04 · Can we predict expansion directly from the links?

## Protocol before measuring either outcome

The [tree calculation](first_tick.md) shows why a clock's stopping
rule matters. Return to the model with loops. Test both observation
bias and a forecast computed directly from the current graph.
Keep the earlier empirical forecast as a comparison.

### Common experiment

Use the [same single-site graph and contact clock](contact.md) at
95% with 80% as the contraction control. Mark all 127 sites on
first arrival. Start the clocks earlier than in U-005a.01, at 4,096
sites. Select 256 uniform timekeepers without replacement and use
their mean contact reading $C$ to define three consecutive intervals
ending at 1, 2 and 3 ticks. Compare another 64 uniformly sampled
observers from the remaining sites for the first-tick test at 95%.
Use the same generator keys with prefix 52 in place of 50. Fresh
IDs 0–127 for development and 128–255 for confirmation. Stop and
report incomplete runs at $2^{22}$ sites or $2^{24}$ attempted
events. Predefine all endpoints. Use the same original pairs including
coincidences and their ratio of summed distances $R$ since clock
start. Use trial-level errors throughout.

### U-005a.03 · One tick versus a mean tick

Compare three measurements **on each identical 95% graph history**.

1. Record $R$ when $C$ first reaches one.
2. Record $R$ at each comparison observer's first tick. If the
   observer has not ticked by $C=3$, use $R$ at the cutoff. Average
   over all 64 observers. This measures the explicitly capped process.
3. Omit observers still waiting at that cutoff, averaging only the
   recorded first ticks in that graph. Keep the missing fraction.

As an approximation, let first ticks have unit exponential waiting
time in $C$ and distance grow as $\exp(\kappa C)$ with the earlier
$\kappa=0.332783$. This ignores shared edges, clock noise and
correlation with geometry. Predict the missing fraction $e^{-3}$,
ensemble reading $e^\kappa$, capped mean
$(1-\kappa e^{-3(1-\kappa)})/(1-\kappa)$ and completed-only mean
$(1-e^{-3(1-\kappa)})/[(1-\kappa)(1-e^{-3})]$. Require the mean
missing fraction within one percentage point and the means of all
three ratios within 5% of these predictions. Test the order
**capped > ensemble > completed-only** with each paired difference
exceeding three standard errors on both cohorts. No inference about
uncapped moments in graphs with loops is licensed by this comparison.

### U-005a.04 · A forecast with no fitted growth rate

Let $D$ be the sum of distances over all original pairs at the
start of a clock interval. Sum [L-006](../u001/drift.md) over the
same pairs and divide by the [conditional contact rate](contact.md#proof-of-the-clock-rates).
Coincident pairs contribute zero. For $D>0$ this gives an exact
ratio of conditional means,

$$
h(G)=\frac{\mathbb E[\Delta D\mid G]}{D\,\mathbb E[\Delta C\mid G]}
=\frac{p\sum S-(1-p)\sum M}{D}.
$$

**Approximation to test.** If the rate changes slowly and aggregate
clock noise is small, the next interval's distance factor should be
close to $\exp(h(G)\Delta C)$. Compute $h$ from shortest paths only
at the **start** of each interval. Do not estimate a coefficient
from past or future growth. The finite forecast is a hypothesis,
even though the infinitesimal identity is exact.

For each probability and interval report the rate, actual multiplier,
forecast, and mean relative error (actual divided by forecast minus
one). Require the absolute mean error plus three standard errors to
be below 10% at all three intervals in both cohorts. Report root
mean squared fractional error separately, including a comparison to
no change and, at 95%, to the earlier fitted rate. Predict a pass
at 95%. At 80% we expect contraction but larger errors. Report any
failure of sign or precision. Check shortest-path counts against
independent enumeration on small graphs, integer GPU distances
against CPU and aggregation by trial ID. Do not use this measurement
in the update rules.

## Results

All 512 histories reached three mean ticks. No caps were hit.
The largest overshoot was one contact among 256 timekeepers in
development and zero in confirmation. At three ticks confirmation
graphs averaged 934,188 sites at 95% and 168,725 at 80%. Each
uncertainty below is one standard error over 128 independent
histories. Within a history, all observations share the same graph.

### One observer versus many

**The stopping rule made a measurable difference.** Changing when
distance was measured shifted the mean expansion from about 40%
to 44%. Omitting observers still waiting reduced it to about 38%.

| Measurement at 95% | Prediction | Development | Confirmation |
| --- | ---: | ---: | ---: |
| Fraction still waiting | 0.0498 | 0.0527 ± 0.0025 | 0.0497 ± 0.0025 |
| Mean clock at one | 1.3948 | 1.4034 ± 0.0053 | 1.4019 ± 0.0050 |
| Individual, capped | 1.4314 | 1.4409 ± 0.0058 | 1.4427 ± 0.0067 |
| Individual, completed only | 1.3642 | 1.3681 ± 0.0049 | 1.3752 ± 0.0056 |

The paired differences in the specified order were $0.0375\pm0.0063$
and $0.0353\pm0.0054$ in development, $0.0408\pm0.0063$ and
$0.0267\pm0.0051$ in confirmation. Both cohorts passed all tests.
The 64 comparison clocks gave 8,192 possible first ticks per
cohort. They did not provide 8,192 independent graph realizations.
We cannot infer the unbounded moments from the capped test.

### Growth from shortest paths

Both probabilities passed the **mean error** test, with different
precision. For 95% the rate computed directly from the links was close
to the fitted 0.332783. For 80% it became more negative throughout,
ending at $-0.1493\pm0.0134$ in confirmation. Each forecast uses
only the start of that interval. Fractional errors below are the
means of the individual errors. They can differ from an error
computed using two means.

| Split | Interval | Initial $h$ | Observed | Forecast | Fractional error | Bound in development / confirmation |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 95% | 0–1 | 0.3379 | 1.4019 ± 0.0050 | 1.4030 | +0.01% ± 0.41% | 1.90% / 1.23% |
| 95% | 1–2 | 0.3349 | 1.4014 ± 0.0040 | 1.3988 | +0.32% ± 0.42% | 1.76% / 1.58% |
| 95% | 2–3 | 0.3354 | 1.3999 ± 0.0040 | 1.3995 | +0.14% ± 0.38% | 1.10% / 1.28% |
| 80% | 0–1 | −0.0314 | 0.9418 ± 0.0073 | 0.9734 | −2.58% ± 0.97% | 5.81% / 5.50% |
| 80% | 1–2 | −0.0611 | 0.9092 ± 0.0071 | 0.9445 | −3.16% ± 0.93% | 5.22% / 5.95% |
| 80% | 2–3 | −0.1160 | 0.8660 ± 0.0078 | 0.8961 | −2.51% ± 1.06% | 5.19% / 5.70% |

The bound is absolute mean error plus three standard errors. All
other columns show confirmation results. The sign and root mean
square errors expose the weaker predictions for individual graphs.

| Split | Interval | Link RMS | No change RMS | Fitted RMS | Wrong sign, development / confirmation |
| --- | --- | ---: | ---: | ---: | ---: |
| 95% | 0–1 | 4.58% | 40.59% | 4.10% | 0 / 0 |
| 95% | 1–2 | 4.75% | 40.39% | 3.25% | 0 / 0 |
| 95% | 2–3 | 4.28% | 40.24% | 3.27% | 0 / 0 |
| 80% | 0–1 | 11.28% | 10.08% | — | 48 / 39 |
| 80% | 1–2 | 10.97% | 12.13% | — | 31 / 30 |
| 80% | 2–3 | 12.25% | 16.01% | — | 31 / 20 |

At 95% the previous constant fit beat the link forecast on individual
errors at every interval in both cohorts. At 80% even a forecast
of no change beat it on the first interval. Passing the mean test
alone cannot establish a reliable prediction for a particular graph.
A [change of split probability](switch.md) challenges the mechanism.

## Verification and reproduction

[Shortest-path calculation](rate.hpp) starts at a target and follows
all links decreasing source distance by one. Each path uses exactly
one link in each layer. A layer with a single link identifies an
unavoidable edge. Every edge in an adjacent layer then touches
the corresponding endpoint of that link. This gives the eligible
continuation counts in L-006 without enumerating exponentially
many paths. [Independent path lists](check_rate.py) agreed for
7,521 pairs on all 771 connected labeled graphs through five sites
and 771 sums with a duplicated marker.

[Graph simulation](forecast.cu), [analysis](analyze_forecast.py)
and [driver](run_forecast.sh) frozen at `7a6b280` before confirmation.
Integer CPU breadth-first searches and both GPUs gave byte-identical
trial files for IDs 3000 and 3001, both rates, including every
recorded first tick through the third reading. Four prior U-005a.01
trials (IDs 0 and 1 at both rates) replayed byte-for-byte after
sharing the clock code. Environment as in [U-005a.01](contact.md#reproduction).
The shared histories for both tests live at `experiments/U-005a.03/`
on the NAS. Use a fresh directory on replay.

~~~sh
mountpoint -q /data && bash experiments/u005/run_forecast.sh /data/universe/experiments/U-005a.03
~~~

`epochs.csv` gives the four checkpoint totals per graph, including
the unused final rate components. `hits.csv` records individual first
ticks for the 95% runs. Exposure $\sum 1/m$ is a diagnostic only.
