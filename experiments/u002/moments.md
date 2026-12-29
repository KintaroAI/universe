# U-002c.04 · Can the same winding be the charged part of a proton?

[Loop](loop_action.md) · [Temporal phase and spin](loop_shape.md) · [Crossings](crossings.md)

## Protocol

Test a specific extra assumption. Identify electric charge
with a constant multiple of the conserved phase current
on the line. Ignore its back reaction at first. Require a
positive total charge equal to that of a proton. Use the
known proton mass and the spin projection $\hbar/2$ as
inputs. Classical angular momentum is only a comparison
with that projection. Quantization would be another task.

1. Derive the magnetic moment, mechanical angular momentum
   and charge radius of the stationary circle. Test the
   null current and the wider family with both windings.
   Treat a spacelike current separately. Determine what is
   unchanged when the shape deforms at fixed length.
   Include the magnetic moment and charge radius from
   [CODATA 2022](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)
   as targets which were **not** used to choose the action.
2. Check whether a time-dependent *chiral* loop evades a
   stationary shape constraint, allowing cycle averages.
   Fit the magnetic moment only. Predict the mean squared
   charge radius for the circular breathing solution.
   If a deformation could fit both, count its free parameters
   and check radiation before accepting the fit.
3. If an outgoing Maxwell field is added, require zero
   time-averaged radiation for an exactly periodic isolated
   candidate with finite energy and no external drive.
   Test whether the Fourier amplitudes separate for the
   two directions. For an embedded simple unit-speed
   generating curve, seek an obstruction to any time-dependent
   second direction having zero radiation. Check repeated
   covers and degenerate shapes as potential exceptions.
   Freeze numerical examples and checks separately.
4. Compare to the [proton listing](https://pdg.lbl.gov/2024/listings/rpp2024-list-p.pdf)
   and explain which comparisons involve additional
   hypotheses such as a literal charge radius, a preferred
   plane or a classical electromagnetic field. Do not
   discard a gravitational requirement solely because a
   proposed charged core failed.

## Inputs and comparison convention

Use the [PDG proton quantum numbers](https://pdg.lbl.gov/2024/listings/rpp2024-list-p.pdf#page=1)
and the [2022 NIST constant table](https://physics.nist.gov/cuu/Constants/Table/allascii.txt).
Write $M=m_p$, $\lambda=\hbar/(M c)=0.210308910051$ fm,
$Q_e=e$ and $S=\hbar/2$ along the comparison axis.
Use $g_m=2M\mu/(Q_e S)$ for the magnetic factor.
Keep $g_m$ separate from the earlier ruler exponent.
The measured $g_p=5.5856946893(16)$ corresponds to
$\mu_p/\mu_N=2.79284734463(82)$. These two numbers
encode the same magnetic comparison. The rms charge
radius is $0.84075(64)$ fm, or $3.99769(305)\lambda$.

Treat the [experimental charge radius](https://pdg.lbl.gov/2024/listings/rpp2024-list-p.pdf#page=7)
as a target for the second moment of a classical charge
distribution. This is an additional identification. We
do not calculate a proton form factor or excite its
internal quantum states. A fixed oriented ring also
has directional structure not tested by an rms radius.
We ignore electromagnetic self energy and field angular
momentum at this order. There is no prediction of the
mass, the elementary charge or quantization of spin here.

## A stationary arbitrary shape

Let $\ell$ be arclength, $L_p$ the geometric perimeter,
$\mathcal A=\tfrac12\oint X\times dX$ the vector area
and $\mathcal T$ the tension. Keep a uniform spatial
phase gradient $2\pi n/L_p$ and rate $2\pi c l/L_p$.
For the stationary equilibrium the [balance](loop_shape.md)
is $K(2\pi/L_p)^2(n^2+l^2)/2=\mathcal T$.
The phase shift symmetry current is proportional to
$h^{ij}\phi_j$ times the world-sheet area element.
In the local rest frame the electric current divided
by its line density is $-kc$ with $k=n/l$. Assume
$l\ne0$. The magnitude of the tangential momentum per
length is the product of the two phase derivatives
times $K/c^2$. With oriented signs and
$\chi=2k/(1+k^2)$ this gives

$$
M=\frac{2\mathcal T L_p}{c^2},\qquad
\boldsymbol S=-\frac{2\mathcal T\chi}{c}\mathcal A,
\qquad
\boldsymbol\mu=-\frac{Q_e c k}{L_p}\mathcal A.
$$

The last expression follows from $\tfrac12\int X\times j$
for the current on the line. It also holds for an
arbitrarily deformed stationary curve with uniform
coefficients. For nonzero spin,

$$
g_m=\frac{2k}{\chi}=1+k^2 .
$$

If charge is carried by a single sign of matter with
local speeds no greater than $c$, then $|k|\le1$ and
$g_m\le2$ **for every such shape**. The null current
saturates the bound. A spacelike phase current need
not mean superluminal particles if it describes opposite
charges flowing both ways. It would require another
interpretation of the carriers.

For a circle of radius $r$, $S=M c r|\chi|/2$. Matching
the specified spin gives $r/\lambda=1/|\chi|$.
The null current predicts a radius of one reduced Compton
wavelength. Matching the magnetic moment using a spacelike
current instead requires $|k|=\sqrt{g_p-1}$ and predicts

$$
r/\lambda=g_p/(2\sqrt{g_p-1}).
$$

A deformed spacelike distribution might change this radius.
It still violates the single-sign carrier condition.

## A moving one-way phase

Use the two closed paths $C,D$ and parameter period $L$
of [the crossing rule](crossings.md), in the center-of-energy
frame. Restore $c$ by taking $u=\sigma-cT,\ v=\sigma+cT$.
Use a bar for a parameter mean. Choose both path means
zero. Define the two area vectors per parameter length

$$
I_C=\overline{C\times C'},\qquad I_D=\overline{D\times D'}.
$$

The energy density is $\mathcal T$ per parameter length.
The spatial momentum density is
$\mathcal T(-C'+D')/(2c)$. In the integral of their
moment, the mixed terms are a total $\sigma$ derivative.
For the charge use normalized density $\rho(v)$ with
$\int_0^L\rho(v)\,dv=1$, proportional to $F'(v)$.
The current travels at fixed $v$ and thus with velocity
$-c C'(u)$. At a fixed time the charge weight per
$d\sigma$ is $Q_e \rho(v)$. Over a full period
$L/(2c)$ the two path parameters sample the full product.
In the magnetic moment the mixed contribution vanishes
since $\overline{C'}=0$. Hence

$$
\boldsymbol S=\frac{Mc}{4}(-I_C+I_D),\qquad
\langle\boldsymbol\mu\rangle=-\frac{Q_e c}4 I_C .
$$

This uses mechanical spin of the unperturbed line.
A time-dependent second path can change the magnetic
factor without a spacelike current.

### Fit one observable and predict another

Use planar $D=s C$, $0\le s<1$, $|C'|=1$. Now
$\rho=1/L$, $I_D=s^2 I_C$ and the family has

$$
g_m=\frac{2}{1-s^2},\qquad
\frac{R_{\rm rms}}{\lambda}
 =\frac{\sqrt{1+s^2}}{1-s^2}
  \frac{\sqrt{\overline{|C|^2}}}{|I_C|}.
$$

The last factor is one for a circle. It is at least
one by Cauchy–Schwarz since $|C'|=1$. This comparison
fixes $M,S$ by choosing a scale and tension for each
shape. Specifically $L/\lambda=g_m/(|I_C|/L)$,
$\mathcal T=M c^2/L$. For given winding choose
$K=\mathcal T L^2(1-s^2)/(16\pi^2 n^2)$ from the
phase integral. The conversion from winding to charge
is an independent input.

The measured magnetic moment requires $s=\sqrt{1-2/g_p}$.
With the circular shape the result is about 3.58 reduced
Compton wavelengths, short of the target by over 10%.
Allow **one** more shape parameter. Test an ellipse
of axes $1,\eta$, parameterized at unit speed. Seek
a fit of $\eta$ to the radius, then ask if this fitted
current could persist without radiative work.

### Frozen checks

Use the central constants above. Cross-check the identities
at $k=1/3,1,2,-5/3$ with exact arithmetic. Check the two
measured projections by independent integration of the
angular momentum, current moment and mean squared radius
of the circular and fitted elliptic loops. Use a product
of 64 then 128 equally spaced values of each original
path angle with its correct arclength weight. Cross-check
against separate one-dimensional quadratures and the
area formula. Require normalized differences below
$10^{-7}$. For the ellipse search only $0.3\le\eta\le1$.
Retain a circular case with $s=0.2$ as an independent
control. Use a magnetic discrepancy above 1% or a radius
discrepancy above 1% to reject a literal trial, without
calling this a statistical test. In the two-parameter
fit count neither target as a held-out prediction.

## Results

[Source and product quadratures](proton_loop.py)

~~~sh
.venv/bin/python -m pip install -r experiments/field-requirements.txt
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u002/proton_loop.py
~~~

All four rational stationary comparisons passed.
Both integration orders matched the separate area,
length and second-moment results to $1.8\times10^{-15}$
fractionally. Here a fitted value used an additional
parameter. All trials already used the mass and spin
projection to set their scales.

| Shape and current | Magnetic factor | Charge radius in fm | Additional fit |
| --- | ---: | ---: | --- |
| Stationary null circle | 2.0000 | 0.21031 | None |
| Stationary spacelike circle | 5.58569 | 0.27429 | Magnetic factor |
| Moving circle with $s=0.2$ | 2.0833 | 0.22341 | None |
| Moving circle with $s=0.801213$ | 5.58569 | 0.75263 | Magnetic factor |
| Two elliptical paths, same $s$, $\eta=0.549417$ | 5.58569 | 0.84075 | Both |
| Proton benchmark | 5.58569 | 0.84075 | — |

For the spacelike interpretation $|k|=2.14142$. The
magnetically fitted circular motion missed the charge
radius by 10.48%. The ellipse fit used a generator
parameter length $L=39.98539\lambda$. The shape evolves
from the two characteristic paths. It need not remain
an ellipse at each time. Its two fits explain no new
observable. In particular they cannot show that a charged
object can survive while oscillating.

**Decision.** Reject a stationary single-sign phase
current on this line as an account of the proton
magnetic factor. Keep the two tuned moving examples
only for an [independent radiation test](loop_light.md).
A different electric coupling would be an additional
assumption.
