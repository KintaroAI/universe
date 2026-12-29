# U-007a.03 · A fixed-sky test with public GW170817 strain

[Polarization derivation](polarization.md)

## Data selection before opening the strain

Use [GWOSC GW170817 v2](https://gwosc.org/eventapi/html/O1_O2-Preliminary/GW170817/v2/)
cleaned H1, L1 and V1 strain, HDF5 at 4096 Hz for
2048 seconds starting at GPS 1187007040.
This is the release with the Livingston glitch
subtracted. Restrict to the part well below 2 kHz.
Use [the optical counterpart](https://iopscience.iop.org/article/10.3847/2041-8213/aa9059)
at right ascension 197.450374°, declination −23.381495°.
We will first test the geometry and signal cancellations
on synthetic data. Freeze all on-event tests and thresholds
before reading real strain samples. This event was chosen
for a known position and published polarization comparison.
It is an independent computation on public data, with no
claim of blind discovery or release-quality inference.

## Protocol before the on-event calculation

Use the common speed and aligned H1, L1 and V1.
For this sky the computed scalar detector factors
$\mathbf n^tD\mathbf n$ are approximately
$(-0.0982,0.1777,-0.0592)$ in that order. Both
tensor response columns are known separately.
At one fixed time the scalar must lie on a single
complex line after common filtering. Two tensor
waveforms span a complex plane. Compare orthogonal
residual norms to control times, with the same
preprocessing for both models.

1. Take 64-second segments with the event near
   second 54. Center the time scan at GPS
   1187008882.43 with half width 0.04 s. Use the
   4096 Hz grid for relative offsets. Apply a
   10% Tukey taper and a **common** frequency
   weight using the median Welch power spectrum
   of each detector over the initial 640 s,
   combined by geometric mean. Use an equal-mass,
   nonspinning TaylorF2 filter at the published
   low-spin [detector chirp mass](https://arxiv.org/pdf/1805.11579#page=8)
   of 1.1975 solar masses. The same complex filter
   is applied to each detector after arrival
   correction. This phase choice increases
   sensitivity to an observed chirp. Any waveform
   confined to the scalar line would cancel with
   any common linear filter.
2. Use nominal coalescence times displaced by
   $-1120,-1112,\ldots,-208$ seconds from the event
   for comparison. Estimate a single noise scale
   per detector in each band from the median
   absolute complex amplitude across those times
   at the central sample, normalized for Rayleigh
   noise. Divide the data and response columns by
   these scales. Scan each segment for the maximum
   three-detector norm. At that same time evaluate
   the norm **outside** the scalar line and outside
   the tensor plane. No independent alignment or
   phase adjustment for a detector.
3. Primary band 40–96 Hz. Reserve 96–220 Hz.
   For a band to contradict scalar-only response
   require both total and scalar residual norms
   to exceed 6 and all corresponding control values.
   The tensor residual should stay below 5.
   Require both bands for the combined decision.
   Compare 40–220 Hz as a dependent diagnostic.
   Report the rank and residuals, with no Gaussian
   tail or independence assumption on these
   overlapping controls.
4. Test synthetic injections on the fixed geometry.
   Require scalar cancellation and tensor plane
   cancellation to $10^{-10}$ for ideal injections,
   independent confirmations of geometric delays
   and responses, and sensitivity to an incorrect
   detector sign. Check relative shifts of the sky
   with Earth's rotation and finite-arm corrections.
   Report the fractional change in the weighted
   response vector required to explain an observed
   projection exactly. Stress each diagnostic by
   allowing 10% relative complex variation in the
   weighted scalar response in addition to noise.
   This is a sensitivity study. The [reported calibration
   errors](https://arxiv.org/pdf/1805.11579#page=3)
   depend on detector and frequency.
5. Disclose conditioning on the previously observed
   event, timing, the electromagnetic sky and a
   GR-based filter. Check the effect of removing
   the region near the subtracted Livingston
   transient using a separate cut and attempt a
   phase-independent residual test as a separate
   protocol. Preserve failures. No interpreting a
   small tensor residual as proof of any underlying
   theory.
