# U-004d.02 · What causal response gives only transverse shear waves?

[Current constraint](current_response.md) · [Measured response of free mirrors](../u007/polarization.md)

## Protocol before the reduction

Keep a single retarded kernel and linear superposition
on a prescribed quiet, isotropic background. Matter
is a localized symmetric conserved energy, momentum
and stress distribution in three spatial dimensions.
Require only spatial rotations and reflections
for the local algebraic coupling to a symmetric metric
perturbation. Normalize the Newtonian response of
a static unstressed body. Do not use a known tensor
equation, preferred-frame cancellation, pressure yield
or light deflection to fix the remaining coefficients.

1. Impose that the **radiative tide**, for arbitrary
   conserved Fourier sources on the wave cone, be
   transverse and have zero trace. This is a new
   target. The event comparison alone cannot prove
   this target. Solve for all allowed coefficients
   at the common speed, then at a free wave speed.
   Check whether vanishing radiation is a loophole.
   Keep pure scalar and unadjusted vector controls.
2. Compare predictions for the pressure yield, static
   lensing, the stationary rotational term and clock
   response with the independently established needs.
   Identify equivalent existing equations and say
   which physical inputs they require. Check the
   algebra against sources with off-diagonal stress
   and nonaxial propagation. Reserve two non-unit
   speed ratios, random-looking rational stresses
   and one source vanishing in transverse projection.
3. Derive restrictions if either of the wave conditions
   is removed. Verify decisional implications over
   rational coefficients in Lean. Distinguish
   a coordinate condition from observable tides.
   Include energy conservation of the supplied source,
   retarded propagation and the count interpretation.
4. If a candidate survives, independently check
   the sign of mode energy and power from closed
   matter, gauge dependence and whether the local
   wrapped source can supply these quantities.

## Inputs and unknowns

Use $x^0=ct$ and spatial Cartesian components.
Write $\rho=T^{00}$ for energy per volume,
$j_i=T^{0i}$ for energy flux divided by $c$ and
$S_{ij}=T^{ij}$ for stress. Write $P=\mathrm{tr}\,S$.
These quantities refer to matter and any supporting
interactions. The ordinary-site current is separate.
Let $d=c/c_s>0$ and $s=d^2$. Use the retarded
potential

$$
\mathcal R[f]=\frac{G}{c^4}\int
 \frac{f(\mathbf y,t-|\mathbf x-\mathbf y|/c_s)}
      {|\mathbf x-\mathbf y|}\,d^3 y .
$$

Consider local linear driving of the components
of $h_{\mu\nu}$, using the same kernel in each.
Allow the most general algebraic coupling invariant
under spatial rotations and reflections. The only
input scalars are $\rho,P$. The only vector is
$\mathbf j$, and only $S$ supplies a trace-free
spatial tensor. Normalizing the static unstressed
$h_{00}$ to the earlier Newtonian acceleration leaves

$$
\begin{aligned}
h_{00}&=2\mathcal R[\rho+A P],\\
h_{0i}&=-2\mathcal R[B j_i],\\
h_{ij}&=2\mathcal R[(C\rho+D P)\delta_{ij}+E S_{ij}].
\end{aligned}
$$

At this stage there is no assumption of boost
invariance of the coupling. The metric description
of probes, a symmetric conserved source, one
massless cone and no derivatives of the input
in the coupling are substantial assumptions.

## Five conditions from radiation

For a plane component in outgoing direction
$\mathbf n$, derivatives are proportional to
$(1,-d\mathbf n)$. Conservation implies
$\mathbf j=d S\mathbf n$ and
$\rho=s\,\mathbf n^t S\mathbf n$ for the **source
amplitude sampled on that cone**. Arbitrary
symmetric $S$ at nonzero frequency is a valid
test of the stated source class. For instance set

$$
T^{00}=\partial_i\partial_j M_{ij},\quad
T^{0i}=-\partial_0\partial_j M_{ij},\quad
T^{ij}=\partial_0^2 M_{ij}
$$

for a smooth compact symmetric array $M$. Derivatives
commute, so this is conserved. A common bump with
nonzero transform at the sample times any constant
matrix supplies the six amplitudes independently.
One can add these perturbations to a static density.
They are tests of a linear rule, without a claim
that every perturbation occurs in a polymer.

The [observable tide](../u007/polarization.md) has
amplitude, up to the common phase derivative,

$$
K_{ij}=h_{ij}+d(n_i h_{0j}+n_j h_{0i})+s n_i n_j h_{00}.
$$

Suppress $2\mathcal R$ on the amplitudes. Take
$\mathbf n$ along the third axis and set
$X=S_{11}+S_{22},\ Y=S_{33}$. The off-diagonal
longitudinal elements are $(E-sB)S_{i3}$ for
$i=1,2$. For the third diagonal and the trace
in the two-dimensional transverse plane,

$$
\begin{aligned}
K_{33}&=(D+sA)X+[s C+D+E-2sB+s(s+A)]Y,\\
K_{11}+K_{22}&=(2D+E)X+2(s C+D)Y .
\end{aligned}
$$

Transversality requires three coefficient matches.
They reduce to $B=s+C,\ D=-s A,\ E=s(s+C)$.
The remaining trace conditions are $D=-s C$ and
$E=-2D$. Together these five independent conditions
give

$$
\boxed{(A,B,C,D,E)=(s,2s,s,-s^2,2s^2).}
$$

The surviving wave is $2s^2$ times the transverse
trace-free projection of $S$ in the suppressed
units. There is no solution in this class with
all waves zero. One may turn off tensor radiation
only by violating one of the conditions, changing
the allowed sources or changing the kernel class.

### Which assumptions carry the result?

- Demand transversality alone. Two parameters remain,
  $A,C$. Demand just zero **three-dimensional**
  trace, allowing longitudinal motion. Three remain.
- Static reciprocal work between any two sources
  requires $A=C$: the coefficient taking pressure
  to $h_{00}$ equals the one taking energy density
  to the trace coupling of $h_{ij}$ in
  $T^{\mu\nu}h_{\mu\nu}/2$. Here reciprocity is
  symmetry of the static response on the full
  input space. At common speed, this symmetry,
  the [crossing count](../u002/crossings.md)
  $A=1$ and transverse tides suffice to recover
  the same solution without separately imposing
  a zero trace.
- Alternatively use the full two wave conditions
  with speed free. Either the pressure count
  $A=1$ or the leading bending coefficient
  $C=1$ requires $s=1$. This is conditional
  matching. It does not independently predict
  a speed if neither measurement is supplied.

## At the common speed

Several earlier requirements follow simultaneously.

| Quantity | Predicted coupling | Earlier target |
| --- | --- | --- |
| Static clock perturbation | $h_{00}/2=\mathcal R[\rho+P]$ | Weak potential including pressure |
| Static pressureless ruler | $h_{ij}=2\mathcal R[\rho]\delta_{ij}$ | Leading lensing slope one |
| Momentum | $h_{0i}=-4\mathcal R[j_i]$ | [Rotating bodies and inertia](current_response.md) |
| Shear | $4\mathcal R[S_{ij}]$ off the diagonal | Two independent transverse wave amplitudes |

Using $\eta=\mathrm{diag}(-1,1,1,1)$ define
$\bar h_{\mu\nu}=h_{\mu\nu}-\eta_{\mu\nu}h/2$
where $h=\eta^{\alpha\beta}h_{\alpha\beta}$.
The selected response is precisely

$$
\bar h_{\mu\nu}=4\mathcal R[T_{\mu\nu}],\qquad
\partial^\mu \bar h_{\mu\nu}=0,\qquad
\Box\bar h_{\mu\nu}=-16\pi G T_{\mu\nu}/c^4 .
$$

This is the [linearized Einstein equation in Lorenz
gauge](https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S5.html).
The divergence follows from source conservation
and the retarded boundary condition. The transverse
condition imposed above is on the **physical tide**,
not on the raw retarded metric components.
The source pulse in U-004d.01 produces no change
before the retarded signal can arrive. Both
the spatial stress and the time-space metric now
participate in the response. A stand-alone shift
constraint would omit this coupling.

Only first order in the field has been recovered.
In particular the solution neither proves the
reciprocal exponential **nonlinear** exterior nor
derives the weak coefficient $\beta$ from linear
theory. A moving self-gravitating source generally
needs its gravitational stresses in the conserved
source at higher order. A literal assignment of
all metric components as independent physical
variables would require a new account of constraints,
energy and frame dependence.

## Checks

[Linear coefficient solver and tilted sources](check_stress_response.py)
and [V-046](../../verification/Universe/Tide.lean)

~~~sh
.venv/bin/python experiments/u004/check_stress_response.py primary
.venv/bin/python experiments/u004/check_stress_response.py reserve
~~~

The symbolic ranks for longitudinal cancellation,
trace cancellation and both were 3, 2 and 5.
The original scalar, the scalar with only its
shift repaired, and a pure density lapse all failed.
All 81 reserved cases passed, using three tilted
directions, seven rational stresses plus longitudinal
and transverse isotropic controls, and $d=1,2/3,7/4$.
The controls gave zero radiative tide as required.
V-046 verifies the rational implications for all
positive $s$, including necessity, sufficiency
and the alternative reciprocal match.

**Decision.** Keep the joint linear response as
a target. A pressure-weighted loss can supply its
temporal component. The other components require
the directional content of the same matter.
[Check energy and radiation](stress_energy.md)
and determine which part of the count survives
a coordinate change.
