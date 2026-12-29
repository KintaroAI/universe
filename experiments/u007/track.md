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
