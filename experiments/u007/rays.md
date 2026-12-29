# U-007a.01 · Light deflection and a clocked return signal

[Analytic predictions](../u006/exterior.md) · [One clock](../u005/echo_motion.md)

## Protocol before numerical integration

Take the common-cone, nonrotating exterior. Test four
cases, conformal, clock only, reciprocal and Schwarzschild.
Compute the bending angle between incoming and outgoing
directions at infinity. Also measure the time of a signal
between two stationary endpoints and back. The light is
a ray of the common action, with no independently derived
electromagnetic polarization.

1. For bending use $x=\mu/(b c^2)$ with the asymptotic
   impact parameter $b$. Directly integrate the first
   integral in inverse radius using 55 digits. Cross-check
   with orbit evolution in angle from a free incident
   ray until an outward crossing of inverse radius zero.
   Test $x=10^{-4},0.02,0.1,0.16,0.18$. Use $x=10^{-6}$
   for weak coefficient extraction. Require absolute
   differences below $10^{-9}$ radians, monotone positive
   bending when $g\ge0$ and strict excess over the
   Schwarzschild angle throughout for the reciprocal
   case. The conformal control must give zero.
   Recover the second coefficient to within $10^{-4}$
   after subtracting the leading term at $10^{-6}$.
2. Give a physical comparison using the IAU nominal
   solar parameter and a grazing **asymptotic** impact
   parameter equal to the nominal solar radius. Keep
   this as an exterior extrapolation. Also use a ray
   at twice that parameter. Do not infer a measurement
   through an opaque body. Compare a case at $b=24$
   and $c=1$ with the earlier numerical weak calibration.
3. For the return signal use endpoints $(-D_1,b_0)$
   and $(D_2,b_0)$ in the isotropic plane, with $b_0$
   twice the nominal solar radius. Use
   $(D_1,D_2)/b_0=(20,40)$ and $(100,800)$.
   These are benchmarks with a supplied position
   convention. Find the impact parameter that reaches
   the other endpoint for the direct path. Integrate
   coordinate travel time to each endpoint, subtract
   the flat time and state how to convert to a round
   trip on the emitting clock. Compare an additional
   run with one hundredth the strength at the same
   endpoints. Require relative error below 0.2%
   against the leading delay at solar strength and
   at least a fiftyfold improvement on weakening for
   the nonzero cases. For the conformal control require
   zero coordinate excess and report the clock change
   separately.
4. Independently shoot rays between those endpoints
   using a Cartesian ray equation and fixed endpoint
   positions. At solar strength require coordinate
   delays within $10^{-4}$ of the reference reciprocal
   delay for every case. Include relative root residuals
   and turning points near the critical impact parameter.
   Retain any failure. An angular or timing difference
   in this model does not establish detectability in an
   actual experiment.

## Measurements

[Static factors](../u006/metrics.py) · [Turning points, shooting and delay](ray_checks.py)

~~~sh
.venv/bin/python -m pip install -r experiments/field-requirements.txt
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u007/ray_checks.py all
~~~

Let $y=b/r$ and $y_0=n(x y_0)$ at the outer turn.
For each leg starting at $y_1=b/r_{\rm end}$ integrate

$$
\varphi=\int_{y_1}^{y_0}
 \frac{dy}{\sqrt{n(xy)^2-y^2}},\qquad
ct=b\int_{y_1}^{y_0}\frac{n(xy)^2}{y^2}
 \frac{dy}{\sqrt{n(xy)^2-y^2}} .
$$

Set $y=y_0(1-t^2)$ and evaluate the difference under
the root using the change of log index from its turning
value. This avoids using the earlier weak expansion to
generate the angle. The angle from infinity is twice the
first integral from zero minus $\pi$. A second solver
used $y''=x n n'-y$ in polar angle starting at
$y=0,y'=1$ through the exit crossing. The largest
discrepancy was $7.8\times10^{-15}$ radians.

### Bending from infinity

| $x$ | Conformal | Clock only | Reciprocal | Schwarzschild |
| ---: | ---: | ---: | ---: | ---: |
| 0.0001 | 0 | 0.0002000393 | 0.0004001257 | 0.0004001179 |
| 0.02 | 0 | 0.0416496 | 0.0854459 | 0.0850835 |
| 0.10 | 0 | 0.251969 | 0.610437 | 0.590396 |
| 0.16 | 0 | 0.487731 | 1.699657 | 1.508596 |
| 0.18 | 0 | 0.593651 | 3.410282 | 2.402351 |

All nonzero curves increased. At $x=0.18$, the closest
isotropic radii were respectively 1, 0.78344, 0.44660
and 0.49713 times the impact parameter. Both strong
deflections assume an unobstructed path. The four
second-order coefficients extracted at $10^{-6}$ agreed
with the individual predictions to within 0.000049.
This includes the clock-only prediction $5\pi/4$.

At the [nominal solar parameter and radius](https://www.iau.org/static/resolutions/IAU2015_English.pdf#page=7)
the exterior continuation gives 1.75120200 arcseconds
for the reciprocal branch and 1.75120127 for Schwarzschild,
a difference of **0.730 microarcseconds**. The specified
asymptotic impact at one solar radius would pass slightly
inside a surface there. At twice the nominal radius the
difference is 0.182 microarcseconds. With the
[earlier calibration](../u004/waves.md) and $b=24$ in
grid units, the continuum reciprocal angle is 42.75164
arcseconds and the difference is 0.000435 arcseconds.
The simulated stationary current errors are too large
to resolve that difference on their own.

### Time of flight

Find $b$ by setting the sum of finite-leg angles equal
to $\arctan(D_1/b_0)+\arctan(D_2/b_0)$. The root
residual in this sum was zero at the reported
working precision. The direction of the actual ray
differs slightly from the straight one. A second solver
used coordinate $x$ along the original line of sight,
transverse position $y$ and slope $p=dy/dx$.
Its ray and excess-time equations were

$$
\frac{dp}{dx}=(1+p^2)
 \big(\partial_y\log n-p\partial_x\log n\big),\qquad
c\frac{d\Delta t}{dx}=n\sqrt{1+p^2}-1.
$$

Set the starting height to $b_0$ and adjust the initial
slope until the final height agrees. The normalized
endpoint residual was below $10^{-10}$. Cartesian and
radial times agreed within $4.4\times10^{-13}$ of the
leading reciprocal delay.

For an immediate return, let $T$ be the full coordinate
round trip, $T_0=2(D_1+D_2)/c$. The table gives both
$T-T_0$ and the emitting-clock comparison
$A_1 T-T_0$ in microseconds. The latter includes the
change in the emitter's time standard. Neither is
a fitted spacecraft observable.

| Distances in $b_0$ | Model | $b/b_0$ | Coordinate excess | Clock reading minus $T_0$ |
| --- | --- | ---: | ---: | ---: |
| 20, 40 | Conformal | 1 | 0 | −29.5161 |
| 20, 40 | Clock only | 1.00002832 | 79.5138 | 49.9977 |
| 20, 40 | Reciprocal | 1.00005664 | 159.027092 | 129.511011 |
| 20, 40 | Schwarzschild | 1.00005664 | 159.027084 | 129.511003 |
| 100, 800 | Conformal | 1 | 0 | −88.6544 |
| 100, 800 | Clock only | 1.00018864 | 124.870231 | 36.215825 |
| 100, 800 | Reciprocal | 1.00037720 | 249.736795 | 161.082389 |
| 100, 800 | Schwarzschild | 1.00037720 | 249.736787 | 161.082380 |

The conformal delay was below $10^{-38}$ in units of
$b_0/c$. The leading excess-time approximation was
within $2.93\times10^{-5}$ fractionally for all nonzero
cases. Reducing the strength by 100 improved each
relative error by a factor of 99.96 to 100.00.

**Decision.** All ray and return tests passed.
The calculated excess over Schwarzschild is tiny at
solar scale. Stronger distinctions require a working
compact-body model and the same exterior down to the
observed radii. Continue to [massive motion](../u006/apsides.md).
