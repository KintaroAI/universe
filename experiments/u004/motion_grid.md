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
