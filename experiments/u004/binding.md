# U-004b.04 · Does a bound body consume in proportion to its mass?

[Composition problem](composition.md) · [Field and matter ledger](local_budget.md) · [Static comparison](../u006/exterior.md)

## Protocol before the calculation

Prescribe stationary, isolated, supported matter in
the common-unit family, including its supporting
structure and the energy of its own gravitational
field. Take the equilibrium field to vanish at infinity.
Require a finite total energy and no surface forces
there. Keep local time and length laws fixed, with
$g=1$ the main case and $g=-1,0$ controls.

1. Compute the active mass independently via distant
   field strength and total energy. Test a scaling
   perturbation and the stress balance, allowing pressure.
   Predict equality for fully relaxed stationary
   objects. Drop pressure, omit the field energy and
   hold the material at a coordinate radius by an
   external support as separate controls.
2. Test a self-supporting spherical shell of material
   with specified rest energy as a function of physical
   area, including a positive stiffness. Solve for
   potential and equilibrium radius. Include deformed
   configurations away from force balance. Reserve a
   second energy function and at least three different
   compactness values. Check the perturbative mass
   defect against the weak spherical self energy.
3. Keep integrated mechanical yield distinct from a
   monotone local yield everywhere. Check when
   stresses can make a required local rate negative.
   Identify what a microscopic implementation must
   count. Do not infer inertia or orbital universality
   from stationary mass alone.
4. Use exact algebra, a finite formal implication
   and independent high-precision energy minimization.
   Require relative agreement better than $10^{-12}$
   at equilibrium and preserve any failures. No random
   samples. Follow with a slow translational test.

## Distant strength including pressure

Use the matter action in its local metric, now for
a body with internal stresses. Let $m$ be its integrated
matter energy in distant units, $P$ the corresponding
integral of the spatial stress trace (compression
positive) and $f$ the static scalar gradient energy.
For local orthonormal energy density $\rho$ and
principal pressures $p_i$ the common weight in the
first two integrals is $A B^3 d^3x$. We use energy
units throughout, so a mass equals the corresponding
energy divided by $c^2$.

The temporal part of the metric variation gives the
energy term, and the three spatial variations give
$g$ times the stresses. Equivalently, increasing local
length units by $d\log B$ lowers the energy of a
compressed sample by its pressure trace times the
change. Thus the matter source from
[the action](local_budget.md) integrates to $m+gP$.
A local yield based only on rest-number density would
lose this stress term.

Multiplying the static field equation by the volume
element and integrating gives the active energy $Y$,

$$
\begin{aligned}
f &= \frac{c^4}{8\pi G}\int K_s |\nabla U|^2\,d^3x,\\
Y &= -\frac{c^4}{4\pi G}\lim_{r\to\infty}
      \int_{S_r} K_s\nabla U\cdot d\mathbf S\\
  &= m+gP-(g-1)f .
\end{aligned}
$$

This follows from $K_s'=(g-1)K_s$. In a spherical
vacuum $W=\int_0^U\sqrt{K_s}\,du=GY/(rc^4)$.
The inferred Kepler parameter is $GY/c^2$. For
$g=1$ the total stationary net loss in the original
ledger is exactly $qY/c^2$.

### A second relation from spatial balance

Translation symmetry gives divergence-free total
momentum flux in a stationary solution, including
all supports. Its integral vanishes component by
component. To see this, integrate the divergence
of $x_i$ times each conserved row. The outer boundary
term is $O(1/r)$ since the field stress falls as
$r^{-4}$. This step is related to
[Laue's stress argument](https://arxiv.org/abs/1808.09320).
Only spatial translations and decay were used.
Global boost symmetry of the scalar action would
be a much stronger assumption.

The static field stress in coordinate units is

$$
\frac{c^4 K_s}{4\pi G}
\left(\partial_i U\,\partial_j U-
               \tfrac12\delta_{ij}|\nabla U|^2\right).
$$

Its integrated trace is $-f$. Hence $P=f$. For an
equivalent scaling check, stretch the matter and
the field profile together by a factor $\lambda$.
Field energy scales as $\lambda$ and the matter
variation at unity is $-P$, giving the same stationary
condition. Combining the two readings yields

$$
Y-(m+f)=g(P-f),\qquad Y_{\rm equilibrium}=m+f.
$$

For example, dropping the pressure while retaining
the same force-balanced matter shifts the active
answer by $-g f$. Omitting the field energy lowers
the total by $f$. At $g=0$ the exterior strength
equals total energy even without this stress identity
if the static field equation alone holds. An external
support that is left out of the count can break
the comparison at other slopes.

### Where the microscopic prescription still fails

The sign of the matter variation is local. At $g=1$
it requires $\rho+\sum p_i\ge0$ wherever only
consumption is allowed. Tension along a pure string
can give zero. A static pure-tension surface with
two principal stresses each equal to $-\rho$ would
require a negative rate on that material, even with
nonnegative energy. A complete source may include
compensating positive stresses elsewhere. The
integrated result supplies no local positivity
guarantee. A microscopic account in such cases needs
creation as well as removal, or an explicit rule
for sharing the rate among constituents.

## Elastic shell

Take the natural proper radius $R_0$ and unstretched
rest energy $E_0$ as units. Define the dimensionless
coupling $k=GE_0/(R_0c^4)$. A uniform shell at coordinate
radius $R=e^x$ has field $u$ on its surface and
inside. Outside, the harmonic variable is $R W(u)/r$.
Denote its surface value by $w=W(u)$. Integrating the
field energy directly gives

$$
m=e^{-u} h(x+g u),\quad f=\frac{R w^2}{2k},\quad
P=-e^{-u}h'(x+g u),\quad Y=\frac{R w}{k}.
$$

The elastic law $h(y)$ is the rest energy at log
proper radius $y$, hence also a function of proper
area. Vary $x$ with $u$ fixed and recover $P=f$.
Vary $u$ with $x$ fixed, using $W'=1+(g-1)W/2$.
The second stationarity condition becomes

$$
2 f+(g-1) w f=(m+gP)w .
$$

In particular $f/Y=w/2$ and $(2-w)P=m w$ at a
relaxed solution of positive strength. This holds
for each tested elastic law. For a smooth minimum
$h(0)=1,h'(0)=0,h''(0)>0$ and small $k$,
$u=k+O(k^2)$ and $x=O(k)$, so
$Y=1-k/2+O(k^2)$. Restoring dimensions, the first
change is the Newtonian shell self energy
$-G(E_0/c^2)^2/(2R_0)$. The scalar gradient energy
is positive. The reduction of the matter energy
is twice that gradient cost to first order.

## Checks

[V-043](../../verification/Universe/Binding.lean)
checks the algebraic implications over rationals.
Stress balance, smooth variations and equilibrium are
separate assumptions. [Numerical controls](check_binding.py)
solve for a stationary point of $m+f$ by high-precision
differentiation, check positive curvature in both
variables, then measure the exterior and integrate
the gradient energy. This tests radial and field
variations only. Shape stability is open.

~~~sh
.venv/bin/python experiments/u004/check_binding.py simple
.venv/bin/python experiments/u004/check_binding.py reserve
~~~

The primary example used $h=1+y^2$ at $g=1$.

| $k$ | Coordinate radius | Surface $u$ | $Y$ | $f$ |
| ---: | ---: | ---: | ---: | ---: |
| $10^{-8}$ | 0.9999999875 | 0.0000000100 | 0.9999999950 | 0.0000000050 |
| 0.02 | 0.974882 | 0.020310 | 0.989974 | 0.010053 |
| 0.10 | 0.871295 | 0.108945 | 0.949232 | 0.051707 |

The reserved calculation used both this law and
$1+3(\cosh 2y-1)/8$ at $g=-1,0,1$ with
$k=10^{-9},0.001,0.04,0.12$. All 27 equilibrium
checks passed, including $Y/(m+f)$ within $10^{-30}$
of one and the weak binding limit. Forcing $R=1$
while relaxing the field left a nonzero residual for
every $g\ne0$, with $Y-(m+f)=-0.17597$ in the last
primary case. The measured residuals all matched
$g(P-f)$. Including any holding apparatus would require
its own matter and field solution.

**Decision.** The stationary comparison survives for
a relaxed, closed body. This addresses part of the
binding problem without fitting separate constituents.
Now [test the kinetic coefficient](inertia.md) of the
same configurations.
