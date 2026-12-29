# U-004a.01 · Can collisions supply a river carrying free probes?

[Original calculation](../../docs/derivations.md#working-backward-from-gravity) · [Net count](../u003/emission.md) · [Two centers](pair_review.md)

## Protocol before calculation

Work backward from Newtonian radial fall in a prepared
three-dimensional Euclidean region. Use external time and fixed
volume per ordinary quantum. Assume spherical symmetry, steady
state, zero speed far away, and a stationary source with isotropic
outward launches. Subtract a balanced background. Give a passive
probe exactly the local ordinary velocity. Measure acceleration
by the second derivative of its position. Initially keep all core
and flight terms in the balance. Test the exterior of finite
clouds separately.

For zero-cost excitations predict that ordinary loss per unit
radius must *increase* to sustain the target, whereas absorption
with constant mean free path, a positive mixture of such paths,
or constant repeated catalytic losses along an unattenuated ray
cannot supply this profile from the center. Look for a finite
annulus error bound using the first and last speed and the change
of squared speed between them. Check the effect of unknown
boundary speed. An interior negative count change at launch or
core production may spoil a bound. State exactly what sign and
shape assumptions each test needs.

Compare a compact cloud, an exponential cloud, a mixture and
persistent catalytic contact. With identical independent emitters
at fixed geometry, predict the tracer acceleration will be
quadratic in launch rate. Test shell ratios 2, 4 and 8 and source
multipliers 2 and 4 first. Reserve a ratio of 16, rational
piecewise shell hazards with a positive core, a delayed peak
and a varying background density. Require algebraic identities
to hold exactly or state precision for transcendental checks.
Use a designed right answer only as a positive control.

A successful replacement must predict forces across distances
and source strengths with one calibration, and account for
a probe released with an independent initial velocity. If
advection fails, keep the source intact and change how probes
respond. No search over projectile trajectories or force fits
enters the source rule. No random draws in this check.

## Quantitative predictions before checks

Write $q=Q_V/(4\pi)$ for inward volume rate divided by solid
angle. Take $u=q/r^2>0$. Test any profile with
$0\le r q'\le q$ on $[a,b]$. Let $H=b/a$, $g=-u u'$ and
$k=r^2 g$. Predict that
$\max k/\min k\ge\max(1,2H/3)$, even with no condition on
the exterior speed. Seek an extremizer with a continuous
nonincreasing loss per unit radius. Verify the disputed factor
$2/3$ analytically, by a finite inequality and by an independent
check of the extremizer. An exact fit to constant $k$ on a
short interval would disprove any stronger blanket statement.

Separately use the ratio of drops in $u^2$ over two adjacent
radii multipliers $h>1$. Predict an upper bound
$(h^2+1)/h^4$ from just three flux values, including equality
for linear growth followed by saturation. The inverse-square
target gives $1/h$. Test the bound at $h=2,4,8$, reserving
$h=16$ and fractions $3/2,5/3,7/2$. Include an increasing
loss density and explicit launch credit as controls outside
the class. For nonnegative core budgets use constant losses
on the intervals from zero through the three sample radii,
all nonincreasing triples in steps of $1/4$ from 0 to 2 and
core consumption $0,1/3,2$. Exclude zero flow. For transcendental
tests require relative tolerance $10^{-10}$ or absolute
$10^{-13}$, as appropriate for zero. V-028 will check the
finite algebra behind both tests.

## What a single river would need

Let $v_0$ be ordinary volume per count. Assume that a disturbance
passes between existing sites without transporting them, with one
terminal merger. At steady state a sphere of radius $r$ enclosing
a fraction $P(r)$ of the mergers has inward volume rate
$4\pi q(r)=v_0 J P(r)$ for $J$ launches per time. A core
sink or repeated contacts change the cumulative right hand
side. For transport by excited sites, use ordinary material flux
for ordinary tracers, as in the [two accounts](../u003/emission.md#where-is-the-inward-current).
Use a single steady velocity wherever the tracer rule is tested.

For a comoving tracer $\dot r=-u(r)$ and $u=q/r^2$. Thus

$$
g=-\ddot r=-u u',\qquad
k(r)=r^2 g=\frac{q(2q-rq')}{r^3}.
$$

The target is a constant $k=GM$. For a point mass at rest
and $u(\infty)=0$ the [inverse profile](../../docs/derivations.md#working-backward-from-gravity)
requires $q=\sqrt{2GM}\,r^{3/2}$. It needs **eight times the
inward volume per second at four times the radius**. Loss
per radial interval $4\pi q'$ must grow as $\sqrt r$.
Loss *per unit volume* falls as $r^{-3/2}$. Interchanging
these two densities reverses the conclusion.

With the [2022 CODATA central values](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)
of $G$ and $m_p$, a Newtonian extrapolation for one proton at
one metre asks for $u\simeq4.73\times10^{-19}$ m/s and
$4\pi q\simeq5.94\times10^{-18}$ m³/s. This is an inverse
calculation, not a proton gravity measurement. It cannot fix
$v_0$, $J$ or any underlying event frequency individually.

A finite budget of mergers per launch in expectation cannot
supply this volume rate out to arbitrarily large $r$. Outside
a finite cloud $q$ is constant and $g=2q^2/r^5$. Independent
identical emitters at the same location multiply both $q$
and $q'$ by the number of emitters. The result scales as
**the square of that number**, even for a deliberately
designed profile that gets the radial law right. With one
normalization for strengths 1 and $B\ge1$, the best possible
worst fractional error at one radius is at least
$(B-1)/(B+1)$. This assumes the target mass scales linearly
with strength. Changing emission when the sources are combined
would need an explanation.

## A sharp finite-range obstruction

An infinitely deep vacuum is unnecessary for a test. For a
nonnegative net core sink and nonincreasing nonnegative expected
loss $f$ per unit radius,

$$
q(r)=q(0)+\int_0^r f(x)\,dx,\qquad 0\le r q'(r)\le q(r).
$$

These inequalities hold for exponential survival with any
constant mean free path, any positive mixture of those paths,
a constant mean number of catalytic contacts per length, and
a saturated exterior. A site born at the core can give negative
$q(0)$. In that case check the inequalities themselves before
using the result. The proof below needs only those inequalities
on the tested interval and positive flow. Take $q$ continuously
differentiable there, or absolutely continuous with the bounds
and extrema understood almost everywhere.

On $[a,b]$ put $H=b/a$, $m=\inf k$, $M=\sup k$.
Then

$$
\boxed{\displaystyle \frac{M}{m}\ge \max(1,2H/3)} .
$$

**Proof.** Let $w=r u^2$. The two slope inequalities give
$w\le k\le 2w$. Also $r w=(q/r)^2$ is nonincreasing.
If $H\ge3/2$ take $t=2b/3$. The speed at $b$ is free,
subject only to $w(b)\ge m/2$. By integrating $g\ge m/r^2$,

$$
w(t)\ge\frac{t}{b}w(b)+2m(1-t/b)\ge m.
$$

Thus $a M\ge a w(a)\ge t w(t)\ge 2bm/3$. For shorter
intervals the trivial bound suffices. This argument never
chooses a boundary condition at infinity.

**Sharpness.** For the same $t$, set the minimum $k$ to one
by choice of units. Use the following intentionally constructed
squared flux, extending by its final constant value beyond $b$.

$$
q^2(r)=
\begin{cases}
t r^2 & 0\le r\le t,\\
r^3(2-r/t) & t\le r\le b.
\end{cases}
$$

The two branches and first derivatives agree. On the second,
$(q^2)'=2r^2(3t-2r)/t\ge0$ and
$(q^2)''=-12r(r-t)/t\le0$, so $q$ is concave there and
$q'(b)=0$. Hence the profile qualifies even as a cumulative
distribution of constant-volume losses after normalization.
Direct differentiation gives $k=t/r$ up to $t$ and $k=1$
afterward through $b$. The last factor of 1.5 in radius
can look exactly Newtonian. This fine-tuned profile is a test
of the bound, not an explanation for gravity.

If the same calibration must cover source strengths from 1
through $B$, the ratio of largest to smallest predicted
acceleration divided by its target is at least
$R=B\max(1,2H/3)$. To fit in $[1-e,1+e]$ requires
$e\ge (R-1)/(R+1)$. This is attained for the constructed
profile by rescaling to center the extreme predictions on one.
An experiment fixing the calibration at one point may do worse.

| Range of radius $H$ | Best possible worst error, one strength | Strengths 1 and 4 |
| ---: | ---: | ---: |
| 1.5 | 0% | 60.0% |
| 2 | 14.29% | 68.42% |
| 4 | 45.45% | 82.86% |
| 8 | 68.42% | 91.04% |
| 16 | 82.86% | 95.42% |

These are exact model bounds rounded for display. They are
independent of instrument sensitivity. The whole interval must
be probed to interpret a worst-case discrepancy.

## A test that uses only three speeds

Let $u,v,w$ now be speeds at $r,hr,h^2 r$ with $h>1$.
The first interval needs only nonincreasing $q/r$ and the
second only nondecreasing $q$. Thus $u\ge h v$ and
$v\le h^2 w$. Squaring and subtracting gives

$$
\frac{v^2-w^2}{u^2-v^2}\le \frac{h^2+1}{h^4}.
$$

The denominator is positive. A linear $q$ through $hr$,
then constant, achieves equality. An inverse-square
acceleration gives $1/h$ even with an arbitrary additive
constant in $u^2$. At $h=2$ the ceiling is $5/16$ versus
$1/2$. The test discriminates when $h^3>h^2+1$.

### Controls and ways out

- A delayed contact distribution $P=(r/R)^{3/2}$ truncated at
  $R$ gets the target exactly inside $R$ for one strength.
  Here $rq'=3q/2$. A singular terminal hazard is required at
  the cutoff for that precise law. The exterior and mass tests
  still fail.
- A core producing sites can give $q=r-0.49$ in scaled units
  over the tested radii. Its initial launch credit invalidates
  the first slope bound. This example violated the drop bound.
  A negative $q$ farther inside would mean outflow.
- Conserved number flux with density proportional to $r^{-3/2}$
  gives the desired speed at one strength. It sacrifices fixed
  volume per site and a homogeneous nonzero density at infinity.
- Finally, tracers whose velocity is given by position cannot
  be launched from the same point with two independent initial
  velocities. A physical mass or an orbit needs its own state
  of motion. Even a successful single fit would leave this open.

## Verification

The [executable](check_advection.py) recovered all four flux
controls including the mixture, the designed join and the
mass powers. The reserved rational sweep gave 1,976 piecewise
profiles with 32 exact saturations and no violations. The
increasing and launch-credit controls violated the bound as
predicted. The piecewise enumeration fixes losses per radial
length, not conditional hazards. [Lean](../../verification/Universe/Radial.lean)
checks four finite rational implications. [SymPy](../../verification/checks.py)
checks differentiation and the extremizer's factors. The
continuum reduction and sharpness argument above are written
proofs. No seeds or stored data are needed.

~~~sh
python3 experiments/u004/check_advection.py small
python3 experiments/u004/check_advection.py reserve
.venv/bin/python tools/verify.py
~~~
