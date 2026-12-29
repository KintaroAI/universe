# U-002c.05 · Can a moving chiral charge stay dark?

[Moment fits](moments.md) · [Free line](crossings.md)

## Protocol before the radiation calculation

Use the actual fitted circle and ellipse and the control
circle $s=0.2$. No further tuning. Compare a stationary
null circle. Add the ordinary vacuum Maxwell equations
with outgoing boundary conditions, no incoming radiation
or other charged current. Use the periodic free line to
evaluate its leading radiation. Ignore electromagnetic
forces on the line when calculating this first correction.
Check far-zone power, which does not require evaluating
a singular field on the line. A literal zero-width charged
line would additionally need a self-energy prescription.

A perpetually repeating isolated finite-energy object
cannot sustain positive cycle-averaged outgoing power
with no source of work. Test this requirement under the
classical identification. This is separate from radiation
by a quantum system in a stationary state.

1. Compare the product form of the angular Fourier
   coefficients with [Babichev and Dokuchaev](https://arxiv.org/pdf/astro-ph/0209329#page=12).
   Derive the normalization for an elementary charge
   in SI units independently. Check the usual slow
   dipole limit as a normalization control.
2. For the analytic test allow arbitrary regular closed
   paths for the chiral solution in its zero-momentum
   frame. Take a nonzero mean magnetic moment. Test
   whether zero radiation enforces a stationary second
   path. Start with a simple generating curve. Try
   repeated covers, intersections and signed charge as
   challenges. Distinguish failure of a single harmonic
   test from absence of **all** harmonics. Explain
   which step depends on thin curves in three dimensions.
3. Compute the first four harmonics. Validate with
   unfactored world-sheet integration at selected
   directions and independent circular Bessel expressions.
   Use an analytic limit for the stationary control.
   Calculate radiated energy per period relative to the
   input rest energy. A positive partial sum is a lower
   bound on power for the unperturbed current. Avoid
   extrapolating a decay time at fixed amplitude.
4. For the angular integrals use product quadrature
   with 80 samples on each curve, 16 Gauss–Legendre polar
   cosines and 32 azimuths, then double each order.
   Require the first-four sum of each radiating case to
   agree to $10^{-6}$ fractionally. At 160 curve samples
   compare modes 1 and 3 with a two-dimensional integral
   over physical time and energy coordinate at directions
   $(1,2,2)/3,(0,1,0),(0,0,1)$.
   Require vector errors below $10^{-8}$ in units of
   $Q_e c$. Use 256 time and 256 spatial samples in
   the unfactored method. Check a double cover of the
   first circle. Expect it to suppress the first
   harmonic and retain higher radiation. Require the
   stationary control below $10^{-18}$ per period at
   both resolutions. Record numerical failures even
   if an analytic result is available.

## Factorization and normalization

Use $u=\sigma-ct$, $v=\sigma+ct$, $X=(C(u)+D(v))/2$.
Assume closed paths, period $L$ in the energy coordinate,
$|C'|=1$ and $|D'|\le1$. The charge has weight
$w(v)=L\rho(v)$ of mean one. Its velocity is $-c C'(u)$
at fixed $v$. The Eulerian current is the transported
charge measure times this velocity. This satisfies
charge conservation because each label $v$ follows a
continuous path with constant charge weight.

Put $P=L/(2c)$, $\omega_m=2\pi m/P$,
$q_m=2\pi m/L$ and let $\hat n$ be a viewing direction.
Define the dimensionless outgoing amplitude

$$
f_m=\frac{1}{Q_e c P}\int_0^P dt\int d^3x\,
  j(t,x)\exp[i\omega_m(t-\hat n\cdot x/c)] .
$$

The integration over $t,\sigma$ covers the $u,v$ product
once. This gives two independent integrals,

$$
f_m=-\left(\frac1L\int_0^L C'(u)
            e^{-iq_m(u+\hat n\cdot C(u))}du\right)
     \left(\frac1L\int_0^L w(v)
            e^{iq_m(v-\hat n\cdot D(v))}dv\right).
$$

This is the separation in
[Babichev and Dokuchaev, equations 51–52](https://arxiv.org/pdf/astro-ph/0209329#page=12)
with normalization by total charge. See their
[power calculation](https://arxiv.org/pdf/astro-ph/0209329#page=11)
and [oscillation damping analysis](https://doi.org/10.1103/PhysRevD.66.025007).
We use the retarded vector potential in SI units. The
outgoing transverse electric coefficient at distance $R$
has magnitude $\omega_m\mu_0 Q_e c |f_{m,\perp}|/(4\pi R)$.
Multiply its square by $2R^2/(\mu_0 c)$ for power per
solid angle. The factor two includes the negative-frequency
partner of a real field. For $Q_e=e$, $m>0$ this yields

$$
\frac{P\,\mathcal P_m}{M c^2}=
 \frac{4\pi\alpha m^2}{L/\lambda}
   \int_{S^2}|f_{m,\perp}|^2\,d\Omega .
$$

Here $\lambda=\hbar/(Mc)$ and
[$\alpha=0.0072973525643$](https://physics.nist.gov/cuu/Constants/Table/allascii.txt).
Use $P\,\mathcal P_m$ only for the work required per
cycle **of the prescribed motion**. The free solution
does not include the source of this work.

### Circular control

For $C$ a circle of radius $L/(2\pi)$ and $D=sC$,
set $h=\sin\theta$ for angle to the axis and $w=1$.
The scalar integral has magnitude $|J_m(m s h)|$
by the Fourier expansion of a plane wave around a
circle. The transverse part of the first integral
has squared norm

$$
[J'_m(mh)]^2+\cot^2\theta\,J_m(mh)^2 .
$$

One component follows by differentiating the integral
with respect to its argument. For the other, integrate
the phase derivative over one period, use $C'_z=0$
and project orthogonally to $\hat n$. This gives a
one-dimensional power quadrature independent of
the direct phase calculation.

## A zero-power test for one sign of charge

**Claim.** Take a continuously differentiable regular
closed first path, or a finite piecewise regular path
with finite preimages at each point. Allow repeated
covers. Let the second path be Lipschitz. Assume
nonnegative bounded charge density $w$ with full
support and nonzero mean magnetic moment. A zero-power
outgoing Maxwell solution for this prescribed current
requires **constant $D$**. It then has magnetic factor
two. This claim is conditional on the chiral solution,
the line current and lack of any other interfering field.

### Two facts about sources on curves

Let $\nu$ be a finite complex scalar measure supported on
a compact Lipschitz path in three-dimensional space.
If its spatial Fourier transform vanishes on the whole
sphere of a nonzero wave number, then $\nu=0$.
Convolve with the outgoing Helmholtz Green function
$e^{ikr}/(4\pi r)$. The far field is proportional to
that transform. The [exterior uniqueness lemma of Rellich](https://publications.mfo.de/bitstream/handle/mfo/1323/OWP2017_24.pdf?isAllowed=y&sequence=1#page=5)
gives zero outside a large ball. The convolution is
analytic away from the curve, whose complement is
connected. For instance, two points off the curve can
be joined through an intermediate point avoiding the
cones of rays from them through the curve. Each cone
has three-dimensional measure zero, by covering it
with countably many Lipschitz images of bounded
two-dimensional sets. Thus the field vanishes off
the curve. It is locally integrable since $1/r$ is,
and the curve has zero volume. It vanishes also as
a distribution. Applying the Helmholtz operator
gives $\nu=0$.

For a vector measure $\mu$ on a curve it is enough
that the **transverse projection** of its transform
vanishes on the sphere. Apply the same exterior argument
to the curl of the convolution. First derivatives of the
kernel are still locally integrable, behaving at worst as
$1/r^2$. Hence $\nabla\times\mu=0$ distributionally.
For completeness let $G=-1/(4\pi r)$, so $\Delta G=\delta$.
Then $\psi=\nabla\cdot(G*\mu)$ is locally integrable and

$$
\nabla\psi=\Delta(G*\mu)+\nabla\times\nabla\times(G*\mu)=\mu .
$$

It is constant off the curve and tends to zero at infinity,
so it is zero as a distribution. This proves the vector
claim. The connected complement and integrability steps
are specific restrictions on the support. Extended
nonradiating currents cannot be ruled out this way.

### All harmonics together constrain the geometry

Introduce measures

$$
\mu_m=\frac1L\int_0^L C'(u)e^{-iq_m u}\delta_{C(u)}\,du,\qquad
\nu_m=\frac1L\int_0^L w(v)e^{iq_m v}\delta_{D(v)}\,dv .
$$

Zero total power requires every harmonic separately to
have zero transverse amplitude in all directions, since
each term is nonnegative and continuous. The two factors
are real analytic on the direction sphere. If the first
transverse factor has a nonzero component somewhere,
the second vanishes on an open patch and thus everywhere.
Otherwise the first transverse factor vanishes everywhere.
The curve arguments therefore give
$\mu_m\otimes\nu_m=0$ for every $m\ne0$,
including negative indices by conjugation.

Consider the correlation at a relative shift $h$,

$$
B(h)=\frac1L\int_0^L C'(u)w(u+h)
           \delta_{(C(u),D(u+h))}\,du .
$$

Its Fourier coefficients in $h$ with positive phase
convention are exactly $\mu_m\otimes\nu_m$.
Against any continuous test function it is continuous
in $h$, using continuity of translation in the integral
norm for $w$. Uniqueness of the Fourier series implies
$B(h)=\mu_0\otimes\nu_0$ for every $h$.
At $h=0$ the support of the left side is contained in
the image of $u\mapsto(C(u),D(u))$.
The support on the right is the product of the two
supports. Nonzero magnetic moment implies $\mu_0\ne0$
by the [area formula](moments.md). Pick a point $x$
in its support. The left side can have only finitely
many second coordinates above $x$, since there are
only finitely many $u$ with $C(u)=x$.
The second support is the full image of $D$ by positivity
and full support of the charge. A connected finite image
is a point. This proves the claim. In particular, removing
one or several radiating harmonics by a repeated cover
does not avoid the full restriction.

**Where opposite signs matter.** For a simple first
curve, $\mu_m$ is nonzero for every $m$ by testing a
short segment. Thus all nonconstant $\nu_m$ vanish,
forcing $w(v)\delta_{D(v)}$ to be constant almost
everywhere, even with signed charge. But a repeated path
with signed charge need not have the image of $D$ as the
support of $\nu_0$. Test whether exact cancellation can
exploit this [exception](opposite_streams.md).

## Numerical checks

[Angular and direct calculations](loop_light.py)

~~~sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u002/loop_light.py
~~~

At low speed use a sinusoidal displacement with maximum
speed $0.001c$. The current coefficient in the dipole
limit is half the maximum speed times the charge.
Integration of $1-(\hat n\cdot \hat x)^2$ gives $8\pi/3$,
recovering the mean power $e^2 v_{\max}^2\omega^2/(12\pi\epsilon_0 c^3)$.
Including the exact retardation phase changed this
control by $5.0\times10^{-8}$ fractionally.

| Current | Energy fraction in mode 1 | In modes 1–4 | Relative change on refinement |
| --- | ---: | ---: | ---: |
| Stationary null circle | <1e−30 | <1e−30 | Absolute change <1e−30 |
| Circle $s=0.2$ | 0.0001010 | 0.0001064 | 1.87e−15 |
| Magnetic fit, circle | 0.0005436 | 0.0013063 | 2.89e−11 |
| Magnetic and radius fit, ellipse | 0.0004406 | 0.0011749 | 5.50e−9 |

The circular Bessel angular integrals agreed within
$1.4\times10^{-16}$ absolutely. World-sheet integration
over physical time and energy coordinate, including
numerical inversion of arclength, recovered the complex
vectors to within $1.5\times10^{-15}$ in charge-speed
units. Repeating the first circle twice while using a
single $s=0.2$ second path gave angular integrals below
$5\times10^{-35}$ at modes 1 and 3, but 0.000401 and
$3.50\times10^{-7}$ at modes 2 and 4.

**Decision.** A prescribed one-sign current fitted to
both static measurements radiates at least **0.117% of
the assigned rest energy per period** at leading order
in the first four harmonics of this model. A time-dependent
second path cannot avoid the loss under the assumptions
above. This rejects a classical perpetually repeating
charged source of this kind. It does not describe radiation
from a real proton. Check signed coincident streams and
the scalar field cost separately.
