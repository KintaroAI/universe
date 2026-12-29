# U-004a.03 · What must a free probe measure?

[Source](../u003/emission.md) · [Transport](../u003/current.md) · [Two-source test](pair_review.md)

## Protocol before derivation

Fix an open, prepared Euclidean space. Use the supplied emitter
and transport law from rest. Let $Q=\int s\,dV$ measure consumed
reference volume per time. Use balanced background changes,
stationary mean emission, no incident waves or imposed
circulation, and vanishing accumulated shortage at infinity.
For the transient control let $\gamma=0$. Distinguish a
stationary solution from a limit reached with reflecting walls.

A probe now has an independent velocity. Begin with an
instantaneous isotropic acceleration response to the local
current $j$ and scalar $P$. Ask which responses survive
source additivity and the absence of a force inside a uniform
shell. Compare direct entrainment and a linear response to
relative velocity. Neither the transport nor the probe has
access to source mass, center or distance.

1. Derive the exterior from a radial distribution of *terminal
   collisions*. Predict that every finite spherical distribution
   gives the same exterior field at fixed $Q$. An exponential
   tail should leave a fractional error equal to the unspent
   fraction. Check both exact formulas and independent angular
   integration for shells of radius 1 and 3 with one field
   point inside and two outside. Avoid the shell surface.
2. A response that is additive for independent sources,
   rotationally covariant and depends only on $(P,j)$ should
   reduce to one constant times the current. Compare a nonlinear
   magnitude, an extra dependence on $P$, and relative-velocity
   impulses as explicit alternatives. Determine which step
   assumes universality across probes. Check dimensions.
3. Predict a signal front and a stationary current with a
   different radial dependence from the shortage during
   turn-on. Use a finite pulse as a control for the sign
   of the transient term. Test an enclosed ball's time-dependent
   budget independently of the steady result.
4. Reserve two noncoincident disjoint clouds, a hollow source
   encircling a smaller off-center one, strengths 1 and 7,
   and a tilted three-dimensional pair. Test equal and unequal
   passive coefficients. Compare tidal signs at a symmetric
   midpoint with the [obstruction](pair_review.md).
   Reject the reduction on a counterexample in its domain,
   a failed exact identity or a discrepancy above $10^{-9}$
   in nondimensional field or derivative (absolute for zero).
   No random samples.

A match warrants a three-dimensional simulation with purely
local transport and an independent test of probe coupling.
It cannot establish that any known particle has this response.

## Conditional exterior law

Consider a spherical cloud at rest. Integrate the steady
continuity equation over a ball. Write $F(r)$ for the fraction
of collisions inside the ball, weighted by their **net**
consumption. Assume nonnegative losses with no omitted splits.
The sign is fixed by the positive shortage. Spherical symmetry
and $j=\nabla P$ give

$$
j_r=-\frac{Q F(r)}{4\pi r^2},\qquad
P(r)=\frac{Q}{4\pi}\left(\frac{F(r)}{r}+
  \int_{(r,\infty)}\frac{dF(x)}{x}\right).
$$

Here $Q$ has units of reference volume per time. For one
terminal merger per mark, $Q=J/n_0$. The second formula follows
by integrating the first from infinity. At a discrete shell
use the appropriate one-sided derivatives. No loss at a given
point is needed for a current there.

Three assumptions do much of the work. The area of a sphere
grows as $r^2$ in the supplied geometry. The inventory is
stationary. Outside a compact cloud no further loss occurs.
For fixed $Q$ the exterior is independent of the cloud shape
**within spherical symmetry**. An exponential flight distance
with mean $\ell$ leaves fractional current error $e^{-r/\ell}$
at $r$, so requiring less than $\epsilon$ error down to
$r_{\min}$ needs $\ell<r_{\min}/\log(1/\epsilon)$ for
$0<\epsilon<1$. This bound concerns a point emitter in a
prescribed medium. A hollow sphere has $j=0$ inside yet
$P$ is a nonzero constant there.

### Why a change of velocity is different from a velocity

Allow a probe with independent velocity to have instantaneous
acceleration $A(P,j)$. Test the hypothesis that the response
is isotropic and adds under superposing independent stationary
sources. Ignore any dependence on the probe's initial velocity,
higher derivatives, orientation, history or extra medium variables
for this first comparison.

1. Rotation covariance requires $A(P,0)=0$. Adding a spherical
   shell about the observer can raise $P$ by any positive
   amount without changing $j$. Additivity makes the acceleration
   unchanged. Thus two realizable states with the same $j$
   have the same response. Any current vector at a point can
   be realized by positioning a compact spherical source outside
   that point and varying its strength.
2. Rotations that fix $j$ require the response along $j$.
   For two nonparallel currents their sum and the sum of
   responses must be parallel. Equating the two independent
   components forces both coefficients equal. Compare parallel
   currents through a third nonparallel one. No continuity or
   chosen radial force exponent is required.

Hence the only such response is $A=\kappa j$, with $\kappa$
an inverse time, including zero and either sign. Choosing
$\kappa>0$ yields attraction. For this response and compact
sources outside their clouds,

$$
\ddot{\mathbf x}=\kappa\nabla P,\qquad
\mu_i=\frac{\kappa Q_i}{4\pi},\qquad
\ddot{\mathbf x}=-\sum_i\mu_i\frac{\mathbf x-\mathbf x_i}{|\mathbf x-\mathbf x_i|^3}.
$$

The last equality is the
[Newtonian test-body law](https://openstax.org/books/university-physics-volume-1/pages/13-1-newtons-law-of-universal-gravitation)
if $\mu_i=GM_i$. This match is **conditional**. We supplied
independent velocities, a local acceleration response, additivity,
the geometry and the sign. The derivation does not explain those
properties. Neither $Q_i/M_i$ nor a common $\kappa$ across
probe types follows. Static trajectories fix only their product
with the chosen units. Multiplying all $Q_i$ by the same
factor and dividing all $\kappa$ by it leaves these predictions
unchanged.

For the two sources at $\pm d e_x$ the acceleration derivative
at balance is $(2\mu/d^3)\operatorname{diag}(2,-1,-1)$.
A probe initially at rest there has zero acceleration. A
transverse displacement feels attraction back toward the axis.
Equating probe velocity to the current would square a velocity
gradient at that point, producing an entirely different
[tidal test](pair_review.md). An inner shell tests a different
aspect. Static current alone cannot give a clock any indication
that an enclosing shell has been added. The accumulated scalar
is available to a clock only if the microscopic rule retains it.

### Why absorption kicks need a separate test

For a simple relative-velocity response
$\dot v=\kappa(j-v)$ at the reference density, a probe released
from rest would initially pass the same gravity test. Later
its specific angular momentum $h=\mathbf x\times v$ around a
fixed spherical source would obey $\dot h=-\kappa h$. Thus
$h(t)=h(0)e^{-\kappa t}$. No circular orbit with nonzero
angular momentum persists. The position-only response instead
conserves $h$. A microscopic coupling by ordinary impacts must
explain how the drag term is suppressed. The comparison is
specific to this kick rule.

### Bodies with finite extent

If a spherical test body averages the field with any normalized
radial weight, an exterior source farther away than the sum
of radii gives exactly the field at the body's center. For
distance $R>a$ the angular mean of $1/|\mathbf R+a\hat n|$
over directions $\hat n$ is

$$
\frac12\int_{-1}^1 (R^2+a^2+2Rat)^{-1/2}\,dt=\frac1R .
$$

Differentiate with respect to the center and sum over test
radii. Inside a hollow source, the same calculation gives a
constant $1/a$ for $R<a$. A sufficiently small enclosed body
feels no net force. The average field of the inner body over
the outer shell vanishes too, when all its support lies fully
inside. No statement is made about overlapping clouds or a
self-force in motion.

## The start of a signal is measurable separately

For a time-varying point loss $Q(t)$ in a quiet unbounded
undamped medium, set $t_r=t-r/c_s$. The outgoing solution is

$$
P=\frac{Q(t_r)}{4\pi r},\quad
d=\frac{Q'(t_r)}{4\pi c_s^2 r},\quad
-4\pi r^2 j_r=Q(t_r)+\frac{r}{c_s}Q'(t_r).
$$

To see this, outside the point the wave equation for $rP$
is the one-dimensional wave equation. Outgoing propagation
allows only a function of $t_r$. The integrated loss fixes
its normalization as $r\to0$ by continuity. This is also
the [free-space retarded Green function](https://ocw.mit.edu/courses/6-635-advanced-electromagnetism-spring-2003/4db413175ea6de6e18c4e4a6d21c227a_Mar12.pdf#page=2).
Use linear superposition for distributed sources, delaying
each contribution by the travel time **to** the collision
as well as the time from there to the probe. Treat the ideal
point as a distribution, excluding its singular neighborhood
from a small-perturbation interpretation.

The second term in the inward flux falls only as $1/r$
in the current. A sufficiently rapid switch-off briefly
**reverses** the measured current even with $Q(t)\ge0$.
The regional deficit is
$\int_{t_r}^{t}Q(y)\,dy-(r/c_s)Q(t_r)$.
Its derivative is $Q(t)+4\pi r^2 j_r$, closing the budget.
A constant source leaves $d=0$ behind the front. For a
smooth finite pulse all three return to zero in the wake.
A derivative-free retarded inverse-square prescription would
miss both the budget and the reversal.

## Checks

[SymPy and independent quadrature](check_response.py) verified
the time-dependent equations, torque and six spherical averages
with largest absolute angular discrepancy $3.95\times10^{-17}$.
All six exponential tails matched. Of 27 samples of a compact
$\sin^4(\pi t)$ pulse on the unit interval, three had reversed
flux and eight were after passage. Enclosed budget discrepancies
were below $7\times10^{-15}$. For twelve reserved sphere pairs
and nine derivatives the maximum absolute residual was below
$5\times10^{-11}$. With $Q/M$ fixed, unequal passive coefficients
broke force cancellation wherever the two forces were nonzero.
This integration uses the analytic benchmark. The next test
must generate the current locally.

~~~sh
.venv/bin/python experiments/u004/check_response.py all
~~~

No seeds or stored inputs. No motion of the sources or
relativistic comparison is included here.
