# U-002c.03 · Can a local crossing emit the correct count?

[Normal modes](loop_shape.md) · [Matter target](../u004/local_budget.md) · [Inventory at launch](../u003/emission.md)

## Protocol

Use the exact [free chiral string construction](https://arxiv.org/pdf/astro-ph/0004410#page=3)
as a reference. Work in local units with $c=1$ and
negligible self fields. Try to replace the smooth
internal phase by two directed cyclic lists of local steps.

1. Derive a spacetime cell rule by varying the induced
   action under the reciprocal scalar response. Require
   nonnegative strength and check what part of the rule
   can be inferred from the moving composite target alone.
   Derive a bound on inertia at fixed net phase change.
   Try to remove the phase angle as a stored variable.
2. Build a synchronous local step on a prepared cycle
   embedded in three dimensions. Use integer directions
   along axes and compare one or more extra direction sets.
   Predict the total mass rate from counts at each crossing.
   Require exact closure up to translation after one circuit,
   including in asymmetric examples. Include a control
   moving with nonzero mean drift and a control with
   warped directions. Test whether a unit count per
   collision suffices without angular dependence.
3. Use exact arithmetic, enumerate short histories and
   compare stepped states to a separate solution built by
   cumulative sums. Test a finite homogeneity condition
   under subdivision. Check the source with the momentum
   and mass of the loop at rest and in motion. Distinguish
   a dressed moving ground state from a general drifting
   excited loop. Before opening larger cases freeze
   the directions, lengths, controls and verdicts.
4. The geometric winding, directed cycle, distinction
   between the two step types and timing are costs. Test
   whether simple local splits and mergers can carry the
   crossing without external labels. Connect the yield
   to terminal absorptions on ordinary sites in a separate
   test. Reject any count that requires silently resetting
   the core or counting a split as free.

## Two characteristic directions

Use $T,\sigma$ for world-sheet time and the parameter
measuring energy. Let $L$ be the parameter period, which
can differ from geometric length. Write $u=\sigma-T$ and
$v=\sigma+T$. Let $C,D$ be two spatial paths and
$a=C'(u), b=D'(v)$. Use the
[chiral solution, equations 7, 20, 25 and 31](https://arxiv.org/pdf/astro-ph/0004410#page=3)
in this notation, with phase stiffness restored,

$$
X=\frac{C(u)+D(v)}2,\qquad
\phi=F(v),\qquad
|a|^2=1,\qquad |b|^2+\frac{4K}{\mathcal T}F'^2=1 .
\tag{1}
$$

Reversing the moving phase exchanges the two directions.
Each derivative is periodic. Closure requires
$\bar a=-V,\bar b=V$ and $F(v+L)-F(v)=2\pi n$.
The individual paths may have nonzero net displacements.
The spatial curve returns, translated by $VL/2$ and
reparameterized, after time $L/2$. Accidental symmetries
can shorten the period of a given reading.

Check the construction directly. The spacetime derivatives
of $(T,X)$ along $u,v$ are $(-1,a)/2,(1,b)/2$. Thus
$h_{uu}=0,\ h_{uv}=(1+a\cdot b)/4,\ h_{vv}=(|b|^2-1)/4$.
Assume $h_{uv}>0$ for a regular line. The phase gradient
is null. In the metric variation of the action the
coefficient matrix

$$
\sqrt{-h}\,[\mathcal T h^{ij}-K\partial^i\phi\,\partial^j\phi]
$$

has zero diagonal and off-diagonal $\mathcal T$ in these
coordinates. Here $h$ under the root denotes the determinant.
Its transformation to $(T,\sigma)$ gives
$\mathcal T\,\mathrm{diag}(-1,1)$ as a density.
Both the embedding and phase equations hold. The
spacetime energy, momentum and spatial stress per
$d\sigma$ are therefore

$$
\mathcal T,\quad \mathcal T X_T,\quad
\mathcal T(X_T X_T^\top-X_\sigma X_\sigma^\top).
$$

So $E=\mathcal T L$ and the momentum is $E V$. For the
reciprocal perturbation of the local units, the metric
derivatives at zero are $\partial_U g_{00}=2$ and
$\partial_U g_{ii}=2$. The scalar source couples to energy
plus the spatial trace. This gives the local target

$$
\boxed{\frac{dJ}{d\sigma}=\mathcal T\,[1-a\cdot b]} .
\tag{2}
$$

It is nonnegative. At $b=0$ the shape is stationary.
A segment with $a\cdot b=-1$ collapses the induced metric.
One can still assign it a formal collision yield, but
the regular continuum derivation does not apply there.

### Why the integrated strength has the right motion factor

The Jacobian from $u,v$ to $\sigma,T$ has magnitude $1/2$.
Over a full period every pair of parameter values occurs
once modulo $L$. For example, at fixed $u$,
$v=u+2T$ runs through a full period. The time integral
of (2) for the whole line is

$$
\frac{\mathcal T}2
\left[L^2-\left(\int a\right)\cdot\left(\int b\right)\right]
=\frac{\mathcal T L^2}2(1+|V|^2).
$$

Dividing by the period gives $E(1+|V|^2)$, exactly the
[moving compact source](../u004/local_budget.md) at the
same total energy. This is an average over time and an
integral over the body. Multipoles, propagation delays
and radiation require separate tests.

### Mass and internal time from a conserved sum

Package each $b$ with a signed scalar
$z=2\sqrt{K/\mathcal T}\,F'$. Then $|(b,z)|=1$.
The length of its integrated four-component vector
is at most $L$ by the triangle inequality. Hence

$$
M^2=E^2-|\mathcal T L V|^2
 \ \ge\ (4\pi n)^2\mathcal T K .
$$

Here $M$ is the inertial mass inferred using the supplied
local special relativity. Equality requires $(b,z)$ constant
almost everywhere since the squared mean loses the variance.
At fixed winding, a minimum-energy rest loop has $b=0$
and $|z|=1$. Its time for one full circuit is
$P_0=2\pi|n|\sqrt{K/\mathcal T}$. A moving saturating
loop has $b=V$ and $P=P_0/\sqrt{1-|V|^2}$. The total
energy increases by that same factor. Nonuniform steps
of the second path cost excitation energy. Deriving the
invariant from a phase assumes its quantized winding.
For discrete dynamics one can conserve $\sum z$ directly
and ask separately whether it requires a continuous angle.

## Finite local rule

Prepare two circular words of $N$ steps with the same
resolution $\delta=L/N$. Each site holds a pair of
directions $(a_i,b_j)$ with $j=i$ initially. The scalar
$z$ can ride with $b$ if required. Place neighboring
sites at displacement $\delta(a_i+b_j)/2$.
Closure means these displacements sum to zero. At one event
per site and elapsed time $\delta/2$,

1. Evaluate the local yield $Y(a_i,b_j)=1-a_i\cdot b_j$.
2. Advance the site by $\delta b_j/2$.
3. Keep $a_i$ at its site. Give the second step to its
   left neighbor. Read from the old state throughout.

The old right neighbor and this site have the two required
inputs. A message carrying its second step covers the
displacement $-\delta a_i/2$ to reach the new location
of the site. Its speed is exactly one. This yields the
same nearest-neighbor displacements at the next step,
with $j$ advanced by one. The world-sheet rectangle
consisting of the two intersecting segments has measure
$\delta^2/2$ in $T,\sigma$. If each segment is straight,
the integrated strength on it is exactly
$\mathcal T\delta^2 Y/2$. Assigning it to one site and
one instant approximates its spatial and temporal extent.

After $N$ steps every pair has collided once, with the
predicted translation. For axial $a$ and $b$ either
axial or zero, $Y$ takes integer values $0,1,2$.
Directions of magnitude one with $b=-a$ are admissible
as word operations only. For rational directions a common
denominator suffices. The conversion from integrated source
strength to a quantum of removed volume remains an input.
The count refers to **marks launched**. A mark has to
terminate in a net loss independently of whether the
core's graph returns.

### How much of the rule comes from the averaged target alone?

For the axial alphabet and reflection symmetry, calibrate
the yield at $b=0$ to one. Stationary closed words with
opposite pairs on perpendicular axes force the perpendicular
yield to one. Those on the same axis force the sum of
aligned and opposed yields to two. The split between
the last two is still undetermined. A translating word
with all $a$ equal and all $b=-a$ forces the opposed
yield to two, but it is singular and travels at light
speed. Use a subluminal example instead. Let the first
word contain one $+x$ and three $-x$, the second two
$+x$ and two zeros. There are six opposed and two
aligned encounters. The other eight have yield one.
The target is $4^2(1+1/4)=20$, forcing yields two and
zero. This discrete identification uses singular
segments. Check the regular rule independently with
all nonzero second steps shortened by the same factor.
A constant unit yield gets all rest totals right and
undercounts this moving word by 20%.

## Frozen controls

Use all one-dimensional first words of lengths 1–5
with letters $\pm1$. Pair with all second words over
$-1,0,1$ satisfying closure. Include degenerate words
and count them separately. Reserve the two-dimensional
axis alphabet including both signs, through length four,
and manual three-dimensional examples on rotated axes.
In the latter use the orthogonal pair $(3,4,0)/5$ and
$(-4,3,0)/5$, the third coordinate axis, and speeds
$3/5,4/5$ for regular second directions. Include a
rotated saturated boost at speed $3/5$ from rest. Check
Lorentz contraction of a prepared polygon using actual
positions and the increase of the period at fixed winding.
Include a nonuniform control at that mean velocity.

Require exact equality of positions with cumulative paths,
total yields, number of encounters, translation, mass
bound and its equality condition, and subdivision of
each edge into two or three equal steps with strength
weighted by area. Test constant counts and the opposite
angular sign as negative controls at nonzero drift.
Verify algebra of the yield sum and angular identification
in Lean as V-040. Test the [adjacency representation](crossing_graph.md)
separately.

## Exact checks

[Local and integrated paths](crossings.py) ·
[Finite sum and identification proof](../../verification/Universe/Crossings.lean)

~~~sh
.venv/bin/python experiments/u002/crossings.py simple
.venv/bin/python experiments/u002/crossings.py reserve
~~~

The integer calculation uses 25 units for unit speed and
625 units for unit yield. It tested all declared axial
words.

| Dimensions | Cases | Nonzero drift | Singular pairs present | Lightlike drift | At mass bound | Original crossings |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1,296 | 1,176 | 1,288 | 10 | 18 | 29,812 |
| 2 | 7,888 | 5,672 | 7,624 | 16 | 56 | 122,112 |

Every path, total and subdivision test passed, including
the two wrong-yield controls. The numerous singular
examples show why a word-level invariant alone is weak
evidence for continuum mechanics. In this alphabet
$a=-b$ occurs often. Nonzero drift makes such a pair
unavoidable if all nonzero $b$ have unit axial magnitude.
The held-out shortened steps also passed without
singular pairs.

For the regular moving example prepare eight rest steps
on each axis and its opposite in a rotated basis. Boost
along its first axis at speed $3/5$. A unit-speed first
step parallel to the motion now occupies half its old
parameter interval, an antiparallel one twice the old
interval and a perpendicular one $5/4$ times its old
interval. The latter gains a longitudinal component
$-3/5$ and its perpendicular component becomes $4/5$.
These are **supplied** transformations of null segments.
Use the second word with all entries equal to the
velocity. The stepped polygon contracted to $4/5$ along
the motion and kept both transverse lengths. These
transformations compare initial states. The update did
not accelerate a loop.

| Example | Period in steps | Integrated yield in unit counts | Phase sum |
| --- | ---: | ---: | ---: |
| Rest minimum | 48 | 2,304 | 48 |
| Moving minimum | 60 | 4,896 | 48 |
| Same drift with a nonuniform second word | 60 | 4,896 | 42 |

The third word uses speed $4/5$ for three segments out
of four and zero for the other. Holding energy and
drift fixed gives less winding. V-040 checks the rational
sum of weighted products along one axis, the closure
reduction and the opposed versus aligned split.
The code checks the geometry and the mass inequality.

**Decision.** Keep two directed step types. They supply
a rest energy bound, a moving period and a scalar count
without storing an angle at each site. The spatial
direction vectors, their permitted alphabet, the invariant
sum and the initial ordered words are inputs. A constant
yield per crossing fails in motion. Test whether local
[graph changes](crossing_graph.md) can actually move
the data and consume ordinary vertices.
