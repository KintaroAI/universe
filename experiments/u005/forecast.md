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
