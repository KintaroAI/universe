# U-004b.05 · Does the stationary strength equal inertia?

[Equilibrium and exterior strength](binding.md) · [Matter in motion](../u005/echo_motion.md)

## Protocol before the calculation

Take the relaxed shells from U-004b.04 in the
scalar's preferred frame. Impose uniform translation
with speed tending to zero. Use a material with fixed
labels, no circulation, local equilibrium and elastic
rest energy that depends on proper area. Include the
moving scalar field and the change in area measured
by comoving material. First allow the induced changes
of radius, shape and field to enter at order $v^2$.
Identify whether they affect the leading kinetic term.
Require stationarity against the variations used.
Assume a conservative, regular translating branch.

1. Derive the coefficient of $v^2/2$ in the reduced
   Lagrangian for the whole isolated configuration.
   Compare with energy, active mass and the force
   on a relaxed body in a slowly varying distant
   potential. Predict equality for the conformal
   case by global boosts. Check whether the reciprocal
   model survives and keep the clock-only control.
2. Compare with independent angular integration of
   the finite-speed action on the translated profiles,
   both elastic laws and $k=0.001,0.04,0.12$.
   Halve speeds and extrapolate. Require relative
   agreement within $10^{-10}$. Independently vary
   the profiles by terms of order $v^2$. Check the
   sign and effect of dropping each pressure or
   field term. Test the small-binding slope over
   at least three orders of magnitude.
3. Extend the weak result to other isolated material
   configurations if possible. Compare against Earth
   and Moon gravitational self energies and lunar
   laser ranging. Keep the comparison separate from
   a full ephemeris fit, including preferred-frame
   effects. Reserve an independent calculation from
   the multi-source field equations in a fixed
   post-Newtonian coordinate convention.
4. If a discrepancy remains, identify the cost of
   restoring agreement. Do not treat the static ray
   and orbit tests as evidence for boost symmetry.

## Kinetic response of a closed body

Write $\mathcal E$ for the total static energy density
and $\sigma_{ij}$ for the total stress in the coordinate
units of [the binding test](binding.md). Let $\mathbf e$
be the direction of translation and define the index
$n=B/A=e^{(1+g)U}$. Denote inertial mass times $c^2$ by
$I_e$, so the effective Lagrangian for slow translation
with speed $v$ begins as

$$
L_{\rm eff}=-Y+\frac{v^2}{2c^2} I_e+o(v^2).
$$

A time-reflection symmetric translating branch, with
no internal flow or velocity-odd material variables,
can be treated by translating the initial profiles.
The first variation of the stationary action vanishes.
A change of the comoving profiles of order $v^2$
therefore has no effect at this order. One needs this
stationarity against **all** induced variations. For
the isotropic shell the scalar field is stationary
for a fixed surface, the uniform radial force vanishes,
and the tangential surface pressure is uniform. Thus
first variations with arbitrary angular dependence
also vanish by spherical symmetry. This argument
does not assert stability against all perturbations.

For a fixed material element the local speed is $n v$.
Time dilation contributes $n^2\mathcal E_m$ to the
kinetic coefficient per volume. Projecting neighboring
material separations into the comoving rest space
lengthens a lab segment along the motion by a fraction
$n^2v^2/(2c^2)$. The change of elastic rest energy
therefore adds $n^2 e_i\sigma^m_{ij}e_j$ to that
coefficient. This uses a local elastic action, with
material strain defined by the projected metric and
no strain-rate terms.

For the scalar, $U_t=-v\,\mathbf e\cdot\nabla U$.
Its action adds $c^4 K_t(\mathbf e\cdot\nabla U)^2/(4\pi G)$.
The ratio $K_t/K_s=n^2$ converts this into
$n^2(\mathcal E_f+e_i\sigma^f_{ij}e_j)$. Integrating,

$$
\begin{aligned}
D_e&=\mathcal E+e_i\sigma_{ij}e_j,\\
I_e &=\int n^2 D_e\,d^3x ,\\
I_e-Y &=\int (n^2-1) D_e\,d^3x .
\end{aligned}
$$

The last line uses $\int\sigma_{ij}\,d^3x=0$ and
$Y=\int\mathcal E\,d^3x$. This exposes a conflict
with light propagation. On this branch attractive
delay requires $n>1$ over the source region. With
$U\ge0$, $g>-1$ and nonnegative local energy plus
each principal pressure, **every nonzero overlap
of positive weight with the delayed region increases
inertia**. The field weight is nonnegative by itself.
For a nonzero exterior monopole the longitudinal
gradient has nonzero weight in every fixed direction.
The same principle applies to anisotropic bodies
and also allows direction-dependent inertia.
[V-044](../../verification/Universe/Inertia.lean)
checks the finite weighted-sum version, including
the necessary equality case.

This obstruction concerns this material class and
this scalar action. It does not cover an independent
induced current linear in velocity, circulating
constituents, an additional field with its own
constraints or arbitrary negative stresses. It also
does not identify the small shell with a physical
proton.

### A gradient measures a different coefficient

A uniform external shift $U_0$ changes the energy of
the relaxed stationary body to $e^{-U_0}Y$ by the
[common-unit transformation](../u005/shell_units.md),
including its own scalar action. Equivalently the
on-shell change of its static energy is the field
surface term $-Y\,\delta U_0$ at $U_0=0$. This uses
a region large compared with the body and small
compared with the scale on which the external
gradient varies. At leading order in that gradient
and at rest its force is $Y\nabla U_{\rm ext}$.
Thus the acceleration along a principal axis is
$c^2(Y/I_e)\partial_e U_{\rm ext}$. Finite-size,
velocity and tidal corrections have been dropped.

### Exact radial example within this expansion

For a shell with surface field $u$ and $w=W(u)$ the
rest stress is tangential and its integral in one
direction is $P/3$. Exterior field energy is uniform
per unit $W$ between 0 and $w$. Its directional
gradient square has a mean angular factor $1/3$.
The exact coefficient at zero speed becomes

$$
I=n(u)^2(m+P/3)+\frac{2f}{3w}\int_0^w n(U(W))^2\,dW .
$$

At equilibrium $P=f$. For $g=1$ the mean inside
the field term is $(e^{4u}-1)/(4u)$, and $n(u)^2=e^{4u}$.
For $g=-1$ both weights equal one, so $I=Y$.
Dropping either pressure or field motion breaks
even this last check. This equality in the conformal
case costs all the [leading ray bending](../u006/exterior.md).

## Weak self gravity and lunar ranging

Take ordinary weak cohesive matter with pressure
and total internal stresses on the scale of
gravitational binding or smaller. Let $\epsilon$
denote the weak compactness. To leading order
$\int\mathcal E_m U\,d^3x=2 f$, by multiplying the
Poisson equation by $U$ and integrating by parts.
Using $n^2-1=2(1+g)U+O(U^2)$ gives

$$
I_e-Y=4(1+g)f+O(\epsilon^2 Y),\qquad
\frac{Y}{I_e}=1-\eta_N\frac{f}{Y}+O(\epsilon^2),
\qquad\eta_N=4(1+g).
$$

Here $f$ at first order is the magnitude of the
Newtonian gravitational self energy. The result
at this order loses all dependence on the chosen
elastic law. Pressure not small compared with
matter energy would invalidate this last reduction.
For constant microscopic stresses that average to
zero in subunits, a coherent macroscopic stress
description must be justified separately.

For the reciprocal model $\eta_N=8$. The signed
difference of fractional self energies of Earth
and Moon is about $-4.45\times10^{-10}$
([Williams et al., Eq. 7](https://arxiv.org/pdf/gr-qc/0507083#page=12)).
The predicted difference in the acceleration ratios
from self binding is **$-3.56\times10^{-9}$**.
For scale, [Williams, Turyshev and Boggs](https://arxiv.org/abs/gr-qc/0411113)
reported a total differential ratio of
$(-1.0\pm1.4)\times10^{-13}$ and a separate inferred
$\eta$ of $(4.4\pm4.5)\times10^{-4}$. The model
is far outside those scales. These numbers benchmark
the size and sign of a term in the model. Their
ephemeris fit has other assumptions. This comparison
does not compute a statistical significance against
the full alternative theory.

Using only $4\beta-\gamma-3$ would yield zero for
this entire family and miss the problem. The
[general expression](https://arxiv.org/pdf/1403.7377#page=46)
also includes terms for preferred frames and other
effects. This gives an independent prediction to
check with moving sources.

## Finite-speed check

[Integration code](check_inertia.py) uses a uniformly
translated profile at $v/c=0.0002,0.0001$. Each
shell patch has time factor $A\sqrt{1-b^2}$ and
rest-area multiplier
$\sqrt{(1-b^2 z^2)/(1-b^2)}$ relative to static
area, with $b=n(u)v/c$ and $z$ the direction cosine
of its normal. Integrate the actual elastic law
over these patches and the translated exterior
field action to infinity. Divide $2(L+Y)$ by
$(v/c)^2$ and remove the leading quadratic error
using both speeds. This tests the derivative of
the action on trial profiles. It does not integrate
a moving self-bound solution.

~~~sh
.venv/bin/python experiments/u004/check_inertia.py primary
.venv/bin/python experiments/u004/check_inertia.py reserve
~~~

| $k$ | $Y/I$ for the reciprocal log law | $(I-Y)/f$ | Fraction lost without pressure | Fraction lost without field motion |
| ---: | ---: | ---: | ---: | ---: |
| 0.001 | 0.996006 | 8.01470 | 0.000167 | 0.000333 |
| 0.04 | 0.848704 | 8.63690 | 0.006887 | 0.012698 |
| 0.12 | 0.592340 | 10.31548 | 0.022464 | 0.034814 |

All three primary and 36 reserved evaluations
agreed with the predicted kinetic coefficient.
The latter include both material laws, all three
slopes and a trial displacement $(\Delta x,\Delta u)
=(1,-1)(v/c)^2$ as well as rigid profiles. The
largest final relative discrepancy was
$6.68\times10^{-13}$. Before extrapolation, profile
changes gave errors as large as $4.1\times10^{-5}$.
The weak ratios $(1-Y/I)Y/f$ for the first law
at $k=10^{-4},10^{-6},10^{-8}$ were 7.99827,
7.999983 and 7.99999983. Both material laws
extrapolate consistently with 0, 4 and 8 at
$g=-1,0,1$.

**Decision.** Reject the reciprocal single-scalar
model as a complete dynamics of matter with this
coupling. Retain the static successes as targets
and the conformal control as a boost check.
[Derive the multi-source limit](moving_metric.md)
before trying an independent response to currents.
