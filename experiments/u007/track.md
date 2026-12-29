# U-007a.04 · Can detector cancellation work without a phase template?

[Prior test and data protocol](event.md)

## Protocol before computing time-frequency power

Keep the three data files, detector delays, antenna
geometry, noise-training interval, center time and
115 control offsets fixed. This follow-up uses the
same data after U-007a.03 and has no independent
statistical weight as a second event. The primary
question is whether a phase-insensitive energy test
recovers a significant portion of the distinction
seen with a matched phase.

1. Use 64 s Tukey windows. Whiten each detector in
   frequency with its own noise spectrum from the
   initial 640 s. Apply to the detector response
   columns the identical row weights at each
   frequency. Project away a scalar or a pair of
   tensor signals **before** any time-frequency
   selection. Work between 25 and 300 Hz. Check
   arbitrary synthetic amplitudes at each frequency
   to $10^{-10}$ relative in both null spaces.
2. Sum local Fourier power near a leading Newtonian
   chirp with the same detector chirp mass, without
   a coalescence time scan or complex phase filter.
   Center Hann windows every quarter of their
   duration. At each center keep bins within
   $1.5/T$ of the track frequency. Use $T=1,0.5,0.25,
   0.125$ seconds respectively when the track
   passes through 40–60, 60–90, 90–140, 140–220
   Hz. Normalize the windows to equal squared
   weight. Sum all three projected channels.
3. Primary 40–220 Hz. Predict excess power before
   projection. Ask whether the scalar residual
   exceeds all 115 controls and the tensor residual
   stays within their range. Require the former to
   exceed the control median by four scaled median
   absolute deviations, with factor 1.4826. Keep
   40–90 Hz alone as a sensitivity check. For a
   separate time cut, zero the four flagged seconds
   plus half a second on each side, taper inward
   over a further half second and apply the same
   relative cut at control times. Recheck 40–80 Hz
   only. This removes the late signal as well.
4. As negative control reverse the order of
   frequencies in time relative to the window
   centers, holding window durations matched to
   frequencies. At fixed sky test timing errors,
   and inject a deliberately unknown scalar waveform
   with arbitrary complex Fourier phases into
   background segments. Confirm that a correctly
   projected null is unchanged. State how shared
   conditioning and model dimension affect the test.

## Measurement

[Track and null calculations](track.py)

Use the environment, data and GPS convention of
[U-007a.03](event.md). For each frequency divide the
aligned strain and the antenna columns by the square
root of the detector power spectrum estimate. Project
in this whitened three-dimensional space. If $a$ is
the normalized scalar column, remove $aa^\dagger$.
For the tensor case keep only the projection along
the normal to the two tensor columns. The normal is
the cross product of the unwhitened columns multiplied
by the square root of the individual spectra and then
renormalized. The third stream retains all channels.

Construct positive-frequency analytic time series
at 1024 samples/s. The [leading inspiral relation](https://arxiv.org/pdf/gr-qc/9402014#page=15)
used to choose local pixel centers is

$$
t_c-t=\frac5{256}(G\mathcal M/c^3)^{-5/3}(\pi f)^{-8/3}.
$$

Use $\mathcal M=1.1975$ solar masses from the earlier
test. This imports a time-frequency path. It does
not track phase across windows. For each duration
begin half a hop inside the interval and sum powers
in the three nearest bins. Negative-control centers
are reflected about the track's temporal midpoint.
Each window is normalized for unit expected noise
per pixel per surviving complex channel under ideal
stationary spectral whitening. Correlations between
pixels remain.

~~~sh
D=/data/universe/experiments/U-007a.03
export OPENBLAS_NUM_THREADS=1
.venv/bin/python experiments/u007/track.py synthetic
.venv/bin/python experiments/u007/track.py primary "$D"
.venv/bin/python experiments/u007/track.py reserve "$D"
~~~

The last command runs the early, reverse, time-cut
and timing tests. Output tables `track-*.npz` remain
in the same NAS folder. Synthetic PCG64 seed
2026122904 generates independent complex test
values across bins. Ideal residual fractions were
below $2\times10^{-16}$. Adding a delayed scalar
spectrum at three times the norm of the background
in three separate segments left the scalar residual
unchanged to better than $10^{-10}$ relative.
The injection occurs after windowing and tests
projection in the chosen band. It bypasses detector
calibration.

## Results

The full track used 167 windows, or 501 detector
pixels per channel. Power before projection at the
event was 3241.3, compared with 1537.7 median and
1856.5 maximum outside. The track clearly found
energy. **The scalar rejection criterion failed.**
Residual power was 1140.3, against a control median
of 1029.1 and maximum of 1254.1. Thirteen controls
were at least as high. The tensor residual 504.0
lay within the control range 410.4–670.3.

| Trial | Windows | Full excess | Scalar residual excess | Tensor residual excess | Controls at least as high as scalar |
| --- | ---: | ---: | ---: | ---: | ---: |
| 40–220 Hz | 167 | 18.92 | 1.76 | −0.29 | 13 |
| 40–90 Hz | 114 | 12.71 | 0.05 | −0.33 | 54 |
| 40–80 Hz with late samples removed | 105 | 11.75 | 0.09 | −0.10 | 54 |
| Reversed track | 167 | 0.67 | 0.30 | 0.98 | 48 |
| Wrong arrival offsets | 167 | 18.78 | 5.70 | −0.12 | 0 |

Excess is departure from the control median divided
by 1.4826 times the control median absolute deviation.
These are empirical scales. The windows overlap and
the 115 comparisons are neither independent nor a
full background model. The deliberately wrong timing
adds 1 ms at Hanford and subtracts 1 ms at Virgo.
It would have passed the rejection threshold and
is invalid for the specified direction. This shows
why detector delays must be fixed externally. The
earlier frequency cut and the full removal of the
four flagged seconds both leave an event, with a
weak scalar residual in this statistic.

**Decision.** A sum of powers without inter-window
phase detects the chirp but lacks discriminatory
power here. The test discards correlations between
the part retained by a model and the residual.
[Measure that correlation](correlation.md) separately.
Preserve the failed decisions and the limited value
of additional statistics on the same observation.
