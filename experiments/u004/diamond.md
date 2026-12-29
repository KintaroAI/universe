# U-004d.04 · A grid source with exactly conserved stress

[Observer data on a crossing](../u002/observer_marks.md)

## Protocol before deposition

Take the two incoming directions of a polygonal
crossing, with one axial unit link and a second
axial or resting step. Give time and space the same
unit for this **source test**. Spatial and time
differences are centered over one full unit.
Use a local integer weight distribution multiplying
all components of a given crossing stress, so its
effective nonnegative yield uses the same footprint.
Require the same total weight for every allowed
pair. Compare a point event and a common smoothing
with a direction-dependent footprint.

1. Seek an exact local cancellation of the four
   divergence equations by contributions on opposite
   edges of neighboring characteristic cells. Keep
   deposition causal relative to an actual graph
   crossing. Derive a minimum multiplier within
   this cancellation prescription, distinguishing
   regular from collapsed cells.
2. Use the square as primary. Reserve the two
   other prepared words and an axial loop with
   nonzero stress and regular crossings. Test on the
   entire periodic history with net translation
   included. Require every coefficient of the four
   discrete divergences to vanish exactly and total
   yield to match the scalar count. Preserve point
   deposition and dropping zero-yield cells as controls.
3. State the costs of the construction. Exact source
   conservation does not ensure a compatible field
   evolution, formation of the core or natural supply.

## Construction

Use formal translations $t$ for one time unit
and $z^v$ for a spatial displacement $v$. Write
$p=(1,v)$ and $q=(1,w)$ for the two future
characteristics. Each spatial step is a signed
coordinate axis, with rest also permitted for
the second characteristic. The centered difference
symbols are $D_\mu=z_\mu-z_\mu^{-1}$ with $z_0=t$,
up to the same factor and sign. The axial alphabet
gives an exact factorization, including $v=0$,

$$
p^\mu D_\mu=(t z^v-1)t^{-1}S_v,\qquad
S_v=1+t z^{-v}.
$$

Let $F_{vw}$ be a polynomial with nonnegative
integer weights specifying where to put the whole
symmetrized crossing tensor. Thus the yield uses
precisely the same weights. Require $S_v F_{vw}$
independent of $v$ for fixed $w$, and $S_w F_{vw}$
independent of $w$ for fixed $v$. Contraction of
the first index with the divergence now gives the
same telescoping endpoint differences as for
[the continuous cell](../u002/observer_marks.md),
with a common smoothing along each shared edge.

For regular cells $v\ne w$, take

$$
H=\prod_{r\in\{0,\pm\hat x,\pm\hat y,\pm\hat z\}}S_r,
\qquad F_{vw}=\frac H{S_v S_w}.
$$

Each of the five remaining factors offers a binary
choice of no delay or one time step with displacement
$-r$. Summing 32 paths gives integer weights. Their
mean is the normalized deposition. Every path stays
within the causal cone. If collapsed pairs $v=w$
are also permitted, use two factors for each nonzero
direction in $H$ and one for rest. Now $F$ has
eleven factors and 2,048 paths. These additional
tests are formal discrete extensions of the source.

In the simulation a graph crossing at $(t_0,x)$
with first word direction $a=-v$ is at the end of
the first edge. The geometric cell starts at
$(t_0-1,x+a)$. Delay the entire source by two
ticks so deposition begins at $(t_0+1,x+a)$,
reachable from the recorded crossing. The same
global delay preserves cancellation. These are
model time steps. The original graph dispatcher
has no independently derived physical clock.

### Minimum within this prescription

The allowed pairs connect both direction lists,
even excluding equal pairs. Consequently
$S_v S_w F_{vw}$ must be a common polynomial:
it agrees along each row and each column.
Every $S_r$ is a primitive degree-one factor in
$t$ with a monomial unit as leading coefficient
over the integer spatial Laurent ring. Distinct
ones are nonassociate primes. Each divides the
common polynomial, and a permitted repeated
direction requires its square. Their product
with these multiplicities therefore divides it.
Evaluating every translation at one gives
$4N$, with $N$ the integer weight of a footprint.
Thus $32\mid N$ in the regular case and
$2048\mid N$ with all repeats. Both bounds are
attained. This is a minimum for this **edge
cancellation and common tensor weight** rule.
It need not hold if components are assigned
separately or only one history must work.

## Exact results

[Grid deposition and direct divergence](diamond.py)

~~~sh
.venv/bin/python experiments/u004/diamond.py primary
.venv/bin/python experiments/u004/diamond.py reserve
~~~

Count nonzero spacetime components of divergence
over a period, including the translation at the
boundary. The point control uses the delayed cell
corner. The common control uses one admissible
footprint everywhere. The last column uses the
directional rule but deletes the **entire tensor**
where the scalar yield vanishes.

| Word | Point | Common | Directional | Drop zero-yield stress |
| --- | ---: | ---: | ---: | ---: |
| Square | 32 | 216 | 0 | 0 |
| Regular axial | 112 | 448 | 0 | 0 |
| Drift, includes collapse | 29 | 1609 | 0 | 1156 |
| Nonplanar, includes collapse | 176 | 7077 | 0 | 2356 |

Both first rows have no zero-yield cells. Every
normalized footprint retained the original integrated
scalar yield. The counts in the table measure exact
zeros, not the size of a normalized error. The
directional construction works for these periodic
tests without a source projection involving remote
data. Abruptly turning on a loop would add a time
boundary requiring the stress of its preparation.

**Cost and decision.** Keeping one physical erasure
per original unit would require treating these
weights as fractional readings, or finding a
different integer rule. Taking every path literally
multiplies consumption and changes the [supply and
strength problem](site_scale.md). Selecting one
path at random preserves conservation only in
expectation in general. The test has not evolved
causal metric fields on this grid. In particular
the centered divergence and the earlier wave stencil
need not have the same propagation cone. Next
[test their compatibility](grid_tides.md).
