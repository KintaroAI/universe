# U-002c.01 · Can a wrapped line supply its own radius, clock and active mass?

[Original questions](../../docs/foundations.md) · [Clock controls](../u005/cavity.md) · [Inventory](../u004/local_budget.md)

## Protocol before calculation

Return from the inverse problem to a proposed wrapped
configuration. Supply a closed line with positive energy
per local length, plus a compact phase with positive
quadratic energy in its gradient along the line. A prepared
nonzero winding cannot change while the phase is continuous
and the line is closed. Take a thin core. Ignore its own
field and use a background nearly constant across it. Use
the reciprocal factors for matter. Charge means the
**scalar source** in these tests, not electric charge.

- Minimize energy over phase profiles and lengths at fixed
  winding. Predict a nonzero radius for a circle and a
  discrete mass ratio with winding. Test whether the
  active source equals the inertia including the tension
  and whether any negative contribution is required.
  Include a confining area or volume as controls. Compare
  a zero winding and no tension. Check deformations of
  fixed length independently of radial stability.
- Allow the ring to breathe. Use a local world-sheet
  action for the tension and phase, with signals propagating
  at $c$ along the line. Keep a pure spatial winding in
  material coordinates. Extract the radial action in
  coordinate units. Check whether the mean active strength
  still equals energy after averaging a moving internal
  cycle. Test if the instantaneous source is positive.
  Compare the inferred rate with the externally supplied
  conversion in U-004b.03.
- Predict that a small signal makes one circuit in a
  small radial period. Try to establish or refute this
  beyond linear oscillations. Derive first, then freeze
  amplitudes, backgrounds and tolerances for independent
  radial integration and event measurement.
- Treat the [current-carrying string loop literature](https://arxiv.org/pdf/1206.5658#page=5)
  as a known comparison. This proposal introduces a tension
  and a phase, neither present in the original neutral
  rewrite graph. Try to realize the latter by connectivity
  or a local dynamic cycle if the test succeeds. Preserve
  failures including any inability to choose shape, avoid
  unwinding or account for self forces.

## Local model and static balance

Use a uniform patch with local time $T$ and locally measured
length, ignoring gradients across the loop. Tension $\mathcal T$
has units of energy per length. A periodic angle $\phi$ has
stiffness $K$ with units of energy times length. Both constants
are positive inputs. On a closed line of length $L$ use

$$
E_{\rm rest}=\oint\left[\mathcal T+
                 \frac K2(\partial_\ell\phi)^2\right]d\ell,
\qquad \oint\partial_\ell\phi\,d\ell=2\pi n .
$$

Integrating the square of
$\partial_\ell\phi-2\pi n/L$ gives the minimum gradient
energy at uniform winding. Write $r=L/(2\pi)$, which is a
radius only for a circle. With $a=2\pi\mathcal T$ and
$b=\pi K n^2$ the minimum at given length is

$$
W(r)=ar+b/r,\qquad
W(r)-2\sqrt{ab}=\frac a r(r-\sqrt{b/a})^2.
$$

Thus $r_0=\sqrt{b/a}$ and $E_0=2\sqrt{ab}$ for nonzero
winding. Both grow as $|n|$. Separating one winding from
another of the same sign has no binding cost at this level.
Zero winding allows collapse and zero tension allows
indefinite expansion. The Hessian in the length direction
is positive, $W''(r_0)=2a/r_0$. **Every shape of this length
is degenerate** after the phase relaxes. Connectivity and a
thickness or a bending cost would matter even for two nearby
strands. There is no protection against cutting the line.

This balance appears in existing current-carrying string
models. Compare [Stuchlík and Kološ, equations 21–25](https://arxiv.org/pdf/1206.5658#page=5)
for the effective potential and [Blanco-Pillado, Olum and Vilenkin](https://arxiv.org/pdf/astro-ph/0004410#page=4)
for shape freedom in a related chiral system. Stability
in a [resolved field theory](https://doi.org/10.1103/PhysRevLett.91.141601)
does not transfer to this thin line.

With the selected [uniform factors](../u005/shell_units.md)
$A=e^{-U},B=e^U$, coordinate radius $R=r/B$ and a static
energy component $E_d\propto r^d$, the active strength
of $A E_d$ at fixed coordinate shape is $(1-d) A E_d$.
For a line, tension contributes zero. The winding
contributes twice its energy. At the minimum the two
energies are equal and the total source is $AE_0$.
A positive area or volume term alone contributes **negative**
strength. At any relaxed overall scale the condition
$\sum d E_d=0$ still makes the sum of the strengths equal
the total coordinate energy. Such a cancellation would
need local signs or a redistribution if every individual
mark must consume ordinary space.

The equilibrium length in coordinates now adjusts as
$1/B$ with no external supports. This uses universal
coupling to the local length from the outset. The stationary
pure winding has zero net longitudinal stress pointwise
at $r_0$ and no energy current. To see what this implies
for inertia, its flat-space stress tensor in that frame
has only an energy density. Under the assumed Lorentz
kinematics a boost gives energy and momentum densities
$\Gamma^2$ and $\Gamma^2 v/c^2$ times the rest density.
Integrating over the contracted profile removes one
factor of $\Gamma$. Thus the stationary composite has
inertial mass $E_0/c^2$. This argument uses the matter
kinematics, independent of any field created by the line.

## Breathing clock

Complete the line action using the induced world-sheet
metric $h$ of the embedding in local Minkowski units.
Take coordinates $T,\theta$, $0\le\theta<2\pi$, and

$$
S=-\int dT\,d\theta\,\frac{\sqrt{-\det h}}c
       \left[\mathcal T+\frac K2 h^{ij}
                           \partial_i\phi\partial_j\phi\right].
$$

For the circular ansatz $h_{TT}=-c^2\alpha^2$,
$h_{\theta\theta}=r^2$, $h_{T\theta}=0$ and
$\alpha^2=1-(dr/dT)^2/c^2$. The pure winding
$\phi=n\theta$ solves the phase equation since the
coefficient of its spatial derivative has no angular
dependence. Reduction to the radial coordinate gives

$$
L_t=-A\,W(BR)\sqrt{1-\frac{B^2\dot R^2}{A^2 c^2}},
\qquad H=A\sqrt{\frac{c^2P^2}{B^2}+W(BR)^2}.
$$

Here $P=\partial_{\dot R}L_t$ and dot denotes a coordinate
time derivative. In local variables $p=P/B$, $E=H/A$.
The derivative with respect to $U$ at fixed $R,P$ gives
an exact virial relation

$$
J=-\partial_U H=H+P H_P-R H_R
  =H+\frac{d(RP)}{dt}.
$$

More generally the derivative of the size-momentum product
is multiplied by $g$ in this relation for $B=e^{gU}$.
For our reciprocal factors

$$
\frac JA=\frac2E\left(c^2p^2+W(r)\frac b r\right)>0 .
$$

Thus a complete periodic motion gives mean strength $H$
even away from the energy minimum. At fixed angular
density a prescription using only $2b/r$ and the proper
clock of a strand would miss the radial momentum term.

Let $y=r^2$. In the proper units of the center,
$dr/dT=c^2p/E$ and

$$
\left(\frac{dy}{dT}\right)^2=
\frac{4c^2}{E^2}\big[-a^2 y^2+(E^2-2ab)y-b^2\big].
$$

Start at the outer turning radius. For
$s=\sqrt{1-4ab/E^2}$, $0\le s<1$,

$$
\Omega=2ac/E,\qquad
y=\frac{E^2}{4a^2}(1+s^2+2s\cos\Omega T),\qquad
J=H(1-s\cos\Omega T).
$$

The coordinate period is $\pi E/(acA)$. At zero amplitude
use the small-oscillation limit. Each cycle requires
$\pi q E^2/(a c^3)$ of lost reference volume under the
[unweighted ledger](../u004/local_budget.md), independent
of the background. A fixed integer of identical marks per
cycle would need to change with excitation energy and,
in the unexcited family, as $n^2$.

### Is a radial cycle a circuit?

For a test signal following the induced null directions,
$d\theta/dT=c\alpha/r=c(a+b/y)/E$ in the positive direction.
Since

$$
\frac1{2\pi}\int_0^{2\pi}
 \frac{1-s^2}{1+s^2+2s\cos z}\,dz=1
$$

by the tangent half-angle substitution, the signal makes
**exactly one lap** in each full radial cycle, at every
amplitude. This is a kinematic comparison. It does not
prove that any single mode of the coupled phase and line
can be fired as a nondispersive signal. The radial clock
is itself dynamical. Its frequency decreases with excitation
and is $c/r_0$ at small amplitude.

## Numerical protocol frozen after the derivation

Use coordinate $R,P$ as dynamical variables, $c=1$.
Measure two successive returns to the outer turning point
after launch. Numerically integrate the angle using actual
velocity, the source using the fixed-velocity variation of
the Lagrangian and its time integral independently. Do
not generate a trajectory from the expression for $y$.

- First use $(a,\pi K,n)=(1,1,1)$, $U=0$, $s=0.2$.
- Reserve $(1,1,1),(3,2,-2),(0.4,1.7,3)$, backgrounds
  $-0.15,0,0.35$ and amplitudes $0.002,0.2,0.65,0.92$.
  Start from rest at the larger radius determined by
  energy. Require fractional errors below $10^{-7}$ in
  energy, period, circuit, cumulative strength and squared
  radius relative to its maximum. Compare instantaneous
  strengths in units of the initial energy. Reject on
  negative strength. Compare loose and tight integrations.
- Check the minimum, virial and angular relations separately
  by symbolic algebra. V-039 will check finite identities.
  Test static deformations and loss of stabilizing terms.
  Follow a pass by releasing the restriction to circles.
  This is still an ideal line. No integer collision rule,
  source creation, quantum spin, or self field has been
  derived.

## Results

[Symbolic and profile controls](check_loop.py) ·
[Event integration](loop_orbits.py) ·
[Finite rational checks](../../verification/Universe/Loop.lean)

~~~sh
.venv/bin/python experiments/u002/check_loop.py simple
.venv/bin/python experiments/u002/check_loop.py reserve
.venv/bin/python -m pip install -r experiments/field-requirements.txt
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u002/loop_orbits.py simple
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u002/loop_orbits.py reserve
~~~

All four perimeter decompositions gave the same minimum
after redistributing the phase. Each of 18 uneven
redistributions raised the energy. Five angular integrals
up to $s=0.999$ gave one lap to within $10^{-25}$.
SymPy verified the Hamiltonian identities and radial
trajectory. Lean checked the minimum, instantaneous
virial algebra and finite sums of integrated strengths.
The continuum action and integration over a period remain
mathematical arguments outside Lean.

The integration used DOP853 with two relative tolerances
and a maximum step independent of the predicted period
coefficient. The solver located outer turning points
through signed momentum crossings. The following are
maximum errors across the 36 reserved cases. Each case
included two measured periods.

| Reading | $2\times10^{-9}$ | $2\times10^{-12}$ |
| --- | ---: | ---: |
| Energy | 7.65e−9 | 1.43e−11 |
| Period | 8.05e−10 | 1.35e−12 |
| Circuit | 2.85e−10 | 1.35e−12 |
| Total per period | 1.60e−9 | 1.35e−12 |
| Squared radius | 3.37e−9 | 7.12e−12 |
| Strength | 1.62e−8 | 2.98e−11 |

The minimum sampled strength was $0.08H$ at $s=0.92$.
These numbers check the calculation within its circular
ansatz. High accuracy here says nothing about persistence.

**Decision.** The line supplies a radius, clock and
the target mean source **under the assumed coupling**.
A single fixed mark per period does not suffice across
states. Test [noncircular perturbations](loop_shape.md)
before adopting a clock. The term that supports the ring
against collapse can also push distortions outward.
