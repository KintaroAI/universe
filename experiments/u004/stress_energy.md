# U-004d.03 · Does the selected response carry the needed energy?

[Retarded stress response](stress_response.md) · [Scalar power test](binary.md)

## Protocol

Fix the common-speed retarded metric and matter
coupling of U-004d.02. Require flat conservation of
the supplied symmetric tensor including all forces.
Use a compact weak source, no incoming waves, and
compare the same static calibration with radiation.

1. Derive the work on the source by metric variation
   and fix the normalization of a compatible quadratic
   action. Use the conservation condition to identify
   the sign of the radiated energy for arbitrary
   cone amplitudes. Include a pure gauge perturbation
   and an unconserved source control. Test whether the
   negative direction of an independent vector remains
   physical.
2. For a slow source derive the angular power and
   compare with the quadrupole normalization already
   used as a reference. Independently check the
   full directional work against the outgoing flux
   for a smooth compact conserved oscillation with
   finite propagation time across the source.
   Include a source whose radiative field vanishes
   and reserve non-spherical shapes and a shorter
   wavelength. Require relative agreement within
   $10^{-8}$ or absolute agreement for the null.
3. Test a pair of point masses with prescribed
   acceleration, using and omitting binding stress.
   Determine whether the usual orbit comparison
   can be reached consistently. Identify all
   matter and field assumptions this costs.
4. Separate the radiative energy flux, coordinate
   shortage and volume measured by free test bodies.
   Carry any unresolved count question to a local
   measurement test.

### Choices before numerical integration

Take $G=c=1$ and build the compact conserved
perturbation of U-004d.02 with
$M_{ij}=D_{ij}F(\mathbf x)e^{-ikt}$, using real
parts as physical quantities. Use a product of
normalized smooth bumps proportional to
$\exp[-1/(1-x^2)]$ for $|x|<1$ and zero outside,
rescaled to the three given half widths. Compare

- primary $k=1,3$, unit widths, $D=\mathrm{diag}(1,-1,0)$,
- reserved $k=2,7$, widths $(1,0.6,1.5)$,
  $D$ with diagonal $(0.7i,1,-0.3)$ and off-diagonal
  $D_{12}=0.4i,\ D_{13}=0.3,\ D_{23}=0.2-0.1i$,
- the identity matrix control at $k=1,7$.

Check the scaled power $P/k^6$. Use real-space
autocorrelations of the smooth bumps and an
independent Fourier transform over directions.
Double the quadrature order on the controls
if necessary. This treats prescribed small
oscillations about a stationary support. It is
independent of any point-particle orbit.

## Interaction and kinetic normalization

Use $x^0=ct$ and the trace-reversed perturbation
$\bar h$ of [the selected branch](stress_response.md).
Define $D_\nu=\partial^\mu\bar h_{\mu\nu}$. For the
weak field and a prescribed conserved stress the
following is a compatible quadratic Lagrangian
density with measure $dt\,d^3x$:

$$
\mathcal L=\frac{c^4}{64\pi G}
\left[-\partial_\lambda h_{\mu\nu}
        \partial^\lambda\bar h^{\mu\nu}
        +2D_\nu D^\nu\right]
     +\tfrac12 T^{\mu\nu}h_{\mu\nu}.
$$

The last term is the metric variation of the matter
action. Varying $h$ and setting $D=0$ gives the
previous response with $-16\pi G/c^4$ on the right
of the wave equation. Thus once matter coupling
and static strength are fixed, the normalization
of the kinetic term on this branch is fixed.
The divergence terms complete the quadratic
gauge symmetry. An infinitesimal change
$\delta h_{\mu\nu}=\partial_\mu\xi_\nu+\partial_\nu\xi_\mu$
leaves the integrated kinetic term unchanged up to
a boundary term. The coupling changes by an integral
of $-\xi_\nu\partial_\mu T^{\mu\nu}$ plus a boundary
term. This is why the conservation hypothesis matters.

In a free transverse trace-free wave the action
reduces to positive-energy wave modes with outward
average flux

$$
\frac{c^3}{32\pi G}\,
 \left\langle\dot h_{ij}^{TT}\dot h_{ij}^{TT}\right\rangle .
$$

This is the [usual weak gravitational wave flux](https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S5.html).
The average is over cycles. This is a result for
radiative modes. It is not a local gauge-independent
energy density for arbitrary gravitational fields.

## Work as an independent calculation

For matter moving in a prescribed perturbation,
the explicit time derivative of its Lagrangian
gives the negative change in canonical energy.
Consequently the mean power transferred to the
field over a periodic cycle is

$$
P=\tfrac12\left\langle\int
            T^{\mu\nu}\dot h_{\mu\nu}\,d^3x\right\rangle.
$$

Periodic interaction-energy boundary terms vanish.
Write $\tilde T$ for a complex amplitude in the
convention $\mathrm{Re}(\tilde T e^{-i\omega t})$.
Let $k=\omega/c$, $r=|\mathbf x-\mathbf y|$ and

$$
C(X,Y)=X^{\mu\nu *}Y_{\mu\nu}
          -\tfrac12\mathrm{tr}(X)^*\mathrm{tr}(Y).
$$

Inserting the retarded response and averaging
gives the real pair integral

$$
P=\frac{G\omega}{c^4}\int d^3x\,d^3y\,
   \frac{\sin kr}{r}\,\mathrm{Re}\,
               C(\tilde T(\mathbf x),\tilde T(\mathbf y)).
$$

The antisymmetric imaginary part integrates to zero.
The kernel can have either sign at separation.
Nevertheless, averaging the phase
$e^{ik\mathbf n\cdot(\mathbf x-\mathbf y)}$ over the
unit sphere gives $\sin kr/(kr)$. With $\hat T$
the spatial transform at $k\mathbf n$, this yields

$$
P=\frac{G\omega^2}{4\pi c^5}\int C(\hat T,\hat T)\,d\Omega .
$$

In a frame with $\mathbf n$ along $z$, conservation
sets $\hat T^{00}=\hat T^{0z}=\hat T^{zz}$,
$\hat T^{0x}=\hat T^{xz}$ and $\hat T^{0y}=\hat T^{yz}$.
The integrand is

$$
C(\hat T,\hat T)=
 \tfrac12|\hat T^{xx}-\hat T^{yy}|^2+2|\hat T^{xy}|^2
 =|\hat T^{TT}_{ij}|^2\ge0 .
$$

This agrees with the outgoing flux using
$h^{TT}_{ij}=4G\hat T^{TT}_{ij}/(R c^4)$ in
amplitude at observer distance $R$. The vector
and longitudinal terms have cancelled on the
cone. A source with just one symmetric time-space
pair $\hat T^{0x}=\hat T^{x0}=1$ gives $C=-2$,
but violates conservation. This identity explains
why the [independent-vector sign problem](current_response.md)
does not persist in the observable modes of this
coupled system.

## Finite-size numerical result

[Source work and far-zone integration](field_work.py)
and [symbolic checks](check_wave_work.py)

~~~sh
.venv/bin/python experiments/u004/check_wave_work.py
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u004/field_work.py primary
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u004/field_work.py reserve
~~~

In the units of the protocol the test source has
energy $D_{ij}\partial_i\partial_j F$, momentum
$ikD\nabla F$ and stress $-k^2 D F$. The source-work
integral uses autocorrelations of the compact
functions on each axis. In one dimension, writing
$C_0$ for the autocorrelation of $f$, the even
derivatives $C_0''$ and $C_0''''$ are the negative
autocorrelation of $f'$ and positive autocorrelation
of $f''$, respectively. Odd terms vanish against
the radial kernel. This reduces the six-dimensional
integral to three displacement coordinates, without
an angular projection or far-field sampling.

The second route transforms $F$ on the radiation
sphere by one-dimensional cosine integrals. Project
the resulting spatial stress transverse and trace free,
then integrate its squared magnitude over solid angle.
The tables use 128 nodes per positive displacement
axis with 256 overlap nodes, and independently 64
polar nodes, 128 azimuths and 128 nodes per transform.
The Python 3.12 environment uses NumPy 2.4.2 and
SciPy 1.18.1.

| Source | $k$ | Work divided by $k^6$ | Flux divided by $k^6$ | Relative discrepancy |
| --- | ---: | ---: | ---: | ---: |
| Diagonal | 1 | 0.68221279791 | 0.68221279791 | $2.94\times10^{-12}$ |
| Diagonal | 3 | 0.17268978243 | 0.17268978243 | $2.42\times10^{-13}$ |
| Tilted complex | 2 | 0.32873357176 | 0.32873357176 | $1.01\times10^{-12}$ |
| Tilted complex | 7 | 0.00123315869 | 0.00123315869 | $7.30\times10^{-12}$ |

At half the orders the largest relative discrepancy
was $6.46\times10^{-10}$. Both identity controls
had flux below $2\times10^{-32}$ and absolute
work below $4\times10^{-12}$ at the higher orders.
This is numerical cancellation near zero. The
smaller negative work result at $k=7$ is consistent
with roundoff. [V-047](../../verification/Universe/WaveWork.lean)
checks twice the contraction and its nonnegativity
for real rational cone data, applied independently
to real and imaginary parts. The test of the
unconserved example needed polynomial simplification
in Lean. The symbolic link check also needed expansion
of two equivalent forms.

## Slow limit and the missing force

For a localized conserved source, twice integrating
by parts gives

$$
I_{ij}=\frac{1}{c^2}\int T^{00}x_i x_j\,d^3x,\qquad
\int T^{ij}\,d^3x=\frac12\ddot I_{ij}.
$$

When propagation time across the source is small
relative to the variation period,
$h^{TT}_{ij}=2G\ddot I^{TT}_{ij}/(R c^4)$ to leading
order. For a real symmetric matrix $D$ its squared
transverse trace-free projection averages over the
sky to $\tfrac25[D:D-(\mathrm{tr}\,D)^2/3]$.
The flux then gives $G\langle\dddot Q:\dddot Q\rangle/(5c^5)$,
where $Q$ removes the trace of $I$. This is the
coefficient missing in the [scalar binary comparison](binary.md).

Simply sending the kinetic stresses of two point
particles around a prescribed circular orbit fails.
With relative displacement $\mathbf r$, velocity
$\mathbf v$, acceleration $\mathbf a$ and reduced
mass $\mu$, the kinetic contribution is
$\mu\,\mathbf v\mathbf v^t$. The derivative of
$\ddot I/2$ requires the additional derivative
of $\mu\,\mathbf a\mathbf r^t$ for central forces.
For a circular orbit the kinetic contribution alone
gives half the varying amplitude and one quarter
of the corresponding power.

One leading momentum balance can be written with
a line stress $F_i r_j$ distributed uniformly in
the segment parameter from body two to body one.
Its divergence is $F_i(\delta_2-\delta_1)$, cancelling
the two applied forces. For central motion this
stress is symmetric and $\mathbf F=\mu\mathbf a$.
The line is a representation of a required integral.
It is not a causal prescription for a gravitational
interaction. A consistent binary calculation needs
the binding fields and their momentum and energy,
with conserved total source to the relevant order.
The prescribed conserved oscillation above avoids
this problem. It supplies no stellar structure or
solution for a self-gravitating binary.

**Decision.** The joint branch passes the radiative
sign, flux normalization and compact-source work
tests. Test [what a local observer could count](../u003/focusing.md)
and how an actual loop could supply a conserved
source.
