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

## Instrument checks

[Dense generator](dense.py) · [Vector and ODE controls](check_probe.py) · [Probe](probe.py)

The three raw cubes contain 4,826,809 scalar readings each.
There were 2,508, 924 and 2,508 byte-identical overlaps
in A19, A7 and B19 with wall margins 41, 41 and 146.
Regeneration took 156 seconds total on 12 CPU threads
alongside other jobs. The maximum absolute discrepancy
between the dense and direct link meters was
$2.17\times10^{-19}$. Three polynomial points agreed
within $5.69\times10^{-14}$. An attempted extrapolation
failed as required. Uniform force passed. After one
independent harmonic oscillator cycle, maximum absolute
errors were $5.73\times10^{-10}$ with RK45 and
$1.32\times10^{-14}$ with DOP853.

## Frozen decisions

Use only the earlier A19 calibration at $(24,0,0)$.
Use the same angular directions in each run, a coordinate
pair $(e_x,e_y)$ and an orthogonal tilted pair
$((2,2,1),(2,-1,-2))/3$. Always release along the first
direction. Use the second as tangent. Primary probes use
fifth-degree interpolation, DOP853 with relative tolerance
$2\times10^{-10}$ and maximum external step 100. Use A19
and then B19, taking the latter's strength to be seven
times the measured A value. Evaluate A7 and a linear
A19 meter as controls, without recalibration.

1. Release from rest at radii 16, 24, 40, 64. Compare first
   times at half radius with the analytic prediction and
   rival inward power laws $r^{-1}$ and $r^{-5}$ normalized
   at 24. Require maximum relative error below 0.1% on
   A19 and B19 for the inverse square and above 10% for
   each rival. Fit the log slope across radii as an
   independent scale diagnostic.
2. Predict circular motion at radii 16, 32, 56. Use the
   comparison speed $\sqrt{\mu/r}$ as initial data.
   Compare six successive oriented crossings of the
   starting half-plane with the original period. Require
   maximum single-period error below 0.1%, relative radial
   spread from the starting value below 0.2%, and maximum
   fractional change of the angular momentum vector below
   $10^{-5}$, including change of direction.
3. Launch ellipses with $(r_p,r_a)=(16,48),(20,60)$
   starting at periapsis. Set the initial tangential
   speed by the Newtonian energy prediction. Look for
   six returns to periapsis and six intervening apoapses.
   Require all return periods and turning radii within
   0.2% and an absolute mean apsidal shift below 0.001
   radian per return for each trajectory. Record the signed
   angle and maximum angular momentum change. Repeat the
   first tilted A19 orbit with step cap 50 and with RK45.
   Require mean precession agreement within $10^{-6}$
   radian per return.
4. At radius 16 use **tangential** speed 0.8 or 1.1
   times the predicted escape speed. Require apoapsis
   before radius 64 in the first case and outward crossing
   of 64 before apoapsis in the second. The latter tests
   travel to a finite radius, without extrapolation to
   infinity.
5. Predict A7 fails at least one primary margin. Predict
   trilinear interpolation leaves at least ten times
   the worst angular momentum change across bound orbits
   of the primary A19 interpolation. Integration and
   interpolation errors are separate hypotheses.
   Retain both controls even if they do well.
