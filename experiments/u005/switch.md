# U-005a.05 · Can the same links predict a change of regime?

## Prediction before new histories

The [link forecast](forecast.md) worked for averages at fixed
probability. A constant fitted rate often predicted a single graph
better at 95%. To separate the two explanations, prepare one graph
then expose exact copies to four future split probabilities. This
changes a controlled input between runs. Nothing about the distance
measure enters an update.

Start with the single-site rule at 80% and 95%, mark all 127 sites
at first arrival and reach 4,096 before the switch. Use 256 uniform
timekeepers and the same clock as before. For each preparation branch
into 80%, **85%, 90%**, 95%. Keep the unchanged branch. The two
intermediate rates are new for this forecast. Use the prefix 53,
preparation percent and ID as seed words with the same channels as
[U-005a.03](forecast.md). Draw a common sequence of event type
uniforms across branches. Use the same initial generator states for
site and renewal choices, which can then diverge. No reseeding.
IDs 0–127 and 128–255. Prescribe readings 0.25, 1 and 2, with the
same size and event limits as before. Flag every incomplete run.

### Primary tests

1. Predict the multiplier from the preparation **once**, using
   $\exp(h(G_0,p) C)$ with the new $p$ and actual mean clock
   reading $C$. Never refresh the forecast at a checkpoint.
   Compare with persistence $\exp(h(G_0,p_{\rm start}) C)$ and
   with unchanged distance. At one tick predict absolute mean
   fractional error plus three graph standard errors below 10%
   for all eight cells. Expect the two extreme switches to beat
   persistence in root mean square fractional error in each cohort.
2. Predict a positive response to the split rate. On identical
   copies at one tick estimate
   $[\log R(0.95)-\log R(0.80)]/0.15$ and compare with
   $(\sum S+\sum M)/D$ from the initial graph. This difference
   removes any common growth term. Require absolute mean fractional
   error plus three paired standard errors below 15% for both
   preparations in each cohort. Report any overshoot in clock ticks.

### Limits

Report errors at the earlier and later readings and any mismatch
of mean growth direction. The prediction is most vulnerable when
the new rate lies near the initial zero of $h$. At 95% preparation
and 80% future rate, the earlier development graphs suggested very
slight positive initial drift. Rapid change of the shortest paths
may reverse its sign within a tick. Record the later instantaneous
rate to diagnose drift. These are checks of the approximation's
limits. Preserve failures even where the 10% criterion passes.
