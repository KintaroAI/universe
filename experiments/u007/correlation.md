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
