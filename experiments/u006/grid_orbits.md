# U-006a.01 · Release probes into a measured current

[Local source histories](../u004/waves.md) · [Probe law](../u004/response.md) · [Inverse plan](../../RESEARCH_PLAN.md#inverse-problem--a-proton-as-input)

## Protocol before trajectory generation

Use a stationary mean source and **freeze** its measured
current. Keep the probe's velocity independent. Its acceleration
at any time is the measured local current times $\kappa=1$,
with no access to a central force formula. Use external time
and ordinary Euclidean coordinates. Ignore back reaction,
loss of orbital energy to waves and relativistic effects.
This checks the weak, slow limit of the proposed response.
The grid boundaries are isolated only during the generation
of the snapshot. The later orbit assumes the stationary
approximation continues.

1. Generate dense scalar samples on a central cube of half
   width 84 for the 7- and 19-point walk in A and the
   19-point walk in B. Keep every matching sparse sample
   as a byte comparison. Use the previous [input generator](../u004/run_waves.py)
   and C++ evolution. Reserve trajectories on B at seven
   times the strength. Check all wall margins.
2. Compute the same vector link meter at interior lattice
   sites. Interpolate **the vector**, with tensor products
   of six-point Lagrange interpolation about the containing
   cell. Check exact values at integer sites and polynomial
   reproduction. Include trilinear interpolation as a control
   because a directional error can imitate a torque. Keep
   the integrator independent of the source position,
   distance and target mass scaling. Test uniform force
   before grid orbits. Use two accuracy settings for a
   selected orbit and check a different integration method.
3. Freeze release directions, comparisons and numerical
   margins after the instrument tests. Use the previous
   single strength calibration from A. Predict radial fall
   times, periods, plane and angular momentum drift, apsidal
   angles and a finite-radius crossing versus return decision.
   Compare rival powers and the earlier 7-point instrument.
   No random sampling. Reject any trajectory that leaves
   the region of measured input. Keep numerical artifacts
   in the report.
