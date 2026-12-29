# U-006a.02 · Does one static exterior pass the weak-field comparisons?

[Common units](../u005/shell_units.md) · [Particle dynamics](../u005/echo_motion.md) · [Grid orbits](grid_orbits.md)

## Protocol before comparison

Use the continuum limit of the supplied three-dimensional
weak branch. Keep the one measured weak strength
$\mu$ fixed. Put $w=\mu/(r c^2)$ in the isotropic radial
coordinate and use $A=e^{-U},B=e^{gU}$ with the field action
from U-005c.01. For each slope derive the static *vacuum*
solution and use the selected matter action. Do not
assume the potential remains $U=w$ at other slopes.
Prescribe a compact, spherical, nonrotating source in
the preferred frame. Neglect other bodies and self forces.

1. Derive slow release, redshift, ray bending, propagation
   time and periapsis shift at their first nontrivial orders.
   Use conserved energy and angular momentum, and state
   which distances and times enter the measurements.
   Predict the harmonic exterior branch $g=1$ should match
   the usual first post-Newtonian tests for a static center.
   Check fixed rulers ($g=0$), fixed propagation speed
   ($g=-1$) and the choice of an unchanged field response.
2. Compare the two dimensionless metric coefficients with
   solar conjunction and Mercury ranging estimates. Use
   the same calibrated $\mu$ for all probes. A comparison
   of coefficients is not a refit of spacecraft data.
   Check that the tests do not count a shared prior as
   an independent confirmation.
3. Derive an invariant higher-order comparison against
   the exterior Schwarzschild solution. Choose the same
   asymptotic impact parameter for rays and use orbital
   rotation per radial period at fixed observable
   frequency for small eccentricity. Avoid matching
   coordinate radii without a measurable prescription.
   Report which terms are degenerate, which distinguish
   the models and where approximations lose accuracy.
4. Use exact symbolic expansions and reserve numerical
   integration of the full equations under separate
   protocols for rays and massive trajectories. Include
   competing branches and a physical scale in each test.
   Mark any benchmark that the static sector cannot
   decide, including moving masses and radiation.

## One source normalization for the static exterior

Use $r_g=\mu/c^2$ (half the Schwarzschild radius of
a mass with $\mu=GM$), $w=r_g/r$ and take the zero
of the potential at infinity. In a general static
scalar family the mapping between the energy of the
whole central body and $\mu$ still needs a separate
binding calculation. In this comparison, $\mu$ is
the far-field parameter inferred from slow motion
once. Keep that same parameter for every observable.

In vacuum the [static equation](../u004/local_budget.md)
is $K_s\Delta U+K_s'|\nabla U|^2/2=0$ with
$K_s=e^{(g-1)U}$. Thus

$$
\Delta W=0,\qquad W=\int_0^U \sqrt{K_s(u)}\,du .
$$

Outside a spherical source this fixes $W=w$, since
$W'(0)=1$. On the connected exterior containing
infinity, put $\lambda_g=(g-1)/2$. Then

$$
U=\frac{\log(1+\lambda_g w)}{\lambda_g}
\quad(\lambda_g\ne0),\qquad U=w\quad(g=1).
$$

A constant shift of the dimensionful memory and a
linear static field remain assumptions tested in the
[unit derivation](../u005/shell_units.md). The physical
intervals of the matter action have metric coefficients
$-A^2,B^2,B^2,B^2$ in these coordinates,
$A=e^{-U}, B=e^{gU}$. At rest the acceleration in
external coordinates is $c^2(A/B)^2\nabla U$, giving
$-\mu\hat r/r^2$ in the weak limit. The frequency ratio
between two supported identical clocks is $A_1/A_2$
when referred to the same conserved field frequency.
This is a comparison between places, with no absolute
time read from a simulation update.

Use the usual static isotropic weak-field notation

$$
A^2=1-2w+2\beta w^2+O(w^3),\qquad
B^2=1+2\gamma w+O(w^2).
$$

The conditional prediction is

$$
\beta=(g+3)/4,\qquad\gamma=g .
$$

The static comparison spacetime from general relativity
is [Schwarzschild in isotropic coordinates](https://arxiv.org/pdf/1805.03781#page=4)
with $A=(1-w/2)/(1+w/2)$ and $B=(1+w/2)^2$.
It shares $\beta=\gamma=1$ with the reciprocal case.
An unchanged vacuum response with **both** quadratic
coefficients fixed would require $A=B=1$ under the
common-unit premise, inconsistent with the weak release.
If one independently holds the scalar speed fixed while
choosing matter factors, separate matter and field
cones have been introduced.

## Rays

For a massless limit of the same particle action the
Hamiltonian is $c|\mathbf p|/n$ with $n=B/A$.
For a high-frequency wave of the scalar the speed
$c\sqrt{K_s/K_t}=c/n$ agrees. This does not supply
the two polarization states of electromagnetic light.

At first order the travel-time correction between
specified coordinate endpoints is the integral of
$(n-1)/c$ along their straight vacuum path. The change
of path does not contribute at this order since the
straight line extremizes length. Let the distances to
the central source be $r_1,r_2$ and the straight endpoint
separation be $D$. For a segment not crossing the source,

$$
\Delta t=(1+g)\frac{\mu}{c^3}
 \log\frac{r_1+r_2+D}{r_1+r_2-D}+O(r_g^2).
$$

The remainder is at fixed endpoint geometry with the
necessary distance and time factors understood. A
two-way measurement uses both legs and the observer's
clock. The Cassini comparison uses the coefficient of the
changing delay, not a direct observation of a coordinate
light speed.

### Bending at specified impact parameter

For conserved energy $E$ and angular momentum $J$ use
the **asymptotic** impact parameter $b=Jc/E$, $x=r_g/b$
and $y=b/r$. Hamilton's equations give

$$
\left(\frac{dy}{d\varphi}\right)^2=n(xy)^2-y^2.
$$

On the outer branch let $u=y/n(xy)$ run from zero to
one. With $u=\sin\theta$ the bending angle is

$$
\alpha=2\int_0^{\pi/2}
 \left[\frac{1}{1-w\partial_w\log n}-1\right]\,d\theta,
\qquad w=x\sin\theta\,n(w) .
$$

This subtracts the straight path within the integral.
Write $n=1+n_1 w+n_2 w^2+n_3 w^3+\cdots$.
Substitute repeatedly for $w$ and integrate powers
of the sine. The first terms are

$$
\alpha=2n_1 x+\frac{\pi}{2}(n_1^2+2n_2)x^2
+\frac43(n_1^3+6n_1 n_2+3n_3)x^3+O(x^4).
$$

Here $n_1=1+g$ for the common-unit family.
The reciprocal and Schwarzschild alternatives give

| Branch | $x$ | $x^2$ | $x^3$ | Critical $b/r_g$ |
| --- | ---: | ---: | ---: | ---: |
| Reciprocal | 4 | $4\pi$ | 48 | $2e$ |
| Schwarzschild | 4 | $15\pi/4$ | $128/3$ | $3\sqrt 3$ |

The Schwarzschild coefficients agree with
[Keeton and Petters](https://arxiv.org/pdf/gr-qc/0601053#page=3).
Critical impact parameters follow by minimizing
$n(w)/w$ on each outer continuation. Strong-field
predictions are conditional on the exterior extending
there without obstruction by a material surface.

**All common scattering impacts.** The logarithmic
slope for Schwarzschild is $(8-2w)/(4-w^2)$, less
than two for $0<w<1$. Thus $n_{\rm Sch}<e^{2w}$
there. For $b>2e\,r_g$, the reciprocal outer solution
of $w=x\sin\theta\,n(w)$ has $0<w\le1/2$ away from
the zero endpoint. At the same $x,\theta$ the
Schwarzschild root is smaller, by monotonicity of
$w/n(w)$ up to the first extremum. Its $w\partial_w\log n$
is smaller as well. The integrand comparison is strict.
The reciprocal case bends more for **every** shared
impact reaching an outer turning point and returning
to infinity, with the stated exterior assumptions.

## Orbits

For a test mass $m$ let $\epsilon=E/(mc^2)$,
$\ell=J/(mc r_g)$. Conservation in the same Hamiltonian
gives the planar first integral

$$
(w_\varphi)^2+w^2=\frac{\epsilon^2 n(w)^2-B(w)^2}{\ell^2}.
$$

It follows by using $dw/d\varphi=-p_r/(mc\ell)$.
Its weak derivative gives the orbit equation with a
constant force term and a term proportional to $w$.
In a weak bound orbit $\epsilon^2=1+O(1/\ell^2)$.
The coefficient of $w^2$ in $n^2-B^2$ is
$2(2+2\gamma-\beta)$. This shifts the squared radial
frequency in angle from one to
$1-2(2+2\gamma-\beta)/\ell^2$ to leading order.
The pericenter advance per radial period is therefore

$$
\Delta\varphi=\frac{2\pi(2+2\gamma-\beta)}{\ell^2}
 +O(\ell^{-4}).
$$

Here $\ell^{-2}=r_g/[a(1-e^2)]$ at leading order
for Newtonian semimajor axis $a$ and eccentricity $e$.

### A frequency comparison with no matching of radial coordinates

Let $\Omega$ be the circular angular frequency measured
in distant time, $\Omega_r$ the small radial frequency
and $X=(\mu\Omega/c^3)^{2/3}$. For the reciprocal branch,
impose zero radial motion and zero radial derivative of
its squared right hand side minus $w^2$. This yields

$$
\ell^2=\frac{e^{2w}}{w(1-2w)},\qquad
\epsilon^2=e^{-2w}\frac{1-w}{1-2w},\qquad
X=w\left(\frac{e^{-4w}}{1-w}\right)^{1/3}.
$$

Linearizing the angle equation about the circle gives

$$
\nu^2=\left(\frac{\Omega_r}{\Omega}\right)^2=
 1-\frac{\epsilon^2(n^2)''-(B^2)''}{2\ell^2}
 =1-6w+4w^2 .
$$

Primes here differentiate in $w$. The outer stable
branch has $0<w<(3-\sqrt5)/4$. At the same observed
$\Omega$, the [Schwarzschild test-mass value](https://arxiv.org/pdf/1008.0935#page=5)
is $1-6X$. Expanding $w=X+X^2+4X^3/3+O(X^4)$, the
number $1/\nu$ of azimuthal rotations per radial period
near circularity is

| Branch | Constant | $X$ | $X^2$ | $X^3$ |
| --- | ---: | ---: | ---: | ---: |
| Reciprocal | 1 | 3 | $29/2$ | $153/2$ |
| Schwarzschild | 1 | 3 | $27/2$ | $135/2$ |

The sign also holds over the common stable outer
branch. Since $w<1/5$, the derivative of
$\log[e^{-4w}/((1-w)(1-2w/3)^3)]$ is
$-4+1/(1-w)+2/(1-2w/3)<0$.
Thus $X<w(1-2w/3)$, so $1-6X>1-6w+4w^2$.
The reciprocal near-circular orbit advances more at
fixed frequency. This statement concerns test masses
and small eccentricity.

## Weak observations and controls

| Ruler exponent $g$ | $\gamma$ | $\beta$ | First-order bending and delay relative to GR | Leading advance relative to GR |
| ---: | ---: | ---: | ---: | ---: |
| −1 | −1 | 1/2 | 0 | −1/6 |
| 0 | 0 | 3/4 | 1/2 | 5/12 |
| 1 | 1 | 1 | 1 | 1 |

The [Cassini radio experiment](https://doi.org/10.1038/nature01997)
reported $\gamma-1=(2.1\pm2.3)\times10^{-5}$.
The [MESSENGER ranging estimate](https://doi.org/10.3847/1538-3881/aa5be2)
gave $\beta-1=(-2.7\pm3.9)\times10^{-5}$ using the
Cassini $\gamma$ estimate to separate effects including
the solar quadrupole. These are correlated benchmarks.
The reciprocal branch is within both quoted uncertainties.
The conformal and fixed-ruler controls are far outside.
Failure of the linear lapse control $A=1-w$ is different.
It has the same redshift slope but gives $\beta=1/2$,
even using $B=1+w$ so the ray slope agrees.

The comparison does not convert a static metric into
a verified post-Newtonian theory of moving matter.
Preferred frames, mass currents and radiation have
separate tests. Reproducing two leading coefficients
also does not establish equality at smaller distances.

## Checks

[Symbolic expansions and Hessian test](check_exterior.py)

~~~sh
.venv/bin/python experiments/u006/check_exterior.py
~~~

The first symbolic check returned an undefined quotient
at the removable $g=1$ limit. Cancelling the common
factors before substitution gave the same coefficients
as the separately defined reciprocal branch. All three
slope controls, two critical impact parameters and the
bending series passed. An independent radial calculation
used the Hessian of the squared Hamiltonian at fixed
angular momentum. It recovered both rotation series
and the invariant difference $X^2+9X^3+O(X^4)$.

**Decision.** The static scalar survives these leading
comparisons. It predicts definite larger bending and
near-circular advance beyond the first correction for
the reciprocal choice. Test the [ray trajectories and
delay](../u007/rays.md) and [massive trajectories](apsides.md)
directly before assigning sizes to the differences.
