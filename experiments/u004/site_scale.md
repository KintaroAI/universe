# U-004c.04 · What would one lost site have to mean physically?

[Clock and strength](../u002/crossings.md) · [Loss and response](exchange.md) · [Original site conventions](../../docs/foundations.md)

## Protocol

Do not rely on a successful charged proton model.
Use a proposed stationary emitter of mass $M$ with
a clock period $P$ in local weak-field space. Treat
one mark terminating in one net loss as the unit.
Keep the reference volume per site, microscopic time
step and measured clock period distinct.

1. Derive what the motion calibration and the integrated
   loss require of the total marks per clock period.
   Compare one net mark per period, $N^2$ per circuit
   from the word rule and a constant multiplier on that
   count. State the remaining free normalization.
2. Test the **extra** hypothesis that a circuit of $N$
   equal local signal steps of length $h$ uses
   $P=Nh/c$ and the same $h$ gives the reference
   volume $h^3$ per ordinary quantum. Can a microscopic
   response of order one per such tick work? Check
   whether a universal line tension would make the
   result independent of winding. V-042 will verify
   finite implications after unit conversion.
3. Impose a speed cap only for the branch interpreting
   $j$ as ordinary number current of quanta moving at
   most $c$ at the unperturbed density. Compare
   $9.8$ m/s², a nominal solar surface and Sirius B
   as weak-field examples. Use separately the ruler
   $r=0.84075$ fm and a reduced proton Compton wavelength
   as possible radii for $P=2\pi r/c$. Use a Planck length
   as an illustrative $h$, without assuming a smallest
   possible length or identifying it from data.
4. Examine the supply constraint on a discrete emitter.
   Compare the literal count rate to the capacity of
   short arms. Preserve failures with co-located sites
   and one-site-per-cell interpretations separately.
   A numerical smallness in SI units alone is no
   objection. Identify which dimensionless requirements
   would have to be explained by the microscopic rule.

## Count per clock and response per microscopic step

For reference volume $v_0$, net ordinary losses $B$ per
measured rest period $P$ and a stationary emitter of mass
$M$, the [weak calibration](exchange.md) requires

$$
B v_0=\frac{4\pi G M P}{\kappa}.
$$

It fixes a **product**. With the same site convention
and response, all bodies need $B/(MP)$ constant. A
universal count per clock period would make $M P$
constant. For the [circulating line](../u002/crossings.md)
of common tension $\mathcal T$, $M c^2=2\mathcal T cP$.
The required count then grows as $P^2$. This is what
the $N^2$ encounters provide for a common step duration.
A single fixed mark per period would fail across different
windings of this branch.

Now assume an elementary causal step $h=c\tau$, one
ordinary site per reference volume $h^3$, $P=N\tau$
and an integer multiplier $m$ on the crossing counts.
Use $B=mN^2$ for the full parameter circuit at zero
mean drift. For a repeated cover the full label circuit
can outlast the period of visible motion. Then

$$
\boxed{\kappa\tau=\frac{4\pi G M}{m c^3 P}
       =\frac{8\pi G\mathcal T}{m c^4}.}
$$

This is dimensionless and independent of the unknown
link length. The second equality needs the line's
energy relation. A common tension would give the same
weak coupling per step for all of its windings.
No known dynamics here has produced its small numerical
value. In particular $\kappa$ converts normalized current
to acceleration. It need not be a collision probability.
An order-one conversion at each step of this candidate
would give a completely different gravity scale.

## Conditional physical scales

Use [CODATA 2022 values](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)
for $G,c,M=m_p$, the proton rms charge radius, reduced
Compton wavelength and Planck length. Take two **trial**
radii for a stationary circular source, $P=2\pi r/c$.
The charge radius need not be a geometrical radius.
The two tests are not constraints measured independently
on a physical ring.

| Assumed $r$ | $P$ in seconds | $\mathcal T$ in N | $\kappa\tau$ at $m=1$ | $\kappa$ per second if $h=\ell_P$ |
| --- | ---: | ---: | ---: | ---: |
| 0.84075 fm | 1.7621e−23 | 14,229 | 2.955e−39 | 54,807 |
| 0.210309 fm | 4.4077e−24 | 56,882 | 1.181e−38 | 219,101 |

For $m=8$ divide the last two columns by eight.
The [eight-mark repair](quiet_fold.md) concerns a
specific variation of outlet positions. It does not
require every ring and grid to use eight.

### Speed and supply

In the weak stationary branch with unperturbed
number density, suppose ordinary transport is limited
to $|j|\le c$. A reference acceleration $g_{\rm ext}$
requires $\kappa\ge g_{\rm ext}/c$. This adds

$$
h\le \frac{4\pi G M}{m c P\,g_{\rm ext}},\qquad
N\ge \frac{m c^2 P^2 g_{\rm ext}}{4\pi G M}.
$$

These formulas use $g_{\rm ext}$ estimated in the weak
field, with no redshift correction to the reference units.
Use a near-Earth example, the
[IAU nominal solar parameter and radius](https://www.iau.org/static/resolutions/IAU2015_English.pdf#page=7)
and [Bond et al.'s mass and radius for Sirius B](https://arxiv.org/pdf/1703.10625#page=15),
$1.018$ and $0.008098$ in solar units. The latter
two accelerations are $GM_\star/R_\star^2$ from those
inputs. Accuracy of the weak exterior approximation
is sufficient for these scale comparisons. For the
larger trial radius and one mark per encounter,

| Reference | $g_{\rm ext}$ in m/s² | $h$ upper bound in m | $N$ lower bound | Alternative $v_0^{1/3}$ upper bound, one loss per **period** |
| --- | ---: | ---: | ---: | ---: |
| Near Earth | 9.8 | 2.71e−23 | 1.95e8 | 9.11e−18 |
| Solar | 274.2 | 9.68e−25 | 5.45e9 | 3.00e−18 |
| Sirius B | 4.26e6 | 6.24e−29 | 8.47e13 | 1.20e−19 |

The smaller trial radius still requires about
$5.30\times10^{12}$ links with the last speed check.
The last column uses only the first product equation
with $B=1$. A model in which a graph link and a volume
quantum have independent scales need not satisfy the
middle two columns.

There is also an inlet bottleneck. In a simple cubic
array of singly occupied cells let the $N$ stations
occupy distinct cells of a closed axial cycle and
erase $mN$ ordinary quanta inside those cells each step.
If at most one quantum crosses each external link per
step, the available inlet count is at most $6N-2E$
where $E\ge N$ counts internal adjacencies. Without
drawing down stored ordinary space, $m\le4$ is
necessary. Extra self contacts lower the budget.
Moving the terminal collisions off the cycle changes
the enclosing cut. An actual radius-one cloud must
include those cells when checking supply.

The [adjacency prototype](../u002/crossing_graph.md)
uses entire prepared paths. Each dispatch at length
$d$ uses $4(d-1)$ transfer operations plus one erasure.
At one elementary change per arm per causal step it
cannot deliver once per step. Pipelining, an independent
clock, more carriers, or co-located cells would change
this check. The graph experiments counted events and
did not supply this throughput.

## Could the rest mass just count the stored ordinary sites?

Add a stronger optional assumption. Identify the wave
normalization $\rho=\kappa^2/(4\pi G)$ from
[the momentum test](exchange.md) with ordinary mass
density. Each ordinary site has mass $\mu_0=\rho h^3$.
The above budget then gives

$$
m N\mu_0=(\kappa\tau)M .
$$

If mass were simply that of stored ordinary sites,
one would need **at least** $m/(\kappa\tau)$ of them
per station. At the larger radius and $m=1$ this is
$3.38\times10^{38}$, regardless of $h$. Tens of vertices
encoding a step cannot do this by ordinary rest mass.
Energy in a different form could have different inertia.

For an even stronger diagnostic, permit storage in a
whole ball of radius $r$ at this same density with no
overlap. With $P=2\pi r/c$,

$$
1\le\frac{4\pi r^3\rho}{3M}
=\frac{4G M r}{3m^2 c^2 h^2},
\qquad
\frac{h}{\ell_P}\le\frac{2}{\sqrt3\,m}
               \sqrt{\frac r{\hbar/(M c)}} .
$$

For $m=1$ the upper bounds are 2.309 and 1.155 Planck
lengths respectively. This is **not** a prediction of
a Planck lattice. It reuses the input proton scales,
identifies a wave coefficient with mass density and
assumes a specific packing, count and clock law. The
[failed drag test](exchange.md) already disfavors
ordinary momentum capture with that density. If the
core is made of a pattern's energy or allows multiple
quanta in the same physical volume, this packing bound
does not follow.

## Checks and decision

[Scale calculation](check_scale.py) · [Finite budget proofs](../../verification/Universe/Site.lean)

~~~sh
.venv/bin/python experiments/u004/check_scale.py
~~~

Five symbolic identities, both radii, two multipliers,
three acceleration scales and four independently chosen
link counts passed. Lean checks the product cancellation,
the storage inequalities over rationals and the integer
inlet bound under the indicated hypotheses.

**Decision.** A universal word tension could explain
mass proportionality, with an extremely small response
per microscopic step. Drop the identification of the
mass of a short list of stations with the stored mass
of the same number of ordinary sites. Preserve separate
volume and signal conventions as alternatives. Next test
whether the [long-range scalar itself](../u006/exterior.md)
survives benchmark comparisons regardless of the core.
