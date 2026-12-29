# U-002c.07 · Can the same crossing supply every observer?

[Chiral crossing rule](crossings.md) · [Free cloud target](../u003/focusing.md) · [Retarded response](../u004/stress_response.md)

## Protocol before the calculation

Use the previously supplied pairs of causal directions
on a closed loop, with the same crossing yield in the
original frame. Supply a local flat spacetime initially.
Keep actual terminal deletions, the energy per crossing
and predictions of moving observers distinct. No
information from a future step may enter a local rule.

1. Determine whether the two directions already fix
   the metric source and the effective volume readings.
   Test sign for every observer, including crossing
   pairs with zero yield or a singular induced surface.
   Compute momentum and stress over a full parameter
   circuit. Compare with a translating pressureless
   source, and distinguish local from mean behavior.
2. Test a scalar rate alone, the rate plus one
   direction, both directions, and the two prior
   word lists. Look for coincident readings with
   different shear, signs or measured acceleration.
   Test a nonnegative mixture of independently moving
   positive-energy point particles as a substitute.
3. Verify flat conservation in spacetime for polygonal
   and smooth paths. Compare exact integration over a
   diamond of the two characteristics with placing
   the same integrated yield at the earlier point
   events. Determine what survives subdivision and
   which total counts do not determine propagation.
4. Test the square, drift and nonplanar examples of
   the [prepared graph](crossing_graph.md), including
   every pair of the two axial alphabets. Reserve the
   ten timelike observer set and the tilted regular
   paths of U-002c.03. Use exact arithmetic for local
   tests. Attempt a positive local deposition with
   exactly conserved grid sources as a separate step.

## What two directions encode

In a local inertial frame with $c=1$, define future
vectors $p=(1,-a)$ and $q=(1,b)$ using the two
directions at a [word crossing](crossings.md).
The first is null, the second causal.
In units of the common line tension the local
source per parameter length found there is

$$
T^{\mu\nu}=\frac{p^\mu q^\nu+q^\mu p^\nu}{2}.
$$

This gives energy 1, momentum $(b-a)/2$ and
stress $-(a b^t+b a^t)/2$. In particular its
[small-ball reading](../u003/focusing.md) in any
unit future timelike direction $u$ is

$$
Y(u)=2(p\cdot u)(q\cdot u)+p\cdot q .
$$

Dots of four-vectors here use the Minkowski metric.
In that observer's frame $Y=p^0 q^0+\mathbf p\cdot
\mathbf q\ge0$ by the bound of each spatial speed
by one. The original reading is exactly
$1-a\cdot b$. The products transform the integrated
tensor carried by a world-sheet element. Converting
to a rate requires the observer's own time and
volume sampling. These readings do not turn one
actual erasure into a different number of vertices
in another observer's graph.

### Information that a scalar pulse loses

Fix $a=\hat x$ and take $b=\hat y$ or $-\hat y$.
Both crossings emit one unit with the same first
direction. They have opposite momentum along $y$
and opposite shear. Even restricting $|b|<1$ by
shrinking both choices leaves this counterexample.
For $a=b=\hat x$ the crossing emits **zero** in
the original frame but has unit energy and negative
stress along $x$. A transversely moving observer
reads a positive value. Dropping all zero-yield
sources would lose real information. This is distinct
from $a=-b$ of unit length, where the induced sheet
collapses and only the formal discrete rule remains.

A nonnegative collection of independently moving
positive-energy particles has spatial stress
$\sum E_i v_i v_i^t$, positive semidefinite.
It cannot encode that tension. Already $b=a/2$
has negative axial stress on a regular sheet.
In the stationary word $b=0$, stress is zero
locally but momentum is $-a/2$. A mixture with
zero stress would need all its positive-energy
constituents at rest. A bound line can have stress
cancellation between tension and motion, unlike
that mixture. One cannot replace the whole line
by independently emitted free marks.

Over a parameter period every pair meets once.
Both lists of future vectors have mean $(1,V)$.
Thus their mean symmetrized product is exactly
$(1,V)\otimes(1,V)$. The integrated mean on the
whole line is this tensor times total energy,
as for translating dust. The spatial distribution
and spin remain observable even at zero mean
velocity. In particular, reversing the orientation
of a stationary ring leaves the scalar yield alone
and reverses its circulating momentum.

## Why conservation holds on a polygon

Write the elementary time interval as one. A flat
characteristic cell is the image of a square in
two parameters,

$$
x(\lambda,\rho)=x_0+\lambda p+\rho q,\qquad
0\le\lambda,\rho\le1.
$$

The distributional stress integrates the above
tensor against a test function evaluated on this
cell, with the common parameter-area weight.
In a divergence test $p^\mu\partial_\mu$ acts as
$\partial_\lambda$ and $q^\mu\partial_\mu$ as
$\partial_\rho$. The two faces of constant
$\lambda$ carry opposite signed copies of $q$
integrated along the same directed edge as the
neighboring cells. The other two carry $p$.
They cancel exactly, including at kinks. This also
works for smooth characteristics since each
direction depends only on its own parameter.
A subcell boundary adds two equal and opposite
terms. No distant constraint is needed once
the closed word and its spacetime propagation
are supplied.

For a Fourier component of covector $k$, integration
over each cell contributes the phase at its corner
times the two factors
$(e^{ik\cdot p}-1)/(ik\cdot p)$ and
$(e^{ik\cdot q}-1)/(ik\cdot q)$, with value one
at zero. Replacing both by one preserves the total
but generally breaks the edge cancellation. The
[grid experiment](../u004/diamond.md) tests this
distinction with centered differences.

## Checks

[Exact checks on the two word lists](observer_marks.py)

~~~sh
.venv/bin/python experiments/u002/observer_marks.py reserve
~~~

All 780 rational observer readings on axial and
tilted pairs were nonnegative, including formal
collapsed cases. Unit and moving readings detected
the ambiguities above. For the square, drift,
nonplanar and regular tilted words, 16, 16, 36
and 36 diamonds gave exact boundary cancellation
and all sixteen mean components. The drift test
identifies the final slice only after translating
by two elementary lengths. These tests read the
word directions used by the graph encoding.
They do not execute a new graph growth experiment.

**Decision.** The two existing local directions
contain the missing stress data, including on
crossings with no outward scalar mark. A rule must
transmit them to the field. Check [a causal grid
assignment](../u004/diamond.md).
