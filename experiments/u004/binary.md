# U-004b.07 · How much energy does the scalar carry away?

[Common action](../u005/shell_units.md) · [Energy flux](local_budget.md) · [Moving bodies](moving_metric.md)

## Protocol and discrepancy to resolve

Use well-separated, weakly self-bound bodies with
negligible spin and internal sensitivities. Prescribe
Newtonian Kepler orbits in the preferred center-of-mass
frame. The leading energy balance should use the same
Newtonian strength and wave flux as the earlier static
calibration. No extra free coefficient. Work at shared
speed $c_s=c$. Compare $g=1$ with $g=-1,0$ and keep
the power through the first nonzero order in orbital
speed over light speed. Label finite-speed extrapolations
and any comparison with neutron stars separately.

1. Check the normalization of
   [Ibison, Eqs. 38–53](https://arxiv.org/pdf/astro-ph/0302273#page=20).
   At face value the prefactor doubles between Eqs. 41
   and 43 while the field symbol remains the same.
   Test the zero-frequency term, then compute the
   power from the action and outgoing waves. Resolve
   the competing circular predictions of $1/6$ and
   $2/3$ of the leading GR result. Never change the
   source for radiation independently of the static
   source.
2. Include the variation of the integrated source
   and the quadrupole trace for eccentric motion.
   Identify which terms enter at the same order.
   Check equal and unequal masses. Predict no dipole
   at leading universal charge and a positive
   eccentricity contribution from a varying effective
   monopole. Compare with dropping velocity and
   potential terms, and with reversing the sign of
   their time-dependent sum. Distinguish total from
   directional power.
3. Integrate exact emission times for the prescribed
   sources, retaining the full propagation phases
   without a multipole expansion. Use the weak source
   through relative order $v^2/c^2$. Take the small
   speed limit at fixed geometry. Check angular and
   time convergence. Primary $e=0,0.3$, equal masses,
   $g=1$. Reserve $e=0.088,0.6$, a 1:3 mass ratio
   and both control slopes. Require relative error
   below $10^{-5}$ in extrapolated total power and
   reject a normalization that fails the static check.
4. Compare with the Peters–Mathews flux scale and
   the Double Pulsar ratio with explicit assumptions.
   Identify at least one polarization or dynamical
   test independent of strong gravitational self
   binding. Strong compact objects need their own
   equations, including possible dipoles.

## Fix the normalization at rest

Let $W=\int_0^U\sqrt{K_s}\,du$ again. Write $R$
for observer distance, $\mathbf n$ for direction
from source to observer and $t_*=t-R/c$.
The weak equation and its static normalization fix

$$
W_{\rm far}=\frac{G}{c^2 R}\int
  \rho_{\rm eff}(\mathbf x,t_*+\mathbf n\cdot\mathbf x/c)\,d^3 x .
$$

Here $\rho_{\rm eff}$ is in mass units. The leading
outgoing energy flux from the [same action](local_budget.md)
is $c^3\dot W^2/(4\pi G)$. A static point source
must return $GM/(Rc^2)$, already fixed by the
[exterior](../u006/exterior.md). Doubling the whole
integral breaks that check.

The reciprocal action coincides with the scalar
and particle terms in [Ibison, Eq. 38](https://arxiv.org/pdf/astro-ph/0302273#page=20)
on setting $K=e^{2U}$. We inspected the displayed
equations directly in arXiv v3. In that document
$\phi=(K-1)/2$ to the order used. Eq. 41 has the
same Green function normalization used here, but
[Eq. 43](https://arxiv.org/pdf/astro-ph/0302273#page=21)
has $2G$ in place of $G$, including the zeroth
term of the Taylor expansion. We cannot reproduce
this change. It doubles the field used in Eq. 44.
[The energy density in Eq. 45](https://arxiv.org/pdf/astro-ph/0302273#page=22)
agrees with the action without a compensating change
in normalization. The discrepancy alone changes
circular power by a factor of four. Eccentric orbits
also require an integrated source correction.

## The same order contains two terms

For point masses $m_a$ neglecting self fields, vary
the particle action with respect to $W$. The weight of
each position delta function is

$$
m_a\left[1+(g+\tfrac12)v_a^2/c^2-
                    \tfrac12(1+g)U_a\right]
$$

through relative order $v^2/c^2$. Here $U_a$ is due
to the **other** body. The field redefinition put the
spatial field term into canonical form. Corrections
from nonlinear time derivatives contain an additional
factor of order $v^2/c^2$ beyond the retained source
correction in the near zone. We use the leading
slow-motion radiation expansion with outgoing boundary
condition and no independently incoming wave.

Let $M=m_1+m_2$, $\mu=m_1m_2/M$, $\mathbf r$ the
relative position, $T$ the orbital kinetic energy,
$B=GM\mu/r$ the magnitude of binding potential energy
and $E=T-B$ the constant Newtonian orbital energy.
The integrated source is then

$$
M+\frac{(2g+1)T-(1+g)B}{c^2}
=M+\frac{(2g+1)E+gB}{c^2}.
$$

The Newtonian dipole is constant in the specified
center-of-mass frame. The quadratic retardation term
is $n_i n_j\ddot I_{ij}/(2c^2)$ where $I_{ij}=\mu r_i r_j$.
Using Newton's equation gives
$\mathrm{tr}\,\ddot I=4T-2B=4E+2B$. Thus with
$Q=I-\mathbf 1\,\mathrm{tr}(I)/3$,

$$
\dot W_{\rm far}=\frac{G}{Rc^4}
 \left[(g+\tfrac13)\dot B+
                  \tfrac12 n_i n_j\dddot Q_{ij}\right].
$$

The trace has been included exactly once. This derivation
requires universal weak masses on both sides of the
Newtonian force. For a strongly self-gravitating body
an anomalous ratio of active to inertial mass could
introduce a dipole already at a lower velocity order.

The angular average of $(\mathbf n^t D\mathbf n)^2$
for a symmetric trace-free matrix $D$ is
$2\,\mathrm{tr}(D^2)/15$. The cross term with the
isotropic part vanishes. The result is

$$
P_s=\frac{G}{c^5}\left[(g+\tfrac13)^2\dot B^2+
                   \tfrac1{30}\dddot Q_{ij}\dddot Q_{ij}\right].
$$

The leading [tensor quadrupole formula](https://link.springer.com/article/10.12942/lrr-2014-2)
has coefficient $1/5$ for the same quadrupole square.
Thus the circular prediction for **every** $g$ here
is **one sixth** of GR. At $g=-1$ this agrees with
[the Nordström circular result](https://relativity.phys.lsu.edu/postdocs/tgarrett/nord_num.pdf).
The scalar pattern is also different. A face-on
circular observer gets zero time-varying leading
scalar field. The integrated power is nonzero.

### Eccentricity

Let $a,e$ be the relative Kepler elements, $f$ true
anomaly. Then $r=a(1-e^2)/(1+e\cos f)$,
$\dot r=\sqrt{GM/[a(1-e^2)]}\,e\sin f$
and $dt\propto r^2df$. Averaging $\dot B^2$ adds
the factor $e^2/2+e^4/8$ from the integral of
$e^2\sin^2 f(1+e\cos f)^2$. With

$$
D=\frac{G^4 M^3\mu^2}{a^5 c^5(1-e^2)^{7/2}},
\qquad F=1+\frac{73e^2}{24}+\frac{37e^4}{96},
$$

the [Peters–Mathews reference](https://luth.obspm.fr/IHP06/lectures/blanchet/Blanchet_Part1.pdf#page=12)
is $\langle P_{\rm GR}\rangle=(32/5)DF$. The ratio
of averages is

$$
\frac{\langle P_s\rangle}{\langle P_{\rm GR}\rangle}=
 \frac16+\frac5{32}\,(g+\tfrac13)^2
                       \frac{e^2/2+e^4/8}{F}.
$$

The special slope $g=-1/3$ cancels the variable
isotropic amplitude. This is also the choice making
$K_t$ constant. Neither change fixes the quadrupole
normalization.

## Independent propagation check

[Angular and orbital algebra](check_binary.py) · [Emission-time integration](retarded_binary.py)

~~~sh
.venv/bin/python experiments/u004/check_binary.py
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u004/retarded_binary.py primary
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u004/retarded_binary.py reserve
~~~

Use NumPy 2.4.2, Python 3.12 and the pinned symbolic
checks. In units of semimajor axis, total mass and
inverse mean motion, define $b=\sqrt{GM/(ac^2)}$.
For **each mass and observation direction separately**,
solve for the eccentric anomaly $u$ of emission at
given observation phase $t_*$,

$$
t_* = u-e\sin u-b\,\mathbf n\cdot\mathbf x_a(u).
$$

Multiply its specified weak weight by
$(1-e\cos u)/(dt_*/du)$ from the delta function,
differentiate the result in observer time, sum the
two amplitudes and square. There is no expansion of
the phase in this computation. It checks the leading
weak prediction with prescribed orbits. The finite
$b$ values do not predict the full higher orders.

Use $b=0.016,0.008,0.004$ and extrapolate the
angularly averaged power ratio as a quadratic in
$b^2$. Opposite viewing directions ensure an even
average. Refine the last integration from 10 to
16 polar nodes, 16 to 36 azimuths and 256 to 512
observation phases. The largest change in any entry
of the normalized quadratic form was below
$4.2\times10^{-14}$. The maximum relative extrapolation
error over all 33 source and slope tests was
$1.70\times10^{-11}$. The symbolic test separately
reproduced both eccentric averages.

| $e$ | Mass ratio | $g$ | Power ratio at $b=0.016$ | Extrapolation |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 1 | 0.166650 | 0.166667 |
| 0.3 | 1 | 1 | 0.176673 | 0.176676 |
| 0 | 1/3 | 1 | 0.166685 | 0.166667 |
| 0.088 | 1/3 | 1 | 0.167743 | 0.167719 |
| 0.6 | 1/3 | 1 | 0.192349 | 0.192075 |
| 0.6 | 1/3 | 0 | 0.168376 | 0.168255 |
| 0.6 | 1/3 | −1 | 0.173034 | 0.173019 |

At $e=0.6$, dropping both weight corrections gave
0.168255. Reversing both gave 0.173019. The latter
case has the same squared amplitude along the pole
as the reciprocal solution, but a different
angularly integrated result. All circular checks
gave zero polar power and an orbital-plane intensity
of $5/16$ of the **sky-averaged** GR standard.

## Physical scale and decision

At $e=0.088$ continuing the reciprocal weak
prediction to the same masses and Newtonian orbital
energy would give about 16.77% of the leading GR
decay. [Kramer et al., Eq. 48](https://arxiv.org/pdf/2112.06795#page=23)
report $0.999963(63)$ for the Double Pulsar's
inferred gravitational-wave contribution to period
decay relative to their GR prediction. This is a
large mismatch under that continuation. A realistic
comparison would require computing strong-field
stars in this model, their inertia, possible dipole
charge, and re-estimating masses and timing parameters.
No such fit is claimed.

**Decision.** The weak scalar fails to supply
the tensor power, even if its static and rotation
tests could be repaired. A test independent of
stellar structure is [wave polarization](../u007/polarization.md).
