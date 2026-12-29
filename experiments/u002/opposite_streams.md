# U-002c.06 · Can opposite currents conceal a moving charge?

[One-sign restriction](loop_light.md) · [Time-averaged fits](moments.md)

## Protocol before the counterexample test

Relax full coverage by one sign of charge. Allow repeated
covers of a thin curve, discontinuities of the current
at finitely many traveling corners and distinct strands
at the same spatial position. Keep the same local action
and the same identification with the conserved phase
current. Require finite total charge and a continuous
phase modulo a whole winding. Do not identify coincident
pieces as one strand of graph.

1. Try one, three and five covers. Pair two moving
   pieces with identical position and velocity and
   opposite phase gradients. Retain at least one
   stationary occupied curve carrying net charge.
   Seek a solution with stationary electric current,
   nonzero magnetic moment, magnetic factor greater
   than two and center of charge coincident with the
   center of energy. Check if the three-cover example
   has an electric dipole about the energy center.
2. Test the electromagnetic field by cancellation at
   fixed time. Test how exact the overlap must be.
   Attempt a magnetic and rms charge fit with the same
   number of continuous shape and speed parameters as
   before. Keep the count of discrete choices explicit.
3. Check the original scalar source including **all**
   strands. Opposite electric signs can cancel the
   electric current but all mechanical energies and
   scalar strengths remain positive. In the small-field
   limit require zero outgoing scalar radiation for
   an exactly periodic isolated emitter with no drive.
   Include finite travel time across the source. Test
   at a minimum the first nontrivial radiative harmonic
   of any electrically quiet fit.
4. Preserve this case as a diagnostic of the assumptions,
   including whether every location with matter really
   acts as an electric source. It has a prescribed
   topology, scales, motion and a linearized field. No
   assertion of actual formation from the unmarked graph.

## An explicit exception

In the [free solution](crossings.md), take the first path
$C$ to be a unit-speed, centered, simple planar oval repeated
$r$ times in parameter length $L$. Let $p=L/r$ be the
length of one cover, $C_0=C(0)$ and take $0<s<1$.
Build $D$ one interval of length $p$ at a time using
coefficients $d_j$,

$$
D(v)=d_j[C(v)-C_0],\qquad b(v)=d_j C'(v).
$$

Use $z=2\sqrt{K/\mathcal T}\,F'$ in the three cases below.
Here $h=\sqrt{1-s^2}$.

| Covers | Sequence $d_j$ | Sequence $z_j$ |
| ---: | --- | --- |
| 1 | $0$ | $1$ |
| 3 | $s,s,0$ | $h,-h,1$ |
| 5 | $s,s,-s,-s,0$ | $h,-h,h,-h,1$ |

The second path is continuous. The characteristic
derivatives have jumps at prescribed positions. Each
segment satisfies $z^2+|b|^2=1$ and $|b|<1$. These
are piecewise solutions of the free equations because
the embedding equation has a mixed $u,v$ derivative and
the phase is a continuous function of $v$ alone.
No derivative of a jump appears in the crossing
direction. Each choice has $\int z\,dv=p$.
For nonzero winding choose
$K=\mathcal T p^2/(16\pi^2 n^2)$. This keeps the
angle continuous modulo complete turns. Bending energy
or allowed junctions could change this construction.

The normalized electric weight is $w=r z$. At any
fixed physical time the $v$ labels separated by $p$
have the same $C(u)$ and $C'(u)$. The two occurrences
of a given nonzero $d_j$ also have the same $D$.
Their positions and velocities coincide, while the
electric weights sum to zero. This cancels **both
charge and current pointwise**. The last interval
alone remains visible. It sweeps one complete first
curve with constant line charge density on $C/2$, with
constant-speed circulation. These ideal charge and
current measures are stationary. They have no outgoing
Maxwell harmonics. Removing one moving member or
altering its path while preserving the other member
will generally spoil the cancellation.

With only three covers the mean position of $D$ is
$-2s C_0/3$. The charge center lies at $s C_0/3$
relative to the energy center. This exposes an electric
dipole of an oriented classical source. The five-cover
example has both centers at zero. It uses two precisely
coincident pairs of oppositely charged streams, two
mirrored excursions and an unpaired sector. There is
no protection of those coincidences in the given matter
model. Such overlaps would be particularly questionable
if ordinary self-contact could destroy the line.

### The apparent magnetic anomaly

In the multi-cover cases
$I_D=(r-1)s^2 I_C/r$. The magnetic moment is that
of the stationary charge on the last cover. The
mechanical momentum includes every cover. Thus

$$
g_m=\frac{2}{1-(r-1)s^2/r},\qquad
\frac{R_{\rm rms}}{\lambda}=
 \frac{g_m}2\frac{\sqrt{\overline{|C|^2}}}{|I_C|},
$$

where the rms radius is taken about the charge center.
Keep $S=\hbar/2$ and $M=m_p$ as before. For a prescribed
$g_m$, $L/\lambda=g_m/(|I_C|/L)$.
Both $r=3$ and $r=5$ admit a speed to match $g_p$.
A circle gives $R_{\rm rms}/\lambda=g_p/2$. Try one
more elliptic shape fit to the ratio from
[the actual proton comparison](moments.md).

## A separate test using the gravitational source

The weak reciprocal scalar has source per parameter length
$\mathcal T(1-C'\cdot D')$. Opposite signs of $z$ have no
effect on this density. A free outgoing solution of the
linear field equation has a far harmonic
$G E\,g_j/(c^4 R)$ at positive mode $j$ of the full
period $P=L/(2c)$. Put $q=2\pi j/L$ and set

$$
g_j(\hat n)=\frac{1}{L^2}\int\!\!\int
 (1-C'\cdot D') e^{-iq(u+\hat n\cdot C)}
                   e^{iq(v-\hat n\cdot D)}\,du\,dv .
$$

This follows by evaluating the retarded potential at
$t-R/c+\hat n\cdot X/c$. It includes motion of the
source during light crossing. The scalar energy flux
from [the action](../u004/local_budget.md) at large $R$
is $c^3 U_t^2/(4\pi G)$. With $E=M c^2$ the emitted
energy of the positive and negative frequency pair
relative to the mechanical energy per period is

$$
\frac{P\mathcal P_j}{E}
 =4\pi\frac{GM}{L c^2} j^2
   \int |g_j|^2\,d\Omega .
$$

The physical repetition time for a repeated $C$ is at
most $P/r$, since shifting $t$ by $P/r$ at fixed $v$
brings back the same first path. Divide this expression
by $r$ for a time $P/r$. A physical conversion here
assumes a direct local scalar coupling to the line.
A cloud of delayed, displaced marks could have a
different form factor. It would need the
[moving-source tests](../u004/moving.md) again.

### Why a plane is especially restrictive

A compact periodic scalar source supported on a fixed
plane, with no thickness, cannot have a nonzero time
harmonic invisible from all directions in three-dimensional
space. For any given nonzero frequency, the spatial
Fourier transform of the harmonic measure on the plane
is real analytic in its **two** wave numbers. Projections
of the radiation sphere fill a disk in that plane.
If the outgoing power vanishes, this transform vanishes
on the whole disk, hence everywhere. Uniqueness of the
Fourier transform gives zero harmonic. Repeating for all
frequencies requires a stationary source measure. This
argument also applies to a planar electric current in
the plane, since the transverse projection is injective
on plane vectors at directions with nonzero normal component.

For the mechanical source, assume the two planar paths
are piecewise smooth and $|b|<1$. Every part of the
line contributes positively, so the support of the
instantaneous scalar source is the whole spatial curve
at each time. As time varies over a full period the
union of these images is the set of all
$(C(u)+D(v))/2$. If two tangents $C'(u),D'(v)$ are
nonparallel at smooth points, this set contains a
planar open patch by the inverse function theorem.
No single instantaneous Lipschitz curve can contain
that patch. The measure is continuous in time when
tested against smooth functions, including at the
moving corners, so stationarity almost everywhere
would imply stationarity at every time. Thus a planar
line of nonzero first area and nonconstant $D$ in
this class **must radiate** in the linear scalar test.
The exception from opposite electric charges does not
remove this source. This argument concerns prescribed
thin planar motion. It does not prove the same assertion
for arbitrary three-dimensional motions, strong self
fields or other gravitational equations.

## Numerical checks frozen before the fits

Use one, three and five covers of a circle for controls.
Fit the three- and five-cover speeds to the same magnetic
factor and the elliptical ratio in $[0.1,1]$ to the
charge radius. Require positive $s<1$ and relative errors
below $10^{-8}$ in both fitted numbers by independent
integration of mechanical spin and electric current.
Compare centroids and charge at 13 equally spaced times.
At fixed time shuffle only one of a coincident pair by
a constant cyclic shift of one part in 32 of the perimeter
in its second path, keeping its endpoints at zero.
This still satisfies the speed and phase constraints.
Check the impact on the outgoing electric amplitude.

Use angular quadrature and arc integration at orders
16, 32 and 64 in polar cosine with twice as many azimuths
and 8 times as many angular nodes per full oval.
Check the first allowed scalar mode $j=r$, the forbidden
$j=1$ at $r>1$, and the electromagnetic signal at the
same modes. Require an integral below $10^{-18}$ in
each dark case, above $10^{-10}$ for at least one scalar
harmonic of each moving fit and an electric signal
above $10^{-10}$ in the altered case. Require relative
change below $10^{-6}$ for the bright integral on the
last refinement. Check complex scalar coefficients
with a direct time and parameter integral for $r=5$
and directions $(1,0,0),(1,2,2)/3,(0,0,1)$ to $10^{-7}$.
Integrate separately over each segment in $v$ so
discontinuous densities at the prescribed seams do
not set the quadrature error.

## Results

[Current, moment and angular integrations](opposite_streams.py)

~~~sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u002/opposite_streams.py
~~~

The fixed-time calculation integrated over $v$ at
1,024 points per cover and 13 different times. Both
magnetic fits require $\eta=0.3342844$ to also match
the charge radius. With circles the magnetic factor
was correct but the radius was only $2.79285\lambda$.
The fitted oval has $p=52.8279\lambda$ and the spin
and radius comparisons passed.

| Covers | Fitted $s$ | Charge to energy center separation in $\lambda$ | Scalar integral at $j=r$ | Electric integral with displaced member |
| ---: | ---: | ---: | ---: | ---: |
| 1, stationary circle | 0 | 0 | <2e−32 | — |
| 3, fitted oval | 0.981282 | 3.8770 | 1.21043 | 0.0004463 |
| 5, fitted oval | 0.895784 | <3e−15 | 0.62833 | 0.0019518 |

The integrals are of the squared dimensionless far
amplitudes over solid angle. All original electric
signals were below $10^{-18}$ at the tested frequencies.
The three-cover case fails the common-center condition.
The five-cover case has no such dipole offset and
has the same mass, spin projection, net charge, moment
and rms radius as the target by preparation. The tests
with shifted members show sensitivity to overlap.
The radiating integrals passed the last refinement check.
At the three chosen directions the direct scalar
amplitudes agreed within $1.34\times10^{-16}$. Their
absolute values were 0.35846, 0.13587 and below
$10^{-15}$. A single direction can miss radiation.

### A small fractional cost per very short cycle

For a scale comparison only use
[CODATA 2022](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)
$G=6.67430\times10^{-11}$ SI, $m_p=1.67262192595\times10^{-27}$
kg and $c=299792458$ m/s. The five-cover case has
$p/(2c)=1.8530\times10^{-23}$ s. Its first allowed
scalar harmonic alone radiates $8.83\times10^{-40}$
of the assigned mass energy per short turn, or
**4.28 W per kilogram** of such emitters at the initial
rate if powers add. Replacing the lost energy would
require a source. Letting mechanical mass alone pay
would initially cost $1.50\times10^{-9}$ of it per
Julian year. This is an instantaneous rate estimate,
without a model for the secular evolution of $s$,
winding or shape.

Two conditional comparisons indicate the sensitivity
needed before pursuing such a source.

- If the electron mass and other clock sensitivities
  stay unchanged, and protons inside clocks undergo
  the same relative loss, the rate is far above
  [the reported clock comparison](https://pubmed.ncbi.nlm.nih.gov/33480794/)
  for the proton-to-electron mass ratio,
  $(-8\pm36)\times10^{-18}$ per year. The inferred drift
  from the first harmonic is about 13 million times the
  magnitude of the central value plus three reported
  uncertainties. Our model has yet to derive an electron
  or a clock transition.
- With constant $G$, uncorrelated phases, complete escape
  of scalar power and no compensating input, even a
  fraction $10^{-3}$ of solar mass behaving this way
  would imply a fractional loss of $1.5\times10^{-12}$
  per year. The [EPM2019 ephemeris analysis](https://arxiv.org/pdf/2201.09804#page=3)
  reports $(-10.2\pm1.4)\times10^{-14}$ per year for
  the solar gravitational parameter at three standard
  deviations. This comparison would have to be redone
  with the model's own stellar structure and orbital
  dynamics. There is no assumed microscopic stellar
  abundance or additivity in the isolated calculation.

**Decision.** Opposite charges on repeated covers do
evade the one-sign electromagnetic restriction. The
required overlap and tuning are expensive assumptions.
Even this fit fails the planar scalar radiation test
for a persistent isolated particle. A strictly positive
phase density of one sign, a signed current, and a
neutral sector have different support. We have not
excluded a neutral sector with zero phase derivative
on part of its length, a nonplanar motion, or a different
field dynamics. Retain the [source budget](../u004/site_scale.md)
as a requirement without assuming this fitted core.
