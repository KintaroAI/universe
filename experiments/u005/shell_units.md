# U-005c.01 · What should a clock inside a shell measure?

[Memory from shortage](../u003/current.md) · [Action for the slow limit](../u004/exchange.md) · [Clocks in the original proposal](../../docs/derivations.md#can-the-same-microscopic-motion-explain-clocks-and-mass)

## Protocol before the reduction

Work at continuum resolution, separate from the
[obstruction on two fixed grids](../u004/tube.md).
Use the earlier scalar $P$ measured from a quiet reference
at infinity. Put $U=\kappa P/c^2$, with $c$ an independently
specified local speed scale. Use positive $U$ for attraction.
Test three possible clock inputs before assuming a metric.

1. Compare the present shortage, local current and integrated
   memory at rest inside spherical shells. Change shell
   radius and strength and enclose a smaller experiment.
   Predict the first two local readings cannot in general
   reproduce the supported-clock redshift in the undamped
   branch. Compare the first-order response with the
   [Galileo clock test](https://doi.org/10.1103/PhysRevLett.121.231101).
   That measurement is a benchmark, not a shell experiment.
2. Introduce a candidate local time factor $A(U)$ and a
   local length factor $B(U)$ from coordinate to measured
   intervals. Treat a uniform background offset as a
   change of units common to all matter and field probes.
   Require successive offsets to compose and the local
   action, including the relative strength of its terms,
   to retain its form. Take both factors positive and
   differentiable, normalized to one. No assumed exponential
   at the start. Test a linear response with the correct
   derivative as a control. Distinguish global changes
   of units from gradients an observer can measure.
3. Allow the quadratic spatial and temporal coefficients
   of the scalar wave action to be separate positive
   functions of $U$, with no potential term. Use the
   leading kinetic mass and rest energy $mc^2$ in the
   matter action but leave the higher velocity terms open.
   Match the earlier weak acceleration. Ask if retaining
   an exactly linear static operator fixes the length
   factor and predicts propagation changes, with no
   lensing or orbital data used in this reduction.
4. Check the alternative of unchanged wave speed, fixed
   coordinate rulers, fixed time scale and a spatially
   nonlinear action. Predict that holding **both** wave
   coefficients fixed cannot meet the clock and force
   requirements. Give the remaining freedom when the
   spatial restriction is dropped. Identify equivalent
   existing models before attributing a new prediction.
5. Check transformation Jacobians, acceleration, speed
   and composition by exact algebra. Reserve two unequal
   offsets, a nonquadratic kinetic correction and a
   pair of non-unit scalings. Reject the proposed reduction
   if the same assumptions admit a different response.
   V-037 will test which finite unit-change equations
   imply the reciprocal scales. No stochastic samples.

## What the stationary readings can distinguish

Inside a thin spherical loss shell of radius $R$ and
strength $Q$, set the reference at infinity. After
settling, undamped transport gives

$$
d=0,\qquad j=0,\qquad
U=\frac{\kappa Q}{4\pi R c^2}.
$$

This follows by averaging the [point response](../u004/response.md)
over the sphere. The scalar remembers turn-on even after
the local density returns to its initial value. A second
shell can change the reading independently of the interior
current, including around another weak source. Assume
stationary signals conserve frequency with respect to the
external coordinate time. A clock whose **rate** depends
only on the present $d,j$ cannot reproduce comparisons of
these different potentials with the same distant clock.
A detector recording the past has more information.
This argument is specific to the undamped response and
does not exclude a different mechanism of frequency
transport.

## One additional principle

Demand that an experiment immersed in a constant memory
offset $w$ has identical internal physics in its own units.
Write

$$
dT=A(U)\,dt,\qquad dX=B(U)\,dx
$$

at rest, in an isotropic patch. Thus a clock with fixed
proper period runs at coordinate frequency proportional to
$A$. A rod of fixed measured length spans a coordinate
length proportional to $1/B$. Only ratios between places
are observable. These are **local** relations. If $U$
varies, they need not integrate to a global change of
coordinates.

In the presence of a further local variation $u$, demand
that $A(w+u)/A(w)=A(u)$ and similarly for $B$. This
assumes offsets add in the specific scalar defined by
the weak experiment, with the same matter properties.
Differentiating at $u=0$ and using normalization gives
$A=e^{aU}, B=e^{gU}$ for two constants. Knowing a
first derivative alone would allow a linear function.
It fails the composition check at second order.

### The weak force fixes the time response

Assume an isotropic matter action in local units,
with rest energy $mc^2$ and kinetic mass $m$.
Use $f(0)=1,\ f'(0)=-1/2$ and let

$$
L_m=-mc^2 A\, f\left(\frac{B^2|\dot x|^2}{A^2 c^2}\right).
$$

This is an input about matter. The $v^4$ coefficient is
still free. The inertia at release is $mB^2/A$ in
coordinate units. At zero speed the Euler equation gives

$$
\ddot x=-c^2\frac{A A'}{B^2}\nabla U .
$$

At weak field the previous acceleration is
$\kappa j=c^2\nabla U$. Matching it fixes $a=-1$.
Thus the prediction for a stationary clock relative to a
reference at zero is $A=e^{-U}$. This uses equality between
the rest energy coefficient and the kinetic mass times
$c^2$. A composition-dependent ratio would spoil this
argument and the [force test](../u004/composition.md).

### The field fixes the length response if static linearity survives

In $U$ units the [earlier action](../u004/exchange.md)
has overall field factor $c^4/(8\pi G)$. Permit the
following change with background,

$$
S_f=\frac{c^4}{8\pi G}\int
 \left[K_t(U)\frac{U_t^2}{c_s^2}
       -K_s(U)|\nabla U|^2\right]\,dt\,d^3x .
$$

Both coefficients equal one at zero background. Supply
the same $G,c,c_s$ relative to local matter at every
constant offset. Under $T=A(w)t,\ X=B(w)x$, the measure
acquires $1/(AB^3)$ and the derivatives acquire $A$ or
$B$. The matter term already has the right normalization.
Matching the field terms requires

$$
K_s=AB=e^{(g-1)U},\qquad K_t=B^3/A=e^{(3g+1)U}.
$$

Composition then gives the same transformation for arbitrary
fluctuations on a constant background. Only a single overall
normalization of the full action is irrelevant. Changing
the ratio of field and matter terms would change a local
gravity measurement.

If the static operator remains **exactly linear in $U$**,
$K_s=1$, fixing $g=1$. This predicts the full set

$$
A=e^{-U},\quad B=e^U,\quad K_s=1,\quad K_t=e^{4U}.
$$

The local speed of a small scalar wave is still $c_s$.
Its coordinate speed is $c_s\sqrt{K_s/K_t}=c_s A/B$.
The original constant-coefficient propagator survives at
linear order around quiet space. A finite background
requires changing it.

| Additional restriction | $g$ | Consequence |
| --- | ---: | --- |
| Static linearity | 1 | Reciprocal time and length factors |
| No change in coordinate rulers | 0 | Static operator changes |
| No change in coordinate wave speed | −1 | $A=B$, both quadratic coefficients vary |
| Only the temporal coefficient held fixed | −1/3 | Spatial coefficient varies |
| Hold both coefficients fixed | none | Positive common-unit factors would both equal one |

This is conditional uniqueness. Dropping offset composition,
allowing other fields or making dimensionless couplings
depend on the background opens other possibilities.
In particular the assumed exact linearity concerns the
static **operator**. Matter's own charge may depend on
the field. A self-consistent two-body solution need not
be the sum of the isolated solutions.

## Physical comparison and prior work

For a small height increase $\Delta z$ near Earth, the
upper clock should run faster by approximately
$g_{\rm Earth}\Delta z/c^2$. At 9.8 m/s² that is
$1.09\times10^{-19}$ per mm, the scale of
[optical clock comparisons](https://doi.org/10.1038/s41586-021-04349-7).
The [Galileo satellite test](https://arxiv.org/abs/1812.03711)
found a fractional departure from the usual gravitational
redshift of $(0.19\pm2.48)\times10^{-5}$. This supports
the leading potential sensitivity, assuming standard
kinematic corrections. It cannot distinguish $e^{-U}$
from a different law with the same first derivative.

The reciprocal branch with locally relativistic matter
has the **known exponential metric** for $U=GM/(rc^2)$.
See [Boonserm et al.](https://arxiv.org/abs/1805.03781).
If $c_s=c$, substituting $K=e^{2U}$ reproduces the scalar
and particle terms of the polarizable-vacuum action in
[Ibison, Eq. 38](https://arxiv.org/pdf/astro-ph/0302273#page=20),
also discussed by [Puthoff](https://arxiv.org/abs/gr-qc/9909037).
Here the route to those terms starts from the measured
weak current and common units. Recovering an existing
scalar theory imports serious dynamical tests, including
binary radiation. It does not establish general relativity.

## Checks

[Algebra and numerical shell checks](check_shell_units.py)
and [V-037](../../verification/Universe/Shell.lean)

~~~sh
.venv/bin/python experiments/u005/check_shell_units.py simple
.venv/bin/python experiments/u005/check_shell_units.py reserve
~~~

Angular quadrature and differentiation at 12 shell sites
agreed within $10^{-23}$ in the model units. Both kinetic
functions gave the same release law, including one with
higher powers. SymPy checked the field and moving matter
Jacobians. All eight slope feasibility controls and four
finite unit changes passed. Lean checks the finite
coefficient implications for positive rational factors.
It does not prove the background hypothesis or solve
the differential equations.

**Decision.** Retain the reciprocal factors as a candidate
and the conformal and clock-only cases as controls.
Test [moving clocks](echo_motion.md), followed by the
nonlinear count and energy account.
