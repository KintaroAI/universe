# U-006a.03 · Rotation per radial period

[Static predictions](exterior.md) · [Earlier grid trajectories](grid_orbits.md)

## Protocol before integration

Use the full finite-speed Hamiltonian on the conformal,
clock-only, reciprocal and Schwarzschild exteriors.
Keep the same asymptotic mass parameter for all probes.
No central rotation, other multipoles or self force.

1. Integrate in the angular variable between two supplied
   turning radii without inserting the weak expansion
   into the integrand. Use arbitrary precision with a
   change of variable at the endpoints. Compare at
   Mercury's scale, semimajor axis 0.38709927 au and
   eccentricity 0.20563593 from the
   [JPL approximate elements](https://ssd.jpl.nasa.gov/planets/approx_pos.html).
   Treat them as an example of geometric turning radii
   in the chosen coordinates. Quote the anomalous
   advance in arcseconds per century using the Kepler
   period at the same mass. Require agreement with
   the leading expression to 5 parts per million.
   Compare one eccentricity 0.6 case at the same scale.
2. At higher compactness use the two invariant
   frequencies identified in U-006a.02. Compare the
   reciprocal and Schwarzschild near-circular answers
   at fixed $X$ in $0.001,0.01,0.05,0.10,0.14$.
   Estimate the small-eccentricity limit by halving
   perturbations about the matched circle, keeping
   the specific angular momentum fixed. Require strict
   ordering and agreement with the analytic ratio to
   $10^{-7}$. Check the onset of circular instability
   by radial perturbation, exposing any difference
   small enough to be lost with a poor integrator.
3. Check direct Hamilton evolution in time independently
   for at least two compactness values. Measure radial
   period and azimuthal angle from crossings, with a
   convergence check. Require relative error below
   $10^{-7}$ for rotations and period against smooth
   quadrature. Check Newtonian, wrong-ruler and
   conformal controls with the correct slope-dependent
   vacuum law. Preserve any failure.
4. Do not interpret a coordinate-based finite-eccentricity
   comparison as invariant beyond the requested order.
   The numbers for Mercury omit clock transfer, solar
   oblateness, rotation, asteroids and planetary
   interactions. Distinguish total observed precession
   from this central-body test.

## Computation

Use time in $r_g/c$ and $p=p_r/(mc)$. The radial
Hamiltonian divided by $mc^2$ is

$$
H=\sqrt{A^2+(p^2+\ell^2 w^2)/n^2}.
$$

Solve the two turning conditions $H(w_a,0)=H(w_p,0)=\epsilon$
for $\ell^2,\epsilon^2$. With
$F=\epsilon^2 n^2-B^2-\ell^2w^2$, integrate one rotation
count and elapsed radial time as

$$
N=\frac1\pi\int_{w_a}^{w_p}\frac{\ell\,dw}{\sqrt F},
\qquad T=2\int_{w_a}^{w_p}\frac{\epsilon n^2}{w^2}
                    \frac{dw}{\sqrt F}.
$$

Use a cosine interpolation between the endpoints, 64
Gauss–Legendre nodes and 60 decimal digits in mpmath.
For the Newtonian control substitute
$F=2(E+w)-\ell^2 w^2$ with specific binding energy $E<0$,
and replace $\epsilon n^2$ in the time numerator by 1.
This recovered one rotation and Kepler's period to
better than $10^{-42}$ relative in both geometries.

For independent evolution in distant time take
$\dot w=-w^2\partial_p H,\ \dot p=w^2\partial_w H,\
 \dot\varphi=\partial_\ell H$. Integrate with DOP853
and find upward crossings of zero radial momentum.
The crossing routine has no input orbital frequencies.
Use the quadrature time only to stop after the second
crossing, including the initial pericenter.

## Results

Using [$1\,\mathrm{au}=149\,597\,870\,700$ m](https://ssd.jpl.nasa.gov/astro_par.html)
and the [same nominal solar scale](../u007/rays.md)
gives 415.20088 Kepler periods per Julian century.
All entries below are **central anomalous advance in
arcseconds per century**, using this period count.

| Branch | Mercury example | Reserved $e=0.6$ |
| --- | ---: | ---: |
| Conformal | −7.163413 | −10.719531 |
| Clock only | 17.908533 | 26.798829 |
| Reciprocal | 42.98047974 | 64.31719229 |
| Schwarzschild | 42.98047936 | 64.31719136 |

The largest discrepancy with the corresponding
first-order correction was 0.144 ppm. Extra digits
show the near-degeneracy under these supplied turning
radii. They carry no observational precision.

Set $X=(\mu\Omega/c^3)^{2/3}$, using the frequency of
the reference circle. Use its angular momentum and
start at $w_p=w_{\rm circ}(1+\delta)$, solving for
the other turning point. The table extrapolates
$N$ by $[4N(\delta/2)-N(\delta)]/3$ with
$\delta=10^{-4}$. At fixed angular momentum, energy
above the minimum starts at order $\delta^2$.
The extrapolation removes this leading dependence.

| $X$ | Reciprocal $N$ | Schwarzschild $N$ | Difference divided by $X^2$ |
| ---: | ---: | ---: | ---: |
| 0.001 | 1.00301458 | 1.00301357 | 1.0091 |
| 0.01 | 1.03153097 | 1.03142125 | 1.0972 |
| 0.05 | 1.19949911 | 1.19522861 | 1.7082 |
| 0.10 | 1.62121098 | 1.58113883 | 4.0072 |
| 0.14 | 2.85228678 | 2.50000000 | 17.9738 |

The last two frequencies were reserved. The largest
relative discrepancy with the circular prediction
went from $4.10\times10^{-8}$ to $1.03\times10^{-8}$
on halving and below $1.7\times10^{-12}$ after extrapolation.
The measured $(2\pi N/T)^{2/3}$ at the smaller amplitude
matched the input $X$ to better than $10^{-7}$ relative.

At $X=0.01$ and 0.10 and $\delta=0.025$, direct
evolution agreed with finite-amplitude quadrature for
both $N$ and $T$. The maximum relative discrepancy
fell from $1.29\times10^{-8}$ to $2.35\times10^{-13}$
as relative tolerance went from $10^{-9}$ to
$2\times10^{-12}$. At frequencies $10^{-4}$ fractionally
below or above the predicted onset of radial instability
($X=0.15888578$ and $1/6$, respectively for the two
exteriors), perturb $w$ upward by one part per million.
After one reference revolution the perturbation
**decreased** for both lower frequencies and **increased**
for both higher ones, by 0.196% to 0.206% of its initial
size. This short test checks the restoring sign.

## Reproduction

[Hamiltonian, quadrature and crossing code](apsides.py) · [Metric factors](metrics.py)
Use the [numerical environment](../u007/rays.md).

~~~sh
for group in primary reserve time
do
    .venv/bin/python experiments/u006/apsides.py "$group"
done
~~~

**Decision.** Retain the static calculation in the
stated domain. The large differences at short periods
are conditional on the source and exterior at high
compactness. Next ask how a bound body sources this
field and how hard it is to accelerate.
