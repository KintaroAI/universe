# U-004d.01 · What does motion require beyond scalar inflow?

[Moving metric](moving_metric.md) · [Polarization comparison](../u007/correlation.md)

## Protocol

Keep the existing reciprocal weak static coefficients
and the scalar near-zone equation from U-004b.06.
Allow a spatial shift in how local matter measures
velocity. Source it independently by the mass current.
Treat a near-zone inverse Laplacian as a candidate
leading approximation, then test the implications
of taking it literally as a field equation.

1. In the preferred frame let $g_{0i}$ acquire an
   extra term linear in the two vector potentials.
   Compare first with a single componentwise Poisson
   coefficient. Then release the longitudinal
   coefficient and vary the scalar speed. Ask
   whether matching the gyro response, the binding
   equality and absence of preferred motion are
   compatible. Check the full weak coefficients
   including boosts. Verify the finite coefficient
   implications in Lean.
2. Derive the on-shell change in translational
   inertia directly by varying the quadratic action,
   keeping track of the half in the pair energy and
   distinguishing transverse and longitudinal
   projections. Test a weak spherical body and
   pure circulating and compressive controls. Use
   an independent spatial calculation on a smooth
   source. Require consistency with the parameter
   match. Report the remaining freedom.
3. Try to propagate this vector by a simple
   reversible quadratic action with positive energy.
   Test the sign of kinetic and gradient terms.
   Compare constrained instantaneous response,
   genuine wave propagation and a mixture of
   independent stable waves. Examine causality
   using localized conserved sources. Exclude
   a proposed completion if it has a negative
   energy free mode, a short-wavelength instability
   or an instantaneous observable response to
   changes outside a signal cone.
4. A leading approximation to a constrained metric
   theory may survive this test in a larger system.
   If so, derive the requirements on a causal
   response, including the radiating degrees of
   freedom. Keep probes, pressure and the count
   normalization from the original branch.

## A single coefficient repairs several weak tests

Use the conventions of [U-004b.06](moving_metric.md),
with $G=c=1$ here, $s=c^2/c_s^2$ in dimensionless
terms, and $g=1$. Write $\mathbf j_m=\rho\mathbf v$
for the **matter** mass current. The ordinary
space current has a different meaning. Let
$V_i=P[j_{m,i}]$ and use $W_i$ as on that page.
Separate the vector potential into divergence-free
and gradient parts. At leading order continuity gives

$$
\mathbf V_L=\tfrac12(\mathbf V-\mathbf W),\qquad
\mathbf V_T=\mathbf V-\mathbf V_L .
$$

Indeed $\mathbf V-\mathbf W=\nabla\chi_t$ and
$\Delta\chi_t=-2N_t=2\nabla\cdot\mathbf V$.
Add the shift $g_{0i}^{\rm new}=-Z_i$ in the
untransformed coordinates, with
$\mathbf Z=a\mathbf V_T+b\mathbf V_L$.
This adds the coupling $-\mathbf j_m\cdot\mathbf Z$
to the leading matter Lagrangian. An independent
componentwise Poisson response has $a=b$.
The parameters $a,b$ here are unrelated to the
two directions on a string.

In the standard weak coordinate convention the
sum is

$$
g_{0i}=-a V_i+\tfrac12(s+a-b)(V_i-W_i).
$$

The other weak coefficients are unchanged to their
required orders. This assumes any higher interactions
with the shift are beyond the orders in question.
Matching both terms gives

$$
\alpha_1=2a-8,\qquad\alpha_2=s+a-b-1 .
$$

Under a slow boost one must include the mixing of
the new term into $g_{00}$. The second time-gauge
coefficient from the [moving calculation](moving_metric.md)
becomes $(s+a-b-2)/2$. The transformed terms match
both expressions above. The spin-odd gyroscope
response relative to GR is $a/4$, since stationary
currents have zero longitudinal part.

Thus zero preferred-frame parameters require

$$
\boxed{a=4,\quad b=s+3.}
$$

For one common strength this also requires $s=1$.
Then $\mathbf Z=4\mathbf V$, with no adjustment to
the static scalar source. Gradient terms alone
cannot repair rotation. A purely transverse
addition would leave $\alpha_2=s+3$ at $a=4$.

## Inertia without using the PPN dictionary

For positive $a,b$, the required response follows
from the constrained Lagrangian

$$
L_Z=\int\left[\frac1{8\pi}\left(
 \frac{|\nabla\times\mathbf Z|^2}{a}
 +\frac{(\nabla\cdot\mathbf Z)^2}{b}\right)
 -\mathbf j_m\cdot\mathbf Z\right]d^3x .
$$

Vary the field at fixed current, then substitute
the solution. The on-shell contribution is
$-\tfrac12\int\mathbf j_m\cdot\mathbf Z$.
The matter term alone would overcount the
response by two. For weak translation
$\mathbf j_m=\rho v\,\mathbf e$, define

$$
f=\frac{1}{8\pi}\int|\nabla N|^2d^3x,\qquad
f_e=\frac{1}{8\pi}\int(\mathbf e\cdot\nabla N)^2d^3x .
$$

By integration by parts $2f=\int\rho N$.
For the longitudinal projection the corresponding
integral is $2f_e$, since it multiplies the Fourier
integrand by $(\mathbf k\cdot\mathbf e)^2/k^2$.
The change of inertial coefficient and the
[combined excess](inertia.md) through first order
in weak binding are

$$
\begin{aligned}
\Delta I_e&=-2a f-2(b-a)f_e,\\
I_e-Y&=(8-2a)f+2(s-1+a-b)f_e .
\end{aligned}
$$

This uses small macroscopic stresses and no induced
circulation. For a sphere $f_e=f/3$, so the coefficient
of $f$ is precisely $-\alpha_1+2\alpha_2/3$.
The same pair $a=4,b=s+3$ cancels both terms
even for **nonspherical** weak bodies, without
tuning for the distribution of binding energy.

### Checks on shape and motion

Two calculations used a normalized Gaussian source
with widths $(1,1,h)$ moving along its last axis.
One integrated the real-space pair kernels
$1/r$ and $[1-(\mathbf e\cdot\hat r)^2]/(2r)$ over
the distribution of pair separations. The other
integrated the squared Gaussian transform against
the two gradient weights. The resulting $f_e/f$
was

| $h$ | 0.25 | 1 | 2 | 5 |
| ---: | ---: | ---: | ---: | ---: |
| $f_e/f$ | 0.435391 | 0.333333 | 0.271730 | 0.201773 |

The two calculations of $2f$ and $2f_e$ agreed
within $10^{-18}$ in these units. The correction
cancelled the excess to within $10^{-17}$ at
$s=0.5,1,3$ on every shape. Separate pure
longitudinal and transverse modes tested the
coefficients individually.

## Why the constrained action is insufficient

### A free wave with the same static sign

The spatial quadratic form in $L_Z$ is **positive**.
For independent coordinates with positive kinetic
energy this would be a negative potential energy.
For example a transverse Fourier mode with positive
kinetic coefficient $m$ would obey
$m\ddot Z=+k^2 Z/(4\pi a)$ with no current. Growth
becomes faster at larger wave number. Reversing
the kinetic sign to allow oscillation gives a free
mode of negative energy.

This issue persists for any finite mixture of
unconstrained stable modes with a positive definite
static stiffness $K$ and ordinary reciprocal linear
coupling $-j\,u^t z$. At fixed nonzero spatial
frequency stationarity gives $Kz=-ju$. Multiplying
by $z^t$ gives $j u^t z=-z^t K z\le0$.
The sign needed to reduce the inertia is positive.
Independent positive-energy modes with this static
coupling cannot provide it. Constraints, explicit
current contact terms and gauge redundancy evade
the premise. A fit at low frequencies is entirely
possible in a system with such constraints.

### What would propagate instantly?

If one interprets the inverse Laplacian literally
while propagating the existing scalar causally, even
an observable tidal component can respond instantly.
For a compact smooth radial bump $F$ of unit integral
let $K=(F_y,-F_x,0)$ and let $B(t)$ be a smooth pulse
which vanishes for $t\le0$. Take a small conserved
perturbation

$$
\delta T^{00}=0,\quad \delta T^{0i}=B'(t)\partial_z K_i,
\quad
\delta T^{ij}=-B''(t)
(\delta_{iz}K_j+\delta_{jz}K_i).
$$

The spatial trace and current divergence vanish.
All four flat conservation equations hold. It can
be made arbitrarily small relative to positive
rest matter enclosing its support. It tests linear
response to conserved forcing, without proposing
an internal material law for the pulse. There is
no perturbation to the scalar source. In contrast,
at any exterior radius the instantaneous shift is
$a B'(t)\partial_z(\partial_y,-\partial_x,0)(1/r)$.
Thus at $(x,0,0)$ with $x>0$ outside the source,

$$
\delta R_{0y0z}=\frac{3a}{2x^4}B''(t).
$$

For any time in the pulse with nonzero second
derivative one can put the detector far enough
away to be outside the forward signal cone.
This is a curvature effect. It is not removed by
relabeling coordinates. The argument treats the
equation as exact at all distances. A near-zone
approximation should never itself be extrapolated
to such a test.

## Reproduction and decision

[Symbolic, shape and tide checks](check_current_response.py) · [V-045](../../verification/Universe/Shift.lean)

~~~sh
.venv/bin/python experiments/u004/check_current_response.py primary
.venv/bin/python experiments/u004/check_current_response.py reserve
~~~

The algebra checked the boost, elimination of the
shift, two projected modes, the conserved pulse
and exterior curvature. V-045 verifies the coefficient
implications over rationals. The first Lean build
needed a nonreserved predicate name and a corrected
contract passing all three sign hypotheses.

**Decision.** Retain $4\mathbf V$ as a near-zone
requirement at the common speed. Reject a bare
instantaneous shift and a simple independent
propagating vector with the same sign. Test a
[common retarded response to stress](stress_response.md)
that can support both rotation and polarization.
