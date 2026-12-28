# U-001e.02 · Can two coefficients explain the separation effect?

## New predictions after development, before confirmation

The [U-001e.01](scale.md) development runs show unequal fractional
growth by initial separation. They suggest a simpler description
than a different law in every bin. Keep the local dynamics and all
raw measurements unchanged. Use IDs 128–159 to calibrate and 160–191
to test the following secondary predictions.

**Why try a constant offset?** On a path the [exact one-event
drift](drift.md) yields

$$
\mathbb E[d'] = \left(1-\frac{1-p}{m}\right)d + \frac{p}{m}
$$

for distinct sites. On a tree where every internal vertex on the
route has degree three, the corresponding expression is

$$
\mathbb E[d'] = \left(1+\frac{3p/2-1}{m}\right)d + \frac{p}{2m}.
$$

A degree-two internal root costs a further $p/(2m)$. This is exact
for the **first** event. Multiple shortest routes and changing degrees
make iteration of these formulas unjustified. Test the form empirically.

1. For each starting graph and probability, use the **development**
   cohort at $N=2^{20}$ only. Fix $a,b$ by the two equations
   $R_j=a+b/\bar d_j$ for the adjacent and most distant bins. Here
   $\bar d_j$ is the known mean initial distance in that bin and $R_j$
   the mean ratio across trials. Predict every intermediate bin and
   both calibration bins on confirmation IDs without refitting. Require
   mean absolute relative error of the **bin means** below 5% and
   no single bin above 10% in each cell. Compare to the single factor
   from the development far bin. Show confirmation sampling errors.
   Neither model is a prediction for individual pairs.
2. **Late growth.** At 95%, predict that one multiplication by 1.29
   takes the mean ratios at $2^{18}$ to those at $2^{20}$ for both
   starts and every separation bin. Use the same 1.29 for mean
   distances among current probes. Require each ratio of means within
   5% of 1.29. At 80% predict that the all-pairs ratio falls for both
   starts, that the path ends below one and that the mean largest
   degree at $2^{20}$ exceeds ten times its 95% counterpart.
   A degree correlation cannot identify the cause.

These are empirical predictions at two fixed sizes, using the
development measurements. The original U-001e.01 thresholds still
apply even if the offset reduces the errors.

## Frozen coefficients

The [calibration script](analyze_offset.py) gave these values before
running confirmation. Rounding here is for display only.

| Start | Split | a | b | Single factor |
| --- | ---: | ---: | ---: | ---: |
| Path | 80% | 0.87086 | 1.27324 | 0.88590 |
| Path | 95% | 4.93032 | 5.59051 | 4.99635 |
| Tree | 80% | 1.13669 | 1.01460 | 1.23791 |
| Tree | 95% | 6.79376 | 3.83719 | 7.17656 |

Run these against the analyzed [U-001e.01 data](scale.md#reproduction).
The outputs `predictions.csv` and `residuals.csv` are kept alongside
the original measurements under that attempt ID.

~~~sh
out=/data/universe/experiments/U-001e.01
python3 experiments/u001/analyze_offset.py calibrate "$out"
python3 experiments/u001/analyze_offset.py test "$out"
~~~

## Confirmation results

**The offset predicts the separation dependence on fresh graphs.**
All four cells met the frozen thresholds. Relative errors below
compare predictions to confirmation means, averaging with equal weight
per bin. The baseline is the single factor from the development far
bin. Even the calibration bins represent new graphs here.

| Start | Split | Bins | Mean error with one factor | Mean error with offset | Worst with offset |
| --- | ---: | ---: | ---: | ---: | ---: |
| Path | 80% | 7 | 19.74% | 1.97% | 5.60% |
| Tree | 80% | 4 | 20.56% | 4.46% | 5.93% |
| Path | 95% | 7 | 15.37% | 0.87% | 1.11% |
| Tree | 95% | 4 | 12.37% | 0.24% | 0.34% |

For example, the path at 95% gave the following ratios for bins
excluded from the fit. Error bars are one standard error of a mean
over 32 graphs and exclude calibration uncertainty. All bin results
and standard errors are in `residuals.csv`.

| Initial hops | Predicted | Observed |
| --- | ---: | ---: |
| 2–3 | 7.168 | 7.118 ± 0.064 |
| 4–7 | 5.949 | 5.896 ± 0.058 |
| 8–15 | 5.418 | 5.365 ± 0.057 |
| 16–31 | 5.170 | 5.124 ± 0.057 |
| 32–63 | 5.051 | 5.016 ± 0.059 |

**The late interval was different.** At 95%, multiplying distances
by 1.29 when the population quadrupled correctly predicted all tested
bin means and mean probe distances to within 5%. The measured factors
range from 1.291 to 1.299 on paths and 1.297 to 1.322 on trees.
Old pairs have unequal growth from their original positions, yet the
late change in their means is approximately proportional over this
interval. The observation is about ratios of means. It does not establish
a common factor in a given realization, a universal exponent, or a
rate measured against an internal clock.

At 80% both mean ratios fell over the last interval. The path ended
at 0.894. The mean maximum degree exceeded its 95% counterpart by
factors of 13.88 (path) and 20.37 (tree). All three secondary
predictions for 80% held. There is no causal identification yet.

**Cost.** The offset requires one more fitted coefficient for each
geometry and split rate. The estimates differ between starts. They
describe a finite model and do not by themselves explain why this
functional form still works after many updates.
