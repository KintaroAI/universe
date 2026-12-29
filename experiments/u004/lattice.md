# U-004a.04 · Separate field error from source structure

[Emission directions](../u003/cloud.md) · [Equivalent exteriors](../u003/stopped.md) · [Transport](../u003/current.md)

## Protocol before numerical integration

The inverse-square response uses continuous spherical area.
A cubic lattice can break that symmetry. Predict the size
and sign of the error before running the evolving lattice.
Use a central unit loss on an infinite unit lattice. Compare
the six- and eighteen-link rules, denoted 7 and 19 including
the center. No clamping to an analytic potential. The flow at
a site is the vector measurement with the same weights as the
links. Check both the scalar and one vector component by
independent integration of the inverse Fourier symbol.

Use $e_P=4\pi rP-1$ and $e_j=-4\pi r^2 j_r-1$ for the
signed discrepancies from a unit continuum point source.
On the positive first axis predict the following leading
terms by expanding the symbol at low wave number.

| Stencil | $e_P$ | $e_j$ |
| --- | ---: | ---: |
| 7 | $1/(4r^2)$ | $7/(4r^2)$ |
| 19 | $-1/(12r^4)$ | $-3/(2r^4)$ |

Check the formal coefficients by symbolic differentiation.
Check direct quadrature at radius 8, 16, 32, then 64 and 128
without fitting. Test the local unit impulse, inversion symmetry,
permutation of coordinates and equality with the mean over
one emitted step at exterior points. Reserve a tilted two-step
stopping cloud, the direction $(2,2,1)$ and unequal-coordinate
offsets. Require absolute field residual below $10^{-11}$ for
the checks of identities, and independent quadratures to
agree to $10^{-12}$ in absolute field. For the asymptotic
prediction require the scaled errors within 5% of each forecast
at 64 and 128 and slopes within 0.15 in the last doubling.
Test both coefficients even if one fails. Use precision
extension if quadrature uncertainty can change a decision.
These are lattice comparisons without an observational accuracy
claim. No random draws.

Use these benchmarks for a separate time-domain test with
only local updates. Do not import inverse-square values into
the field generator or probe instrument.

## Infinite lattice benchmark

Let $\delta_i$ denote the axial second difference. The two
operators are $L=\sum_i\delta_i+\lambda\sum_{i<j}\delta_i\delta_j$
with $\lambda=0,1/6$. For the second, each face diagonal has
weight $1/6$ and each axial link $1/3$, as in the
[angular test](../u003/cloud.md). Solve $-LP=\delta_0$
on the infinite lattice with vanishing field at infinity.
This is a benchmark computed separately from any time evolution.

Put $X=4\sin^2(x/2)$, $Y=4\sin^2(y/2)$, $A=X+Y-\lambda XY$
and $B=2[1-\lambda(X+Y)]$. A Fourier mode has eigenvalue
$A+B(1-\cos z)$ for $-L$. For coordinates $i,j,k$ the
inverse transform reduces to

$$
P_{ijk}=\frac{1}{\pi^2}\int_0^\pi\!\int_0^\pi
\cos(ix)\cos(jy)\frac{\rho^{|k|}}{D}\,dx\,dy,
\quad D=\sqrt{A(A+2B)},\quad \rho=\frac{B}{A+B+D}.
$$

Indeed substituting $\rho^{|k|}/D$ in the remaining
one-dimensional recurrence gives a unit impulse at zero.
The sign of $B$ can change. Keeping that sign matters. At
the origin the full inverse symbol has an integrable inverse
squared radius singularity in three dimensions. For numerical
integration put the largest displacement last and split the
square into two triangles. Transform one by $x=\pi u$,
$y=\pi u v$, with the other obtained by exchange. The
factor $u$ from the Jacobian cancels the singularity.

### Where the forecasts came from

The following is a formal long-wavelength expansion. Write
$D_n=\sum_i\partial_i^n$, $f=1/r$ and drop terms supported
at the origin. To expand the Green function, take the inverse
of the operator series acting on $f$. Use
$\Delta(r/2)=f$ away from the origin. For stencil 7,
$L=\Delta+D_4/12+\cdots$ and the first correction to
$4\pi P$ is $-D_4 r/24$. For stencil 19,

$$
L=\Delta+\Delta^2/12+\Delta D_4/72-D_6/90+\cdots.
$$

The correction proportional to $\Delta f$ vanishes away
from zero. The next one is $D_6 r/180-D_4 f/72$. Dropping
the term with $\Delta D_4$ before inversion would give a
wrong coefficient. The axial instrument adds $\partial_x^3 f/6$
in the first case. In the second case it adds

$$
\frac{\partial_x^5 f}{120}+
\sum_{a=y,z}\left(
\frac{\partial_x^3\partial_a^2 f}{36}+
\frac{\partial_x\partial_a^4 f}{72}\right)
$$

after its lower harmonic term vanishes. Taking derivatives
at $(1,0,0)$ and scaling by homogeneity gives the forecast
table. The calculation predicts leading coefficients. We
have not bounded the asymptotic remainders.

## Results

[Independent code](lattice_reference.py) used SymPy 1.14.0
for the formal derivatives and NumPy 2.4.2 extended precision
(63 explicit mantissa bits on this workstation) for the
Gauss–Legendre integrals. The positive x-axis results are

| Stencil | $r$ | $e_P$ | $e_j$ |
| ---: | ---: | ---: | ---: |
| 7 | 8 | $4.1080\times10^{-3}$ | $2.9453\times10^{-2}$ |
| 7 | 32 | $2.4483\times10^{-4}$ | $1.7158\times10^{-3}$ |
| 7 | 128 | $1.5261\times10^{-5}$ | $1.0684\times10^{-4}$ |
| 19 | 8 | $-1.9885\times10^{-5}$ | $-3.4346\times10^{-4}$ |
| 19 | 32 | $-7.9420\times10^{-8}$ | $-1.4257\times10^{-6}$ |
| 19 | 128 | $-3.1043\times10^{-10}$ | $-5.5868\times10^{-9}$ |

All four coefficient tests passed at 64 and 128. The measured
orders were 2.00076 and 2.00107 for the first stencil, 3.99983
and 3.99909 for the second. The 72 versus 112 node and 144
versus 224 node comparisons differed by at most
$1.52\times10^{-20}$ in absolute field. This estimates
quadrature sensitivity only. The unit, symmetry, one-hop
and tilted two-step controls differed by less than
$4\times10^{-19}$. No fitted parameters. CPU time below
four seconds together. No stored inputs.

~~~sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u004/lattice_reference.py small
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u004/lattice_reference.py reserve
~~~
