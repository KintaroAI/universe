# U-004c.03 · Can a finite set of equal marks silence the folded drive?

[Startup and work](ring_tail.md) · [Static invisibility](../u003/stopped.md) · [Resonance](radiation.md)

## Protocol before proof

Use the unbounded 7-point recurrence at half steps from
U-004c.02. Consider a compact integer footprint of $m$
unit marks at update zero. Translate the entire footprint
by one cell along $z$ at update two, then repeat every four
updates. Updates one and three are empty. Allow any finite
shape and either sign in the lower bound. Require an
actual nonnegative example. Keep the mean loss fixed
when comparing powers by specifying any changes in
per-mark volume.

1. Predict an arithmetic lower bound on $m$ to cancel
   every propagating mode, even with very large footprints.
   Check the spatial Fourier polynomial on the regular
   part of the resonant surface. Require a proof of
   integer divisibility including behavior at zero
   spatial frequency. Seek a matching nonnegative
   construction within one link of a center.
2. Lift the restriction that all displacements agree.
   Determine which bound remains on total moment and
   whether a trivial reordering evades the count bound.
   Test a different stencil and two interlaced phases
   as counterexamples to overly broad claims.
3. Check the small integer construction by exact
   enumeration or constraints and symbolic identities.
   V-041 should check a finite implication behind
   the count. Check the predicted field energy and
   unchanged static exterior independently. Preserve
   the cost in timing, state and elementary volume.
   The question is about discreteness of this specified
   recurrence. A numeric multiplicity in this test alone
   does not constrain the number of quanta in a proton.

## Divisibility

Index a finite signed pattern by the Laurent polynomial
$F(X,Y,Z)=\sum f_{ijk}X^iY^jZ^k$. Set

$$
T=2+X+X^{-1}+Y+Y^{-1}+Z+Z^{-1}.
$$

On the unit torus $T=8-\lambda_7$. The four-step
history with phases $F,0,ZF,0$ drives $\omega=\pi/2$
with amplitude $(1-Z)F/4$. The other nonstatic harmonic
is above the free band. A nonzero amplitude at any
regular point of $T=0$ gives at least linear energy
growth by integrating over a strip of width proportional
to inverse elapsed time, as in the [moving-source
proof](radiation.md). Bounded energy therefore requires
the amplitude to vanish at all regular points.

Near the point where each cosine is $-1/3$, take independent
open arcs for $X,Y$. Each pair has two distinct unit roots
$Z$ of $ZT=0$, both different from one and both regular.
Thus $F$ must vanish at both. Shift its $Z$ powers by a
monomial and divide by

$$
Z^2+(2+X+X^{-1}+Y+Y^{-1})Z+1 .
$$

The leading coefficient is one. Division preserves integer
Laurent coefficients in $X,Y$. The remainder has degree at
most one in $Z$ and two zeros for every such pair. Its
coefficients vanish on the product of the arcs, hence
identically by the univariate polynomial identity applied
twice. This is the [two-root argument](../../verification/Universe/Sheet.lean)
with a different surface. Removing the monomial gives

$$
F=T H,\qquad H\in\mathbb Z[X^{\pm1},Y^{\pm1},Z^{\pm1}].
$$

At $X=Y=Z=1$, every such footprint has total
$m=8H(1,1,1)$. This is a bound on the **sum**, even if
the integer coefficients have both signs. A positive total
requires at least eight unit marks per active update.

Conversely the resonant harmonic of such a footprint has
a compact particular solution. Divide its forcing by
$\lambda_7-8=-T$ in the frequency-domain wave equation.
The factor cancels exactly. The free correction from the
initial condition has finite energy. The mean has finite
field energy in three dimensions and the remaining
harmonic has a gap. Thus this divisibility is also
sufficient for bounded energy from rest.

### Sharp case and relaxation

Take $F=T$. Use two marks at the center and one at each
of its six neighbors. No other radius-one pattern works
at positive total eight. To see this, place $-1$ on
one variable and independently choose $\pm i$ for the
other two. These are regular roots. Varying signs forces
equality within opposite pairs and choosing the $-1$ axis
forces its pair sum to equal the center coefficient.
All three pairs then have one mark at each end.

For a general pair $F,0,G,0$ the same argument requires
$F-G=T H$. Its total and each of its three first moments
are multiples of eight since every first derivative of
$T$ vanishes at unity. Uniform translation by one link
has moment change equal to the common count in that
axis. By contrast two neighboring outlets can trade
endpoints so $F=G$, giving no harmonic at $\pi/2$.
Opposite temporal phases also suffice to make the net
distribution stationary on active updates. The 19-point
grid has no resonant surface at this frequency.
These restrictions concern a specific coherent motion.

[V-041](../../verification/Universe/Divisor.lean) checks
the integer step after specializing the other two variables
to one and clearing negative powers. Reduction of the
remaining polynomial by $Z^2+6Z+1$ gives two integer
remainders. If they vanish, its mass and first moment
are divisible by eight. A monomial shift changes a moment
by a multiple of the mass and so preserves the conclusion.
Lean does not establish the Fourier-to-polynomial premise.

### Why a local redistribution works

Normalize $F=T/8$ relative to the former unit source,
using one eighth of the old volume per mark. Write $L$
for the negative spatial Laplacian. The filter is
$I-L/8$. A quarter of the outward marks remain local
and three quarters take one unbiased axial step.
At non-source cells the mean scalar potential is unchanged
since the static solution changes by $-\bar s/8$ on
the original source alone. The original current stays
unchanged if its measurement stencil misses those cells.
In the full time recurrence the filtered field is exactly

$$
P'_n=(I-L/8)P_n=\tfrac12(P_{n+1}+P_{n-1})-s_n/8.
$$

This is a spatial filter implemented at the emitter.
The formula with adjacent times is an identity of the
result, with no need for advance knowledge at the emitter.

## Frozen checks

- Enumerate every nonnegative radius-one pattern through
  total eight. Check the twelve indicated regular roots
  with integer complex coordinates. Require only the
  empty pattern and the proposed distribution to pass.
  Test arbitrary signed multiples and a shift with
  balanced endpoints using exact polynomial products.
- Use the same [infinite-grid impulse solver](ring_tail.md)
  on a single coherent pair at $0$ and $(0,0,1)$ before
  and after redistribution. Check its local averaging
  identity at the original endpoints and at
  $(6,5,4)$ and $(12,12,12)$ through 3,072 updates.
  Use unit mean injection per external time. Test
  the point exterior potential against the unfiltered
  time mean independently via the lattice quadrature.
  Require errors below $10^{-9}$ for the identity and
  the relative static difference. For the last doubling
  from 1,536 to 3,072, predict an energy ratio in
  $[1.9,2.1]$ before and $[0.98,1.02]$ after. No claim
  of instantaneous wave cancellation during startup.

## Results

[Integer tests](check_quiet_fold.py) · [Energy check](quiet_fold.py)

~~~sh
.venv/bin/python experiments/u004/check_quiet_fold.py
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u004/quiet_fold.py
~~~

Exactly two of 6,435 nonnegative patterns through total
eight passed the twelve points. The empty pattern and the
predicted eight marks also vanish on the full surface.
All 625 signed product controls gave eight times the
original mass and moments. Exchanging two endpoints had
no effect despite moving both.

The unbounded recurrence used 25 offsets. It recovered
the local filtering identity within $1.06\times10^{-15}$
at the four sites. The independent static potentials at
the two exterior sites changed by less than $2\times10^{-16}$
fractionally. At the same unit mean loss,

| Placement | Energy at 384 | At 768 | At 1,536 | At 3,072 | Last ratio |
| --- | ---: | ---: | ---: | ---: | ---: |
| One mark | 218.737 | 445.651 | 902.899 | 1,822.228 | 2.01820 |
| Eight smaller marks | 0.216985 | 0.217005 | 0.217012 | 0.217014 | 1.00001 |

**Decision.** Correlated local deposits can preserve
the mean exterior and bound the wave cost of this
oscillation. Eight is sharp for an identical footprint
alternating by one cell on this grid. A random sample
from those eight positions can reintroduce [shot
noise](guided.md). A continuously translating compact
source still meets the [different obstruction](tube.md).
Return to the [charged line test](../u002/moments.md).
