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
