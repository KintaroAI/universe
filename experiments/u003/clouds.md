# U-003c.02 · What can a finite cloud measure?

[Local release principle](focusing.md)

## Protocol before integrating geodesics

Use known geometric examples as tests of the
measurement, not emergent metrics. Use central
proper time, $c=1$, and a symmetric release.
Compare the rate $-V''/V$ to the curvature target
using **geodesics** without injecting the
curvature target into the measured volume.

1. Use the static interior of a constant-density
   star at its center. Release small initially
   stationary spherical shells at three or more
   proper radii. Measure their proper volumes on
   central simultaneous slices, including radial
   stretching of the spatial metric. Test at
   $2GM/R=0.2$ and reserve 0.65. Compare the
   zero-radius limit with the prediction including
   pressure, with density alone and with a
   coordinate-volume or clock control.
2. Include a homogeneous constant-curvature
   defocusing example and flat spacetime as sign
   and null controls. Vary release time and radius
   independently. Require extrapolated normalized
   volume acceleration within $10^{-6}$ absolute
   in units $R=1$ and retain failures.
3. In an exterior Schwarzschild vacuum compare
   initially stationary geodesics along the radial
   and tangential directions. Predict zero initial
   volume acceleration but a negative fourth-order
   term due to shear. Check against neighboring
   trajectories, a falling reference and a
   trace-free wave. Verify convergence under
   halving with at least two field strengths.
4. Identify bias from finite measurement windows
   and any assumptions that identify a geometric
   change with a literal count of vertices.

## Four central volume tests

[Radial Hamiltonian and neighboring geodesics](clouds.py)

Use proper radius $\chi$, central proper time
$\tau$ and angular metric radius $r(\chi)$.
The metric in these units is

$$
ds^2=-A(\chi)^2d\tau^2+d\chi^2+r(\chi)^2d\Omega^2,\qquad
r(\chi)=\frac{\sin(\sqrt K\chi)}{\sqrt K}.
$$

Use $r=\chi$ at $K=0$. For a unit-radius
[constant-density interior](https://arxiv.org/pdf/gr-qc/0306038#page=6),
$K=2GM/R$ with $R=c=1$ and

$$
A=\frac{3\sqrt{1-K}-\cos(\sqrt K\chi)}{3\sqrt{1-K}-1}.
$$

This is an ideal equilibrium with a constant energy
density and a spatially varying pressure. It is
unsuitable as a causal microscopic stellar material.
The [static de Sitter patch](https://arxiv.org/pdf/2306.10141)
has $A=\cos(\sqrt K\chi)$, and the flat control has
$A=1$. Spatial geodesics normal to the central
worldline at each instant lie in the static time
slice. Initially stationary particles at different
radii have zero initial relative velocity in this
frame.

Evolve the radial Hamiltonian
$A(\chi)\sqrt{1+p^2}$ with initial momentum zero.
Measure the occupied proper volume before the first
crossing of shells by integrating
$4\pi r(\chi)^2d\chi$ inside the outer trajectory.
The solver receives only the metric and starting
data. Fit the short-time and small-cloud limit
of the estimator

$$
F(\chi_0,\tau)=2\frac{1-V(\tau)/V(0)}{\tau^2}
$$

by successive cancellation of even correction powers
in each variable. Use radii 0.02, 0.04, 0.08, 0.16
and proper times 0.01, 0.02, 0.04, 0.08.

In the stellar comparison $4\pi G\rho=3K/2$ and
$p_c/\rho=(1-\sqrt{1-K})/(3\sqrt{1-K}-1)$.
The predicted reading is $4\pi G(\rho+3p_c)$.
The de Sitter prediction is $-3K$ in these units.

| Case | Largest cloud, longest time | Extrapolated | Density alone in star | Using distant time in star |
| --- | ---: | ---: | ---: | ---: |
| Flat | 0 | 0 | | |
| Star, $K=0.2$ | 0.356282 | 0.356447 | 0.300 | 0.252492 |
| Star, $K=0.65$ | 2.522957 | 2.516701 | 0.975 | 0.377727 |
| de Sitter, $K=0.16$ | −0.478713 | −0.480000 | | |

The largest difference from the corresponding
predicted limit was $5.51\times10^{-12}$.
Conserved radial energy drift stayed below
$10^{-12}$. In the denser example even the
short-time limit at radius 0.16 retained a
positive bias of about 0.01431. Extrapolating
time alone would leave a measurable error.
Both density-only and distant-clock controls
missed the local stellar answer.

## False losses from shear in vacuum

For initially static radial geodesics in a
[Schwarzschild exterior](https://sites.science.oregonstate.edu/physics/coursewikis/GGR/book/ggr/tidal2.html)
set $G=c=1$. Let $r_0$ be the initial areal radius,
$m$ the central mass and $k=m/r_0^3$. Use each
falling geodesic's own proper time, synchronized on
the initial static slice. With $\eta$ a parameter,

$$
r=r_0(1+\cos\eta)/2,\qquad
\tau=\sqrt{r_0^3/(8m)}(\eta+\sin\eta).
$$

This solves $\ddot r=-m/r^2$ with the required
initial data. The synchronized radial separation
is orthogonal to the central velocity because it
starts that way and the geodesics are unit speed.
Its proper length is the areal radius difference
divided by the central conserved energy
$\sqrt{1-2m/r_0}$ to first order in the separation.
That constant divides out of the ratio. Thus the
radial stretch is $\partial r/\partial r_0$ at
fixed $\tau$ and the two angular stretches are
$r/r_0$. The program uses neighboring initial
radii on both sides, with offsets $10^{-6}$ and
half that, and compares with direct differentiation.

Let $J$ be the spatial separation matrix. For
$J''=H(\tau)J$ with trace-free tidal acceleration
matrix $H$, $J(0)=1,\ J'(0)=0$, a determinant
expansion gives

$$
\det J=1-\frac{\tau^4}{12}\mathrm{tr}(H(0)^2)
                 +O(\tau^5).
$$

The mass exterior has initial eigenvalues $(2k,-k,-k)$.
As another control take the [vacuum plane-wave metric](https://arxiv.org/pdf/1901.11236#page=5)
$-2du\,dv+dx^2+dy^2+k(x^2-y^2)du^2$
with $du/d\tau=1$ on the central line.
Transverse stretches are $\cosh(\sqrt k\tau)$
and $\cos(\sqrt k\tau)$, with longitudinal stretch
one. The fourth-order coefficients of
$(1-V/V_0)/(k^2\tau^4)$ must tend to $1/2$
and $1/6$ respectively.

| Case, $r_0=1$ in the exterior | $k$ | Apparent $F$ at $\tau=0.2$ | Fourth-order ratio at 0.2 | At 0.025 |
| --- | ---: | ---: | ---: | ---: |
| Exterior | 0.1 | 0.00040021 | 0.50026698 | 0.50000417 |
| Exterior | 0.325 | 0.00423235 | 0.50087000 | 0.50001354 |
| Plane wave | 0.1 | 0.00013333 | 0.16666666 | 0.16666667 |
| Plane wave | 0.325 | 0.00140833 | 0.16666660 | 0.16666667 |

All four fourth-order extrapolations agreed within
$10^{-9}$. The exterior finite-separation calculation
agreed with differentiation to within $10^{-22}$
after removing the leading separation error in
60-digit arithmetic. Vacuum shear changes volume
at finite time even with **zero** instantaneous
matter reading. It can masquerade as site loss if
one averages over too long an interval.

## Reproduction

Use Python 3.12, NumPy 2.4.2, SciPy 1.18.1
and mpmath 1.3.0. The integration uses DOP853.

~~~sh
.venv/bin/python experiments/u003/clouds.py primary
.venv/bin/python experiments/u003/clouds.py reserve
~~~

**Decision.** Retain initial focusing as an
operational target with measured clocks and local
volume. A finite volume decrease does not by itself
show a deletion. Ask if [crossings in the wrapped
core](../u002/observer_marks.md) can give the
required readings without an independent law for
each observer.
