# U-004a.08 · Evolve a moving source without a prescribed field

[Prediction](moving.md) · [Field history software](waves.md) · [Measurements](response.md)

## Validation protocol

Reuse the 19-point wave evolution with $c_s=1$, $\tau=1/2$,
unit grid spacing and zero initial data. Prescribe only the
source history of positive losses. No detector values are
available to the propagator.

- Translate the source along one axis. To represent a
  continuously changing position, use the degree-seven
  centered cardinal B-spline in that coordinate and leave
  the other two coordinates on lattice sites. This is a
  **specified longitudinal profile** with width eight.
  Test the direct polynomial formula independently against
  a positive recursion. Require normalization, centroid
  and variance to $10^{-12}$ at rational subcell locations.
  A nearest-cell profile is a separate intentional control.
- For a benchmark average the [moving field](moving.md) of
  each point of the *continuous* profile by numerical
  integration, including all terminal sites and delays.
  Include damping and the finite duration of turn-on using
  the retarded integral and both front and interior terms.
  Check the series and spatial derivatives independently
  against direct quadrature and high-precision differentiation.
  Require errors below $10^{-9}$ of natural scales for the
  point integral. No grid values enter this reference.
- Check source normalization, reflection on changing velocity
  sign, the same small inputs on CPU and both devices if
  available, and strict causal isolation from walls. Use
  only a small timing and indexing validation here.
  Freeze two production geometries and error margins before
  comparing the main cases. In particular test the angular
  effect of flight time, retained drift and damping separately.
  Record failures including numerical aliasing of the source.

## Validation results

[Source](run_motion.py) · [Controls](check_motion.py) · [Independent integrals](motion_benchmark.py)

At 193 phases the largest error in coefficient, normalization
or centered moment was $3.34\times10^{-16}$. Reflection
of a moving line agreed exactly. On side 193 CPU and both
cards returned 24,795 identical doubles across three jobs
per device. The sums of reported run times were 1.69 s
(8 CPU threads), 0.84 s (RTX 3090) and 1.11 s (RTX 4090).
Other processes also used the devices. These histories
serve only as controls.

Two finite-time tests checked the scalar and its three
spatial derivatives using a Bessel integral with numerical
root finding, an incomplete beta ramp and high precision
differences. The comparison code integrates the series on
two time intervals using 28-node Gauss quadrature and
includes the derivative of the lower limit. Largest scaled
residual was $2.52\times10^{-16}$. Raising the longitudinal
order per knot interval from 8 to 12 changed the control
readings by at most $3.15\times10^{-14}$ in scaled units.

## Frozen histories

Keep the earlier external clock and wave-speed units. For
each case use a line of degree seven along the direction of
motion, sampled onto the grid at every update. The terminal
walk uses the [earlier flight times and probabilities](waves.md#frozen-production-comparison),
independent of position in the profile. The path has the
specified final center and constant velocity back to time
zero. Apply the previous smooth turn-on at launch. For
a delayed term the turn-on is sampled at the earlier
launch time, including in the retained-velocity case.

| Setting | A | B |
| --- | ---: | ---: |
| Final center | $(0,0,0)$ | $(3,-4,2)$ |
| Velocity along $x$ | 1/8 | −1/4 |
| Nominal strength | $1/64$ | $7/64$ |
| Wall / steps | 256 / 384 | 320 / 448 |
| Rise time | 48 | 56 |

Each group includes six runs. Use a static line with
zero velocity, a translating smooth line, a nearest-cell
replacement for the latter, the original moving walk,
the walk with retained launch velocity, and the smooth
line with $\gamma=1/32$. All others have zero damping.
Only the nearest-cell replacement omits the longitudinal
spread. Its comparison uses the smooth target to expose
the cost of discretizing the moving profile this way.

Use offsets from the final center $(0,\pm r,0),(0,0,r)$
and $(\pm r,0,0)$ for $r=16,24,32,48,64$. Add the pair
$(\pm2r/3,2r/3,-r/3)$ for 24 and 48. Measure at the final
step and four and eight steps earlier. Use the same sites
at each time. No use of measured calibration in the test.
All rates and positions are fixed.

1. Predict that each smooth case, including walks and the
   damped case, has maximum relative error under 0.2% in
   both $P$ and the current vector across all 87 readings.
   Predict at least 2% vector error somewhere in each
   nearest-cell control. Require the damped stationary
   scalar to miss the finite profile at some transverse
   site by over 1%.
2. At the final $+y$ sites predict $|j_x/j_y|<0.001$
   for the smooth undamped line and the retained-velocity
   walk. Require the old walk and the damped profile to
   have the sign of the velocity and absolute error under
   0.002 in this ratio against the finite profile. Predict
   that its absolute value decreases from radius 32 to 64
   for the old walk and increases for the damped profile.
   A reversed sign or trend rejects that comparison.
3. No selections by observed accuracy. Use CPU for large
   runs if the cards are otherwise occupied. Report all
   twelve outcomes and retain failures. The method
   prescribes movement and compares field measurements.
   It makes no prediction of the energy needed to drive
   the source.
