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

## Results

[Initial conditions, comparison and analysis](orbits.py) · [Dynamics](probe.py)

The comparison uses $\mu=0.00124339240469188$ in simulation
units, or seven times that. The angular momentum diagnostic
is the largest $|H(t)-H(0)|/|H(0)|$ on the integrator
endpoints and a uniform set of additional samples. The
apsidal angle is unwrapped in the initial orbital plane.
The six-return average is a signed quantity. These are
deterministic errors, without a statistical sample.

| Worst over both planes | A19 | B19 | A7 | A19 linear |
| --- | ---: | ---: | ---: | ---: |
| Half-fall time, relative | 0.0000160 | 0.0000161 | 0.00438 | 0.00107 |
| Ellipse return time, relative | 0.0000380 | 0.0000372 | 0.0166 | 0.00225 |
| Ellipse turning radius, relative | 0.0000336 | 0.0000331 | 0.0168 | 0.00209 |
| Absolute mean apsidal shift, radians | 0.0000192 | 0.0000192 | 0.00735 | 0.00189 |
| Angular momentum vector change | 0.00000450 | 0.00000448 | 0.00000435 | 0.00129 |
| Passing grouped decisions | 16/16 | 14/14 | 5/14 | 7/14 |

For release from rest under inward acceleration $K/r^p$,
integrate $v\,dv=-K r^{-p}dr$ from the release point.
The predicted fall time to half radius scales as
$r_0^{(p+1)/2}$. For $p=2$ it is
$(\pi/4+1/2)\sqrt{r_0^3/(2\mu)}$. The four A19 and B19
directional slopes ranged from 1.4999879 to 1.4999946.
The worst relative time errors for $p=1,5$ were 0.556
and 1.12. The primary circular periods agreed with
$2\pi\sqrt{r^3/\mu}$ within 0.0025%. Both speed choices
correctly predicted the crossing versus return decision
in every geometry and control.

The first tilted A19 ellipse gave mean advances of
$7.82558$, $7.82219$ and $7.82268$ microradians per
return at the two caps and with RK45. Yet changing only
the orbital orientation to the coordinate plane gave
$19.1684$ microradians. On stencil 7 the orientation
even changed the sign. Changing only to trilinear
interpolation multiplied the worst angular momentum
change by 286. Solver agreement alone would be a poor
test of a proposed precession law.

**Decision.** The calibrated vector field passes the
slow, stationary orbit tests. The particle rule has no
radial dependence built into it. A prepared geometry,
the propagated field, interpolation, external time and
an independent velocity are all supplied. For precision
tests use independent continuum observables and separate
the grid error. These simulations establish no relativistic
advance or moving-source reaction force.

### Reproduce

Use the [field packages](../field-requirements.txt) and
[wave solver](../u004/waves.md#reproduce). Raw arrays,
checks and sixteen saved ellipses live under
`experiments/U-006a.01/` on the NAS. A repeat starts in
the repository root. Replace `A` with the directory of
regenerated U-004a.05 files if necessary.

~~~sh
mountpoint -q /data || exit 1
A=/data/universe/experiments/U-004a.05
O=$(mktemp -d /data/universe/experiments/U-006a.01/repeat.XXXXXXXX)
mkdir "$O/ellipses"
PY="$PWD/.venv/bin/python"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=12
cd experiments/u006
"$PY" dense.py "$O" "$A" --binary "$A/host"
"$PY" check_probe.py "$O"
"$PY" orbits.py "$O" --save "$O/ellipses"
~~~

The trajectory batch took 110 seconds on CPU with
concurrent work. Omit `--save` to repeat only the scores.
