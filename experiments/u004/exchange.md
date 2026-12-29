# U-004b.02 · Can one coupling account for both roles of a source?

[Force comparison](composition.md) · [Transport](../u003/current.md) · [Slow probes](response.md)

## Protocol before calculation

Keep the prescribed ordinary-space deficit, undamped propagation
and zero circulation. Replace the independent force rule with a
candidate **action**. A normalized smooth profile $h_i(x-X_i)$
of fixed shape terminates marks at rate $Q_i h_i$ with its
center $X_i$. No flight delay in this test. The action may
couple each center and field only via this terminal rate times
the local memory $P$. Include ordinary inertial terms and
the constant-coefficient quadratic wave action. Use a common
positive density $\rho$ to set units of energy.

1. Compute the relation between $\kappa_i,M_i,Q_i$ implied by
   the action. Derive energy and momentum accounts, including
   self terms and motion. Check attraction and balance with two
   prescribed nonoverlapping bodies and arbitrary translations.
   Demand a negative pair potential. Show explicitly which
   selection of charges, if any, gives common acceleration.
2. Before testing motion on the grid, use a finite set of real
   Fourier modes on a periodic line with compensating background.
   This preserves translations. Using exact arithmetic at
   nonsymmetric phases, test both time derivatives of the total
   charges. Independently perturb the passive coefficient,
   remove the field momentum term, and hold the total source
   strength fixed while changing a profile. Reserve independent
   mode lists and phases. Predict exact cancellation for a
   common coupling and a detectable residual in each broken
   control. These are identities, without random samples.
3. Compare with a genuinely absorbing core. If rejected matter
   is sent back with zero mean momentum in the rest frame of
   the core, and the effective mass absorbed is $\rho Q_i$
   per second, predict that matching gravity by this mechanism
   alone also forces a large drag for any medium speed below
   $c$. Use representative $9.8$ m/s² near Earth. Check the
   implied annual angular momentum loss and estimate the
   maximum allowed relative drag if all the reported
   [LAGEOS-1 orbital decay](https://ilrs.gsfc.nasa.gov/lw18/docs/papers/Posters/13-Po57-Sosnica.pdf#page=2)
   were assigned to it. Compare both with full entrainment
   and with drag suppressed by a factor of a million. This
   is a scale comparison with existing data. Check a
   speed-unbounded control.
4. Test a static energy account and estimate the power per
   mass if the whole absorbed mass has to be replaced from
   the source's own rest energy. Avoid assuming that the
   simulation count already measures mass or energy. Identify
   which question about binding remains.

## A conservative slow limit

Write $s=\sum_i Q_i h_i(x-X_i)$ and keep $M_i,Q_i$ fixed.
Consider

$$
L=\sum_i\frac12 M_i|\dot X_i|^2+
\rho\int\left[\frac{P_t^2}{2c_s^2}-\frac{|\nabla P|^2}2+sP\right]d^3x.
$$

Every term has units of energy. The new scale $\rho>0$ has
units of mass per volume. It does not by itself identify a
mass of an ordinary site. Variation of $P$ gives the
[undamped equation](../u003/current.md). Differentiating a
translated profile has the opposite sign to differentiating
it in space. After an integration by parts,

$$
M_i\ddot X_i=\rho Q_i\int h_i(x-X_i)\nabla P(x)\,d^3x .
$$

So $\kappa_i=\rho Q_i/M_i$. This derives the current
response conditional on an action with that source term.
There is a useful converse. In a local action with no
matter derivatives of $P$, fixed $s$ and that quadratic
wave term, the required field source fixes the interaction
to $\rho sP$ up to terms independent of $P$.

If $Q_i/M_i=q$ is universal, $\kappa=\rho q$ and the observed
weak coupling would require $\rho q^2=4\pi G$. This fixes
**one combination**. Proportionality to mass remains a
selection on the sources.

### Accounts over all space

Assume vanishing surface terms or include the boundary
fluxes. One has

$$
\begin{aligned}
E &=\sum_i M_i|\dot X_i|^2/2+
 \rho\int[P_t^2/(2c_s^2)+|\nabla P|^2/2-sP]\,d^3x,\\
\boldsymbol\Pi &=\sum_i M_i\dot X_i-
 (\rho/c_s^2)\int P_t\nabla P\,d^3x .
\end{aligned}
$$

The positive quadratic part of the field energy changes at
$\rho\int sP_t$. The interaction cancels this term and
leaves $-\rho\int s_tP$. Translation of $s$ makes it
the negative of the work per second on the bodies. The
derivative of the field momentum gives $-\rho\int s\nabla P$,
since $\int(\Delta P)\nabla P$ and $\int P_t\nabla P_t$
are surface terms. Matter thus supplies both missing terms.
If the rate changes explicitly, an extra power
$-\rho\sum_i\dot Q_i\int h_i P$ remains in this account.
Switch-on is driven.

In a static solution with fields vanishing at infinity,
$\int|\nabla P|^2=\int sP$. The net field plus interaction
energy is **negative**, $-\rho\int sP/2$. For two spherical
profiles whose outer balls are disjoint, the shell average
gives the pair term $-\rho Q_1Q_2/(4\pi D)$ at center
distance $D$. The force is attractive. Each body's own term
is independent of translation. For a uniform ball of radius
$R$, direct integration gives $-3\rho Q^2/(20\pi R)$.
A point has divergent self energy in this idealization.

An unresolved problem is visible here. Bringing fixed sources
closer changes total energy but leaves the exterior monopole
$\sum_i Q_i$ unchanged. If rest energy contributes to inertia,
there must be feedback on the active charge to continue satisfying
the [material requirement](composition.md). This action also
takes the kinetic masses as inputs. It does not compute the
inertia of a moving cloud.

## Test against a live field

The [exact check](check_exchange.py) uses a periodic coordinate
of period $2\pi$, volume normalized to one, and the real basis
$(\cos kx,\sin kx)$. Retain both phases of every listed mode.
The average loss is separately compensated. A normalized profile
has mean one and cosine coefficients
$(-1)^{ik}/[(i+1)(k+2)^2]$ in its own translated coordinates,
with index $i$ starting at zero. The sum of absolute amplitudes
is less than one. Phase rotations use rational points on a
unit circle, with no angular rounding. The field and its time
derivative are supplied independently of the sources.

For each mode let $p,b,S$ be the two components of potential,
its derivative and source. Then $\dot b=c_s^2(S-k^2p)$.
Field momentum per mode is
$\rho k(p_1 b_2-p_2 b_1)/(2c_s^2)$.
Differentiate this and all the energy terms explicitly.

~~~sh
.venv/bin/python experiments/u004/check_exchange.py simple
.venv/bin/python experiments/u004/check_exchange.py reserve
~~~

All 16 tests including translated copies had zero residual for
both derivatives. Modes were $(1,2,3)$, then $(2,3,7)$,
$(1,5,6,9)$ and $(3,8)$ with two to four bodies. All 48
broken controls gave nonzero momentum residuals. Changing the
passive coefficient or its sampling profile alone also broke
the energy account. Omitting field momentum left energy intact.
SymPy checked the ball and pair integrals independently.

## Physical comparison with direct absorption

For the following test only, let $\rho$ also be actual mass
density. Transfer $\rho Q$ per second from a stream at mean
velocity $j$ and eject the same mass isotropically in the
rest frame. Ordinary low-speed momentum exchange then gives
$\kappa(j-v)$. A reservoir moving uniformly can be removed by
taking relative velocities of two bodies with the same
$\kappa$. In the central approximation the relative specific
angular momentum obeys $\dot H=-\kappa H$.

Use $g=9.8$ m/s² as a representative field, the steady
undamped limit $d=0$ and $|j|\le c$. The response coefficient
is at least $g/c=3.27\times10^{-8}$ per second. Using
[the SI values of $G,c$](https://physics.nist.gov/cuu/Constants/Table/allascii.txt),
this implies $\rho=\kappa^2/(4\pi G)\ge1.27\times10^{-6}$
kg/m³ and $q\le0.0257$ m³/(kg s). Even the smallest allowed
$\kappa$ removes **64.4% of angular momentum per Julian year**
in the drag model, if no other torque acts. Do not extrapolate
a fixed circular orbit through such a large loss.

For a small extra drag $-\lambda v$ the change in orbital
energy per mass is $-\lambda v^2$. Averaging a Kepler orbit
uses $\langle v^2\rangle=\mu/a$ (integrate
$d(x\cdot v)/dt$ over a period), giving $\dot a=-2\lambda a$.
At $a=12\,274$ km the [reported LAGEOS-1 fit](https://ilrs.gsfc.nasa.gov/lw18/docs/papers/Posters/13-Po57-Sosnica.pdf#page=2)
of $-0.203$ m/year would give $\lambda=2.62\times10^{-16}$
per second if entirely assigned to this term. That permits
a drag coefficient of only about $8.02\times10^{-9}$ of
even our minimum response. A millionfold reduction still
gives 25.3 m/year. This is a budget comparison, without fitting
other perturbations or ruling out compensating forces. Removing
the speed cap would require a nominal near-Earth stream speed
of about $1.25\times10^8 c$ at the fitted rate.

Finally, if rest energy of the emitter had to pay $\rho c^2$
for each unit volume lost, the required power per mass would
be $\kappa c^2$, at least $2.94\times10^9$ W/kg. No such
energy cost follows from the signed count or from the action.
There is no continuous wave power needed for its steady static
field. The inventory of ordinary quanta still needs supplying.

**Decision.** Drop direct momentum capture as the dominant
response. Retain the conservative action as a reference.
Its interaction acts at the same place and time as the
loss. A delayed mark and a moving core need a separate test.
