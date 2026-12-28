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

## Results

**The forecast passed the one-tick mean test. Its response to the
intervention missed one precision target.** Changing the split
probability can also change the geometry enough to reverse the
predicted direction. No trial hit a cap. All four cohorts had
at most one extra contact among 256 clocks at a reading.

![Mean distance versus four future split probabilities. For the switch from 95 to 80 percent, the forecast grows slightly while the measured mean falls.](switch.png)

Both panels use the 128 independent confirmation preparations at
95%. Bars show three graph standard errors. The dashed lines use
the initial graph with the new probability, with no fitted parameters.

### One-tick response

Each row compares means on 128 confirmation copies. Errors use
one standard error across preparations. The bound is absolute mean
fractional error plus three standard errors. The last columns give
mean fractional errors at the two other readings, also in confirmation.

| From → to | Predicted | Observed ± SE | Bound, development / confirmation | Error at ¼ | Error at 2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 80 → 80 | 0.9741 | 0.9384 ± 0.0069 | 4.27% / 5.97% | −0.23% | −8.12% |
| 80 → 85 | 1.1020 | 1.0708 ± 0.0076 | 2.86% / 4.98% | −0.03% | −5.56% |
| 80 → 90 | 1.2468 | 1.2140 ± 0.0074 | 2.80% / 4.56% | −0.37% | −2.75% |
| 80 → 95 | 1.4108 | 1.3956 ± 0.0078 | 2.48% / 2.77% | +0.47% | −1.21% |
| 95 → 80 | 1.0034 | 0.9896 ± 0.0046 | 3.18% / 2.90% | +0.23% | −5.72% |
| 95 → 85 | 1.1215 | 1.1100 ± 0.0055 | 2.88% / 2.51% | +0.08% | −3.00% |
| 95 → 90 | 1.2535 | 1.2560 ± 0.0055 | 2.53% / 1.76% | +0.11% | +0.23% |
| 95 → 95 | 1.4010 | 1.4014 ± 0.0048 | 1.35% / 1.37% | +0.02% | −0.12% |

In both cohorts using the new probability beat keeping the old
rate on the two extreme switches. At 80 → 95, confirmation RMS
error fell from 46.20% to 7.59%. At 95 → 80 it fell from 29.58%
to 6.59%, but **no change** did better still at 5.31%.

| Preparation | Predicted response | Measured ± SE | Fractional error ± SE | Bound, development / confirmation |
| --- | ---: | ---: | ---: | ---: |
| 80% | 2.482 | 2.657 ± 0.060 | +7.94% ± 2.63% | 14.37% / **15.84%** |
| 95% | 2.229 | 2.324 ± 0.037 | +4.42% ± 1.68% | 10.22% / 9.47% |

The larger 80% response failed the 15% bound on confirmation.
The finite slope in this table is the endpoint difference in log
growth per unit change in probability. The exact instantaneous
slope does not have to hold for the whole interval.

### How a direction failed

For 95 → 80 the mean initial $h$ at the new rate was +0.0021.
Already at a quarter tick it had fallen to −0.0029, at one tick
to −0.0246 and at two ticks to −0.0594. The forecast at two
ticks was 1.0094 and the observed ratio $0.9431\pm0.0066$.
Development gave 1.0233 and $0.9424\pm0.0061$ respectively.
At one tick the mean sign mismatch by itself was less conclusive.
The initial near-balance between growth and contraction did not
persist as shortest paths changed. Keep L-014 instantaneous.

### Reproduction

[Simulation](switch.cu), [analysis](analyze_switch.py) and
[driver](run_switch.sh) at `044f36e` before confirmation. Same
hardware, precision and software as [the link test](forecast.md#verification-and-reproduction).
CPU and both GPUs agreed byte-for-byte on both preparations, all
branches and all readings for IDs 3000–3001. A launch with an
incorrect temporary binary path ran zero development trials. Its
logs are preserved in `launch-only/` on the NAS. The corrected
launch used the original ID ranges. Raw output is at
`experiments/U-005a.05/`. Use a fresh output directory on replay.

~~~bash
mountpoint -q /data && bash experiments/u005/run_switch.sh /data/universe/experiments/U-005a.05
python3 experiments/u005/plot_switch.py /data/universe/experiments/U-005a.05/confirmation experiments/u005/switch.png
~~~
