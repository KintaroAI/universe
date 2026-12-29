# U-007a.05 · Are the residuals correlated with the signal?

[Previous power test](track.md)

## Protocol before the correlation test

This is a follow-up on the same known GW170817
data. All prior decisions stand. Keep the
three detectors, sky, phase-free windows, filters,
whitening, common arrival times and offsets from
U-007a.04. The goal is to determine whether a weak
residual tends to align with a louder part of the
signal. No new detection or independent observation
is claimed.

1. For a given model collect the three complex
   detector components in each retained pixel
   and its complementary residual. Use all
   40–220 Hz track pixels. Use the part explained
   by that model at the **event** as the common
   reference for all offsets. Compute the Frobenius
   norm of the matrix of cross products between
   reference and residual, divided by the norm
   of the reference. Test the scalar and tensor
   subspaces separately. If the noise after
   whitening were independent isotropic Gaussian
   in each frequency, the two projections would
   be independent under a correct model.
2. Require scalar score above all 115 controls
   and four scaled median absolute deviations,
   tensor score below the largest control. Compare
   reverse and time-cut tracks. Recheck by using
   each control as reference for all residuals.
   Report how often the paired control score
   exceeds all other controls. Recognize the
   limited number and overlap of the samples.
3. For the primary geometry inject the on-event
   component allowed by each model into otherwise
   unchanged control data at the projected-pixel
   level. The complementary part should be
   unaffected. Use the tensor-allowed part as
   a competing signal by reprojecting in frequency,
   and conversely for the scalar. Record sensitivity
   without selecting thresholds again. Stress the
   known scalar pattern by varying each detector
   gain independently by ±8% in amplitude and
   ±0.05 radian in phase. All 64 endpoint combinations
   use the previously fixed sky, filter and whitening.
   Report how many retain the excess. This is a
   constant-gain test, separate from a calibration
   likelihood or a bound between endpoints.
4. End the event comparison here even if the result
   is inconclusive. Do not tune a waveform model.
   Return to the structural need for moving sources
   and independent polarization in the inverse problem.

## Conditional test

[Implementation](correlation.py)

Apply both projectors in frequency, then use the
same linear window and Fourier operators on each
result. For detector $i$ and pixel $p$ write $A_{ip}$
for the part allowed by the specified model in the
event and $B_{ip}(j)$ for what remains in segment $j$.
The score is

$$
C(j)=\frac{\|A^*_{\rm entrywise} B(j)^t\|_F}{\|A\|_F}.
$$

In the numerator each entry is a sum over the same
501 pixels in the full track. This statistic tests
whether the residual tends to accompany the allowed
part. It uses no phase template. It does use the
phases in the **observed** part allowed by a model
as an internal reference. The references differ for
the scalar and tensor tests. Scores should be compared
to each model's own controls.

Under the respective ideal hypotheses the signal
contributes nothing to the residual. Isotropic
Gaussian noise in orthogonal subspaces is independent.
Real frequency bins can remain correlated, and the
reference includes noise from the event. Windowing,
nonstationarity, calibration, the choice of projection
and glitch subtraction limit the empirical comparison.
Using another offset as reference in turn checks for
spuriously large correlations with its own noise.

## Results

| Track and projection | Event | Control median | Largest control | Excess in scaled MAD | Controls at least as high |
| --- | ---: | ---: | ---: | ---: | ---: |
| Full, scalar | 9.65 | 2.48 | 5.21 | 6.85 | 0 |
| Full, tensor | 2.18 | 1.72 | 3.96 | 0.54 | 37 |
| Reverse, scalar | 1.96 | 2.27 | 3.96 | −0.41 | 78 |
| Reverse, tensor | 2.48 | 1.62 | 3.18 | 1.44 | 10 |
| Early time cut, scalar | 5.48 | 2.55 | 6.41 | 3.22 | 2 |
| Early time cut, tensor | 3.22 | 1.81 | 3.84 | 1.70 | 5 |

**The full-track correlation passed the specified
criterion.** For each full-track projection, one
of 115 control references also ranked its own
residual first among controls. The reverse track
did not pass. The early cut also failed, with
two higher control values for the scalar case.
The 64 fixed complex gain choices all kept the
full-track scalar excess above every control,
with 4.90 to 8.99 scaled median absolute deviations.
This uses only the stated endpoints.

For each injection we projected the measured event
in frequency onto the allowed subspace of one model
and added that component to each control. This
retains noise in that subspace and the event's
actual frequency structure. For the correct projection
residual changes were below $10^{-10}$ relative.
We tested each injected reference against all 115
original control residuals, including the segment
from which it was made. The resulting counts
above the scalar or tensor excess threshold were

| Injected allowed component | Tested scalar | Tested tensor |
| --- | ---: | ---: |
| Scalar | 0/115 | 12/115 |
| Tensor | 115/115 | 0/115 |

The two tests have different power for these
injections. A low tensor score alone is weak
evidence. A high scalar score means the discarded
component still resembles part of the chirp. The
result is consistent with the [published fixed-sky
comparison](https://arxiv.org/pdf/1811.00364#page=13).
It cannot assign odds to other models, determine
an arbitrary polarization mixture or distinguish
all possible instrumental correlations.

## Reproduction

First run the [data preparation](event.md)
and [phase-free tests](track.md). The script
reconstructs the earlier powers to within
$10^{-11}$ relative before calculating correlations.

~~~sh
D=/data/universe/experiments/U-007a.03
export OPENBLAS_NUM_THREADS=1
for group in primary reserve gain
do
    .venv/bin/python experiments/u007/correlation.py "$group" "$D"
done
~~~

The aligned spectral cache `aligned.npz` and tables
`correlation-*.npz` stay in that NAS directory.

**Decision.** Record support for an additional
polarization response from this diagnostic, alongside
the failed thresholds in U-007a.03 and U-007a.04.
These are multiple analyses of one known, conditioned
event. End the event tests. Derive what a local
[response to current](../u004/current_response.md)
would have to do.
