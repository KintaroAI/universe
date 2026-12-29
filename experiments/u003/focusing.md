# U-003c.01 · Can a loss of space be read from physical volume?

[Original balance](current.md) · [Active emission](emission.md) · [Joint metric response](../u004/stress_response.md)

## Protocol

Keep the same positive normalization $\kappa$,
the weak acceleration calibration and the selected
metric coupling. Allow the temporal and current
measurements to depend on the local measuring
frame. Count the volume of a freely released
infinitesimal cloud and the number of graph sites
separately. First derive the ledger at linear
order. Then ask which hypothesis would extend a
measured volume law to strong fields.

1. Include the shift in the coordinate acceleration
   at release. Find the density variable that retains
   the source in the weak balance. Test a pure
   coordinate perturbation with nonzero apparent
   flow but zero physical tide, a plane wave and a
   supported static source. Compute the change of
   volume in a local freely falling frame. Identify
   an observable combination without fixing a gauge.
2. Take a smooth Lorentzian geometry with ideal
   test geodesics as an explicit additional assumption.
   Ask if the same pressure-weighted rule on all
   initially comoving small balls fixes a familiar
   nonlinear equation. Determine what it leaves
   free. Test a single frame, a direction average
   and ten differently moving balls. Check necessity
   and sufficiency by finite algebra in Lean, with
   separate symbolic and held-out contraction tests.
3. Use a rest energy density, stress anisotropy,
   internal motion and vacuum tension as controls.
   Compare a single invariant nonnegative loss per
   spacetime volume and the signed yield required
   by the small-ball law. Identify cases requiring
   creation or extra directions. Include local
   volume with nonzero relative velocities as a
   separate control and retain any mismatch.
4. Plan an operational test at finite resolution.
   No inference from the simulation clock alone.
   Distinguish background geometry, site bookkeeping
   and observer-dependent output.

## What remains of the loss balance

Use $x^0=ct$, signature $(-,+,+,+)$ and
$g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}$ in the
weak calculation. Define $q=4\pi G/\kappa$ as
in [the weak calibration](../u004/exchange.md).
In the preferred retarded coordinates of the
[joint response](../u004/stress_response.md)
let $U=h_{00}/2$. The original weak variables
$d_0=\dot U/\kappa,\ j_0=c^2\nabla U/\kappa$
then satisfy

$$
\dot d_0-\nabla\cdot j_0=\frac{q}{c^2}
  \left(T^{00}+\sum_i T^{ii}\right).
$$

This equation uses the temporal component of a
wave in Lorenz gauge. In a time-dependent field
the acceleration at release in the same coordinates
also requires the shift. If one keeps acceleration
equal to $\kappa j$ at that instant, one must use

$$
j_i=\frac{c^2}{\kappa}
   \left(\tfrac12\partial_i h_{00}-\partial_0 h_{0i}\right).
$$

To retain the balance, change $d_0$ by
$-c\,\partial_i h_{0i}/\kappa$. The Lorenz
condition gives $\partial_i h_{0i}=\partial_0\bar h_{00}$.
This gives a useful pair in arbitrary weak coordinates,

$$
d=-\frac1{2\kappa}\partial_t\sum_i h_{ii},\qquad
\boxed{\dot d-\nabla\cdot j=\frac{c^2}{\kappa}R_{00}^{(1)}}.
$$

The boxed equality is a linearized curvature identity.
It follows directly by differentiating, with no
gauge condition needed once the pair has been
defined. The change of variables has a cost.
Now $d$ measures a **rate** of change of spatial
volume per coordinate cell, divided by $-\kappa$.
It is dimensionless like the previous shortage.
It need not equal the fraction of missing sites.

For a coordinate perturbation
$h_{\mu\nu}=-\partial_\mu\xi_\nu-\partial_\nu\xi_\mu$,
$\kappa j_i=\partial_t^2\xi_i$ and
$\kappa d=\partial_t\partial_i\xi_i$.
Either can be nonzero on flat spacetime, with
zero net source. A transverse trace-free plane
wave in free coordinates has $d=j=0$ at linear
order and nonzero shear. A static weak source at
rest recovers the original acceleration potential.
One cannot identify an individual component with
physical inflow from these checks.

## A coordinate-independent measurement

In a small ball of freely released particles, let
$V$ be proper volume measured in the central
observer's local rest frame. Use central proper time
$\tau$ and prepare initially zero relative velocity
gradient. In the weak coordinates, the expansion
at a point momentarily at rest is
$\theta=V'/V=\nabla\cdot v+\partial_t h_{ii}/2$
to first order, with spatial indices summed. Its
initial derivative gives
$-\theta'=\kappa(\dot d-\nabla\cdot j)$.
There is a stronger statement that does not
require a weak field.

**New assumption.** Supply a smooth spacetime
metric and geodesic motion in four dimensions.
For a unit timelike direction $u$ and an orthonormal
comoving spatial frame, let $L$ map infinitesimal
initial separations to their later values.
Initial conditions are $L=1,\ L'=0$. The equation
of geodesic deviation gives
$L''_{ij}=-c^2 R_{i u j u}$ at release. Differentiating
$V/V_0=\det L$ gives

$$
-\frac1\kappa\frac{V''(0)}{V_0}
   =\frac{c^2}{\kappa}R_{\mu\nu}u^\mu u^\nu .
$$

The negative sign measures initial focusing.
The result is local in the zero-radius and
short-time limits. For finite time a trace-free
tide can change volume by first changing shape.

### Promote the same count law to every release

In the local rest frame let the matter input be
energy per volume plus the three pressures, as
required by the [motion test](../u004/local_budget.md)
and [line crossings](../u002/crossings.md).
In invariant notation the reading in that frame is

$$
Y(u)=2T_{\mu\nu}u^\mu u^\nu+T,\qquad
T=g^{\mu\nu}T_{\mu\nu}.
$$

Suppose **every** release, including ones moving
through the source, gives the operational loss rate

$$
-\frac{V''(0)}{\kappa V_0}=\frac{q}{c^2}Y(u).
\tag{1}
$$

The factor $\kappa$ cancels. Equation (1) is exactly
the [small-ball formulation of Einstein's equation
by Baez and Bunn](https://arxiv.org/abs/gr-qc/0103044)
with zero cosmological term. Indeed, define

$$
H_{\mu\nu}=R_{\mu\nu}-
 \frac{4\pi G}{c^4}(2T_{\mu\nu}-g_{\mu\nu}T).
$$

Equation (1) says $H(u,u)=0$ in all unit timelike
directions. The table below proves $H=0$ by a
finite set of readings. Taking the trace, then
substituting, gives

$$
R_{\mu\nu}-\tfrac12 R g_{\mu\nu}
     =8\pi G T_{\mu\nu}/c^4.
$$

A constant extra reading $s_0$ per unit time
would give a cosmological term on the left with
$\Lambda=-\kappa s_0/c^2$. Positive $\Lambda$
would require a defocusing contribution in these
conventions. The test does not choose a cosmological
constant. Nor does it fix the free tidal field,
initial conditions, topology or the microscopic
origin of any metric. Equation (1) is a powerful
**additional principle**. Recovering this known
equivalence is a way to specify what the emitter
must accomplish. It is not a derivation of Einstein
gravity from splitting and merging vertices.

### Ten releases distinguish a tensor

Use local orthonormal components with the following
four-velocities. Divide the entire row by the
listed divisor to get unit norm.

| Unnormalized directions | Divisor | Number | Information |
| --- | ---: | ---: | --- |
| $(1,0,0,0)$ | 1 | 1 | Temporal component |
| $(5,\pm3,0,0)$ and axis permutations | 4 | 6 | Three mixed components and three spatial diagonals |
| $(11,6,6,0)$ and distinct spatial permutations | 7 | 3 | Three spatial off-diagonals |

Opposite signs extract the mixed terms by
subtraction. Their sum and the first reading
determine each spatial diagonal. The final three
determine each remaining cross term. Any nine
scalar evaluations have rank at most nine for
an arbitrary symmetric four-dimensional form.
One release fixes one combination. Averaging the
six axial readings loses all mixed terms and
spatial anisotropy. This is a thought experiment
with ideal data, without practical error bars.

## A literal invariant deletion rate fails

A single number of actual deletions per proper
**spacetime** volume that is independent of who
passes through cannot in general equal (1).
For pressureless matter at rest with energy density
$\rho_0$, an observer of relative speed $\beta c$
needs $\rho_0(2\Gamma^2-1)$, where
$\Gamma=(1-\beta^2)^{-1/2}$. At $\beta=0.6$
this is $2.125\rho_0$. It is a local rate per
volume. Integrating over the Lorentz-contracted
body recovers $\Gamma(1+\beta^2)$ times the rest
integral, the earlier moving-mass requirement.

More generally a constant $Y(u)=k$ on all ten
directions forces $2T_{\mu\nu}-g_{\mu\nu}T=-k g_{\mu\nu}$
and $T_{\mu\nu}=(k/2)g_{\mu\nu}$.
It requires rest density $-k/2$. No positive $k$
can work at nonnegative density. Vacuum tension
$T_{\mu\nu}=-\rho_0g_{\mu\nu}$ gives $Y=-2\rho_0$,
so even an observer-dependent rule with removals
only fails on this stress.

This rules out one identification. Intrinsic
deletions can instead apply to a preferred
inventory, with moving apparatus reconstructing
(1) from additional momentum and stress data.
The alternative of an observer-dependent effective
volume needs a conversion between geometric
readings and the graph. Both require extra work.

## Velocity controls and checks

For initial relative velocity gradient $B=L'(0)$
at $L(0)=1$, the general determinant formula is

$$
\frac{V''(0)}{V_0}=-c^2R_{uu}
                +(\mathrm{tr}\,B)^2-\mathrm{tr}(B^2).
$$

In flat space $B=H\mathbf 1$ contributes $6H^2$.
Pure shear $\mathrm{diag}(H,-H,0)$ gives $-2H^2$,
a false positive for local loss even with zero
initial volume derivative. This is the local
kinematic content of the [Raychaudhuri equation](https://arxiv.org/pdf/gr-qc/0611123#page=6).
A measurement must reset all relative velocities
or correct for them.

[Curvature and reconstruction code](check_focusing.py) · [V-048](../../verification/Universe/Cloud.lean)

~~~sh
.venv/bin/python experiments/u003/check_focusing.py primary
.venv/bin/python experiments/u003/check_focusing.py reserve
~~~

The curvature symbol, gauge, transverse wave,
static gradient and general determinant passed.
The ten normalized readings gave full rank, with
a distinct blind direction on removing any one.
Five stresses including dust, vacuum tension,
radiation, anisotropy and momentum reconstructed
35 additional moving-frame readings exactly.
V-048 checks rational form equality and the
invariant-loss obstruction. The spacetime
interpretation is a separate argument.

**Decision.** Retain the operational focusing
law as a demanding benchmark. Check [finite-size
clouds](clouds.md) and then a candidate microscopic
source of the directional data.
