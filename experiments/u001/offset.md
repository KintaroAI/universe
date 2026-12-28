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
