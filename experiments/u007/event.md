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

Implementation choices before evaluation are Hann
segments of 8 s with 50% overlap for the median Welch
spectra, log-power interpolation to the 64 s frequencies,
the scan from −163 to +163 samples inclusive and
lower-inclusive upper-exclusive bands. Use the
40–220 Hz band excluding 104–164 Hz as the transient
sensitivity check. The three-detector projection and
10% stress statistic are computed at the common
maximum, with the latter equal to the scalar residual
minus 0.1 times the full norm.

## Implementation and release

[Download and digest checks](get_event.py) · [Geometry](antenna.py) · [Filtered nulls](event_filter.py)

The O1/O2 preliminary public event **version 2**
is the cleaned release. Other catalogs use other
version identifiers and may include the original
glitch. The data release is
[GWOSC, DOI 10.7935/K5B8566F](https://doi.org/10.7935/K5B8566F).
This work uses data from the Gravitational Wave
Open Science Center, a service of LIGO Laboratory,
the LIGO Scientific Collaboration, the Virgo
Collaboration and KAGRA. The file digests in the
download script identify the three files used here.
All samples are finite. All 2048 one-second entries
in each detector have the DATA and three CBC quality
bits set. Livingston has four seconds without both
of the higher burst quality bits, from GPS 1187008880
to 1187008884. Treat the operation near the event
and glitch subtraction as important limitations.

Use the existing Python 3.12 numerical environment
with NumPy 2.4.2 and SciPy 1.18.1. Install additional
public analysis tools only for these event tests.

~~~sh
.venv/bin/python -m pip install --only-binary=:all: h5py==3.16.0 lalsuite==8.0.2
mountpoint -q /data || exit 1
export OPENBLAS_NUM_THREADS=1
D=/data/universe/experiments/U-007a.03
.venv/bin/python experiments/u007/get_event.py "$D"
.venv/bin/python experiments/u007/antenna.py
for band in synthetic primary reserve total cut
do
    .venv/bin/python experiments/u007/event_filter.py "$band" "$D"
done
~~~

The three HDF5 input files and four small compressed
trial tables stay under `experiments/U-007a.03/` on
the NAS. The synthetic checks use no event data.
LALSuite 8.0.2 provided the detector geometry,
sidereal time and TaylorF2 filter. Manual arm
construction from latitude, longitude, altitude
and azimuth agreed with the stored detector matrices
within $4\times10^{-7}$. Direct projection and dot
products recovered the package's antenna columns
and arrival times. Each signed arrival delay is
relative to the geocenter.

| Site | Delay in ms | Scalar | Plus | Cross |
| --- | ---: | ---: | ---: | ---: |
| Hanford | 18.79431 | −0.098181 | 0.079277 | −0.885567 |
| Livingston | 15.50088 | 0.177741 | 0.131502 | 0.739104 |
| Virgo | −6.39053 | −0.059166 | −0.160771 | −0.257862 |

The three columns have rank three in this geometry.
Changing the common tensor polarization angle simply
changes the basis of the two-column tensor subspace.
For the scalar, any change of source amplitude and
phase leaves the same one-column subspace.

## Statistic

For each site $k$ form the complex sum

$$
z_k(t)=4\Delta f\sum_{f\in B}\frac{d_k(f)h(f)^*}{S_{\rm common}(f)}
                        e^{2\pi i f(t+\Delta t_k)} .
$$

Time is measured from the beginning of the segment.
With strain data $d_k$ proportional to the delayed
scalar pattern, the integral is a **single complex
number times the scalar column**, even if the signal
has completely different phasing from $h$. Under
the tensor hypothesis there may be two independent
complex numbers. A poor common filter can hide a
difference by reducing sensitivity.

Scale the rows of $z$ and of the antenna matrix
by the same inverse noise estimates. Let $P_s,P_t$
project onto the resulting response spaces. Evaluate
$\|z\|,\ \|(1-P_s)z\|,\ \|(1-P_t)z\|$ at the largest
$\|z\|$ of each scan. These are normalized amplitudes,
without a calibrated reference likelihood. Synthetic
injections including a frequency-modulated scalar
passed all cancellation and timing tests. Reversing
just the Livingston sign broke scalar cancellation.

## Results

**The registered two-band decision failed.**
Both event residuals outside the scalar line
exceeded all 115 control residuals in their
respective bands. In the primary band 5.42 was
below the required 6. The reserved band passed.
The small tensor residuals met the target in both.
Overlapping control times and the extra tensor
degree of freedom matter when interpreting the
difference.

| Hz | Event norm | Scalar residual | Largest control scalar residual | Tensor residual | Scalar after 10% stress |
| --- | ---: | ---: | ---: | ---: | ---: |
| 40–96 primary | 20.77 | **5.42** | 4.63 | 0.43 | 3.34 |
| 96–220 reserved | 18.53 | 6.20 | 4.63 | 0.33 | 4.35 |
| 40–220 | 25.37 | 8.35 | 4.31 | 0.31 | 5.81 |
| 40–220 excluding 104–164 | 24.34 | 6.84 | 4.69 | 0.42 | 4.40 |

Largest full control norms were 4.96, 4.91, 5.40
and 5.29. In the joint band the filtered Hanford
amplitude relative to Livingston was
$-0.986-0.410i$ against the scalar requirement of
$-0.552$ real. The last two rows use the same event
data. They cannot reverse the decision on the
separate bands. The frequency exclusion also
does not eliminate the four Livingston seconds
in the time domain.

### Sensitivity and limits

For a given observed $z$ the sine of its angle
to the scalar line is the residual fraction.
It also gives the smallest fractional norm change
in the weighted antenna column needed for an exact
fit by a single complex amplitude, allowing arbitrary
complex changes across detectors and disregarding
noise. The values were 26.1%, 33.5%, 32.9% and
28.1%. A response change at most 10% can reduce
the residual by at most $0.1\|z\|$ by the difference
of the line projectors. This stress test treats
effective filtered gains and does not integrate a
frequency-dependent calibration likelihood. None
of the four lower bounds retained the threshold 6.

At the selected sky, relative changes from the ideal
finite-arm transfer at 220 Hz reached 3.1% at
coalescence. Using the geometry 30 s earlier changed
an arrival delay by up to 27.4 microseconds.
Combining that geometry with the 220 Hz transfer
produced changes up to 6.8% relative to the static
scalar column, and at 96 Hz up to 3.4%. These
are sampled perturbations using the free arm model,
with no full interferometer calibration. They are
distinct from a bound on astrophysical residuals
or detector noise.

**Decision.** Evidence from this filter points in
the same direction as the published result. Preserve
the failed primary threshold. Test a different
statistic that sums [energy along the chirp](track.md)
without requiring its phase, and check the earlier
part alone.
