# U-004b.06 · Preferred motion and rotation

[Inertia prediction](inertia.md) · [Spherical limit](../u006/exterior.md)

## Protocol

Work to first post-Newtonian order in the near
zone of arbitrary weak perfect-fluid sources. Use
a locally measured rest density and the standard
coordinate convention of [Will, Box 2](https://arxiv.org/pdf/1403.7377#page=30).
Begin in the preferred frame. Disallow fitted
PPN parameters. Keep $g$ symbolic and separate
the speed of the scalar as a diagnostic change.

1. Determine all ten parameters by matching the
   full weak metric in the preferred frame. Include
   pressure, internal energy, corrections to measured
   volume, the field gradient contribution and
   retardation. Make the time transformation explicit.
   Check the remaining terms by transforming to a
   slowly translating system. Verify against one
   uniformly moving source before imposing the
   conventional time coordinate.
2. Predict $\eta_N=4(1+g)$ when propagation speeds
   agree. Compare the control with altered field speed
   by a second calculation using the weak inertia
   of a shell. Ask if any positive kinetic coefficient
   preserves the static reciprocal tests and restores
   universal acceleration.
3. Test for the leading response odd in the rotation
   of a steady mass current. Compare the predicted
   dragging and the geodetic term for a gyroscope
   with Gravity Probe B. Keep possible preferred
   translation terms and rotation reversal distinct.
   Identify the missing term in the weak field.
4. Use exact coefficient checks for arbitrary slopes,
   an independently moving point and held-out rational
   controls. Reject a parameter assignment failing any
   coefficient. If the moving model fails, keep its static
   predictions and determine the minimum additional
   current response that repairs these tests.

## Near-zone solution

Use $G=c=1$ in this derivation, $s=c^2/c_s^2$ before
setting units, and the preferred frame first. The
shared-speed branch has $s=1$. In the notation of
[the static comparison](../u006/exterior.md), use
$U$ for the scalar, $W=\int_0^U\sqrt{K_s}\,du$
for its harmonic variable and $N$ for the Newtonian
potential. Write $P[f]=\int f(\mathbf y)/r\,d^3 y$,
$r=|\mathbf x-\mathbf y|$ and
$\mathbf n=(\mathbf x-\mathbf y)/r$. Time derivatives
count one small velocity more than spatial ones.

Use a perfect fluid with proper rest mass density
$\rho$, specific internal energy $\Pi$, pressure $p$
and coordinate velocity $\mathbf v$. At the order
needed the source of $W$ in the field equation is

$$
\begin{aligned}
J_W &= \frac{A B^3}{\sqrt{K_s}}
    (\mathcal E_{\rm lab}+g\,\mathrm{tr}\,\sigma_{\rm lab}),\\
&=\rho\left[1+\Pi+(1+g)v^2+\tfrac{5g-1}{2}N\right]
    +3g p +O(\rho v^4).
\end{aligned}
$$

Lab quantities here are local orthonormal densities
in the preferred frame. In that frame a boost of a
perfect fluid gives energy
$[\rho(1+\Pi)+p]\Gamma^2-p$
and trace $[\rho(1+\Pi)+p]\Gamma^2 b^2+3p$,
where $b=Bv/A$. The derivative of $W$ accounts for
the gradient term of [the scalar equation](local_budget.md).
The leading wave operator on $W$ is $s\partial_t^2-\Delta$.
The changes in its time coefficient and the quadratic
temporal term are of higher order here.

Define
$N=P[\rho]$,
$(\Phi_1,\Phi_2,\Phi_3,\Phi_4)
=(P[\rho v^2],P[\rho N],P[\rho\Pi],P[p])$ and
$\chi=-\int \rho(\mathbf y)r\,d^3y$.
The retarded expansion in the near zone gives

$$
W=N+(1+g)\Phi_1+\tfrac{5g-1}{2}\Phi_2+
\Phi_3+3g\Phi_4-\tfrac{s}{2}\chi_{tt}+O(v^5).
$$

The first time derivative of integrated leading
density vanishes by Newtonian mass conservation.
The next term also follows from $\Delta\chi=-2N$.
One may verify its sign on a uniformly moving
point with negligible self field. For fixed
instantaneous distance and direction, the leading
Green function times the exact matter strength
has factor

$$
\frac{1+gv^2}{\sqrt{1-v^2}}\,
\frac{1}{\sqrt{1-s[v^2-(\mathbf n\cdot\mathbf v)^2]}}.
$$

The last factor is the [uniform-motion response](moving.md).
Use the proper density of the point, which integrates
to its rest mass divided by $\Gamma$ in the flat
limit. The series above gives the same terms of
order $v^2$ before transforming the time coordinate.

## Ten parameters

Use $g_{00}=-A^2$, $g_{0i}=0$, $g_{ij}=B^2\delta_{ij}$
in the original coordinates. Since
$U=W-(g-1)W^2/4+\cdots$, the quadratic coefficient
of $N$ in $g_{00}$ is $-(g+3)/2$.
Remove $-s\chi_{tt}$ from $g_{00}$ with an infinitesimal
coordinate change $\delta x^\mu=\xi^\mu$, using
$\xi_0=-s\chi_t/2$ and
$\delta g_{\mu\nu}=-\partial_\mu\xi_\nu-\partial_\nu\xi_\mu$
at this order. For clarity define

$$
V_i=P[\rho v_i],\qquad W_i=P[\rho n_i(\mathbf n\cdot\mathbf v)],
\qquad N_{ij}=P[\rho n_i n_j].
$$

The subscripted $W_i$ are conventional vector
potentials. Leading continuity gives
$\chi_{ti}=V_i-W_i$, and $\chi_{ij}=-N\delta_{ij}+N_{ij}$.
The standard-gauge result is

$$
\begin{aligned}
g_{00}&=-1+2N-\tfrac{g+3}{2}N^2+
       2(1+g)\Phi_1+(5g-1)\Phi_2+2\Phi_3+6g\Phi_4,\\
g_{0i}&=\tfrac{s}{2}(V_i-W_i),\\
g_{ij}&=(1+2gN)\delta_{ij}.
\end{aligned}
$$

Orders above $v^4,v^3,v^2$ respectively are suppressed.
Matching [the ten PPN coefficients](https://arxiv.org/pdf/1403.7377#page=31)
gives the unique solution for arbitrary fluids,

$$
\gamma=g,\qquad\beta=(g+3)/4,\qquad
\alpha_1=-4(1+g),\qquad\alpha_2=s-1,\qquad
\xi=\alpha_3=\zeta_1=\zeta_2=\zeta_3=\zeta_4=0.
$$

In particular the time transformation introduces
a gradient. It cannot supply a stationary curl.

### A moving observer

As a separate consistency check, take the new
coordinates to translate with velocity $\mathbf w$
relative to the preferred frame, using the asymptotic
Lorentz transformation. Adapt the standard gauge again
in the new system. At the order needed the old $V_i$
changes by $w_i N$, the old $W_i$ by $N_{ij}w_j$,
and the old $\Phi_1$ by $2\mathbf w\cdot\mathbf V+w^2N$,
relative to the corresponding new potentials.
The change of the old Newtonian potential is

$$
\delta N=-\tfrac12 w^2N+\tfrac12 w_i w_jN_{ij}
    -\mathbf w\cdot(\mathbf V-\mathbf W).
$$

For this formula take the observation event as the
origin. The old equal-time slice samples matter at
new time $\mathbf w\cdot(\mathbf x-\mathbf y)$.
The volume changes by $1-w^2/2$, the reciprocal
distance by $1+(\mathbf w\cdot\mathbf n)^2/2$, and
integrating the density derivative by parts supplies
the last term.

Transform the metric as a tensor, retaining the
mixing with $g_{0i}$ and the spatial part. A residual
time transformation
$\xi_0=(s-2)\mathbf w\cdot\nabla\chi/2$
cancels the remaining $\mathbf w\cdot(\mathbf V-\mathbf W)$
term in $g_{00}$. The resulting additions are

$$
\begin{aligned}
\delta g_{00}
 &=-(\alpha_1-\alpha_2)w^2N
   -\alpha_2 w_i w_jN_{ij}-\alpha_1\mathbf w\cdot\mathbf V,\\
\delta g_{0i}
 &=-\tfrac12(\alpha_1-2\alpha_2)w_iN-\alpha_2 w_jN_{ij}.
\end{aligned}
$$

These independent coefficients match the preferred
frame assignment. The observable terms from relative
motion cannot in general be transformed away.

## Three failures with one cause

**Self binding.** The [general Nordtvedt combination](https://arxiv.org/pdf/1403.7377#page=46)
reduces here to

$$
\eta_N=4\beta-\gamma-3-\alpha_1+\tfrac23\alpha_2
     =4(1+g)+\tfrac23(s-1).
$$

This recovers the independently calculated
[inertial result](inertia.md). With a changed field
speed the translating shell's field kinetic term
acquires the factor $s$. Its weak shift is
$2(s-1)f/3$, also in agreement. At $g=1$ even
$s\to0$ leaves $\eta_N\to22/3$. Cancellation would
require $s=-11$, a negative temporal coefficient.
This would still leave the wrong $\alpha_1$.

**Preferred motion.** At $g=1$, $\alpha_1=-8$.
For scale, [the LAGEOS and LAGEOS II test](https://pubmed.ncbi.nlm.nih.gov/42606489/)
reports a constraint of order $2\times10^{-5}$ for
a preferred frame aligned with the cosmic microwave
background. That frame identification is additional
physical input. The prediction of a large intrinsic
coefficient does not specify our velocity relative
to a graph.

**Rotation.** For a stationary mass current with
time-independent density, $V_i-W_i=0$. There is
no spin-odd metric term to this order. More directly,
reversing a steady rotation leaves the scalar energy
and pressure trace unchanged. The scalar metric
cannot distinguish the two senses. The gyroscope
[spin coupling](https://arxiv.org/pdf/1403.7377#page=50)
relative to GR is $(1+\gamma+\alpha_1/4)/2=0$.
The [geodetic factor](https://arxiv.org/pdf/1403.7377#page=51)
is $(1+2\gamma)/3=1$ for $g=1$.

| Drift in milliarcseconds per year | GR reference | Reciprocal scalar component | Gravity Probe B |
| --- | ---: | ---: | ---: |
| Geodetic | −6606.1 | −6606.1 | $-6601.8\pm18.3$ |
| Frame dragging | −39.2 | 0 | $-37.2\pm7.2$ |

Values and GR reference from
[Everitt et al.](https://arxiv.org/abs/1105.3456).
The scalar column isolates the two effects in a
frame at rest with the central body and medium.
Preferred translation can also perturb a real
trajectory. The measured data have not been refitted
for all such terms, and Earth was never spin-reversed.
These are coefficient comparisons. The independent
failure in the self-energy coefficient remains even
with zero velocity relative to the medium.

## Checks

[Symbolic coefficient solver](check_moving_metric.py)

~~~sh
.venv/bin/python experiments/u004/check_moving_metric.py primary
.venv/bin/python experiments/u004/check_moving_metric.py reserve
~~~

Initial symbolic equality checks compared differently
expanded expressions and left a removable denominator
at $g=1$. Expanding the difference and cancelling the
common factors before substitution fixed the checks.
The ten-parameter system then had one solution, with
zero residuals. The moving point, all terms in the
boosted comparison and 15 reserved pairs of slopes
and positive speed ratios passed.

**Decision.** A single scalar coupled through this
action fails the required dynamical tests. Changing
its speed cannot solve the problem. Keep the
observationally supported weak static coefficients
as targets. Examine the [radiative prediction](binary.md)
and compare with a new response to momentum.
