# U-004a.07 · Where is the center of attraction of a translating source?

[Field](../u003/current.md) · [Delayed loss](../u003/arrival.md) · [Force and energy](exchange.md)

## Protocol before calculation

Prescribe a compact source with constant external strength
moving at speed $v<c_s$ along $+x$. Use a test meter at rest
in the prepared medium at a fixed offset from the current
source at measurement. Read the vector $\nabla P$.
The source path is supplied externally. Ignore recoil and
do not assume that a delayed field can exert its reaction
on the core instantaneously.

1. For a point with zero damping, predict no first-order
   aberration in the steady field. Derive the exact
   non-spherical answer by a change of variables and by a
   retarded integral. Compare with a force aimed at one
   retarded position with no amplitude Jacobian. Test both
   velocity signs up to $3c_s/4$ and a tilted sightline.
2. Include uniform positive damping. Predict angular lag
   growing with radius near the transverse axis at small
   damping. Check the stationary solution in the differential
   equation. For finite elapsed time, independently integrate
   the transient tail or bound the error of dropping it.
   Test the zero-damping limit and a case where the
   transient matters. Use a positive source at rest too.
3. Give each launch an endpoint relative to its **past**
   position. Predict a leading dipole proportional to the
   mean flight time for a stopped walk, even if its static
   exterior was neutral. Test a second rule in which a
   mark retains the velocity at launch. Compare errors
   across transverse offsets 32 through 1024 at unit speed
   of waves. Use the registered 19-point mark distribution.
   Predict a factor approaching two in the uncompensated
   angle on halving radius. Predict no inverse-distance
   term with retained velocity. Distinguish an observation
   at a point from interaction with an extended body.
4. Check exact identities where practical. Demand numerical
   agreement to $10^{-9}$ of natural scales for the
   independent undamped and long-time checks and error
   below 1% in the leading lag coefficient by 1024.
   Then register independent finite-grid histories.

## The field of a moving point

Use units $c_s=1$ here, $a=\gamma/2$ and signed speed $v$.
Write $x$ relative to the **current** point, $b^2=y^2+z^2$,
$B=1-v^2$ and $R=\sqrt{x^2+B b^2}$. Put $F=Q/(4\pi)$.
For eternal uniform motion the pattern obeys

$$
(B\partial_x^2+\partial_y^2+\partial_z^2+
2av\partial_x)P=-4\pi F\delta^3 .
$$

Set $X=x/\sqrt B$ and remove the first derivative by
$P=\exp(-avx/B)f(X,y,z)$. The remaining operator is the
Laplacian minus $a^2v^2/B$. The decreasing radial solution
in these coordinates has an exponential with **nonnegative**
decay rate $a|v|/\sqrt B$. Normalizing the small-sphere flux
with $\delta(x)=\delta(X)/\sqrt B$ gives

$$
P=\frac{F}{R}\exp[-a(vx+|v|R)/B] .
$$

For zero damping the entire pattern is even in $v$. One
can see why directly. A wave emitted $u$ time units ago
must satisfy $u=\sqrt{(x+vu)^2+b^2}$ at arrival. The root is
$u_*=(vx+R)/B$. The retarded point integral weights this
root by the reciprocal derivative of the arrival condition.
Multiplying the Jacobian denominator by the distance gives
$u_*-v(x+vu_*)=R$. Aiming a vector at the retarded position
alone would give a false offset. More generally the need to
check aberration in dynamical gravity is discussed by
[Carlip](https://arxiv.org/abs/gr-qc/9909087). The relatively
simple cancellation here concerns uniform motion in a
different, scalar model.

At $(0,b,0)$ the signed ratio $j_x/j_y$ is zero for
$a=0$, whereas naive aiming gives $v/\sqrt B$.
With damping the exact stationary ratio is

$$
\frac{j_x}{j_y}=\frac{avb}{B+a|v|R}.
$$

In dimensional units replace $v$ by $v/c_s$ and $a$ by
$\gamma/(2c_s)$ in the spatial pattern. Damping makes a
wake. This is independent of any additional lag during
the mark's own flight.

### A check with finite elapsed time

For a source recently switched on, the damped stationary
answer can be seriously misleading. With time lag $u$,
distance $r$ and $w=u^2-r^2$, the retarded point kernel
for unit $F$ is

$$
e^{-au}\left[\delta(u-r)/r+1_{u\ge r} f(w)\right],
\qquad
f(w)=\frac{a^2}{2}\sum_{k\ge0}
\frac{(a^2w/4)^k}{k!(k+1)!}.
$$

Removing the exponential reduces the damped wave equation
to the wave operator minus $a^2$. The interior equation is
$4wf''+8f'=a^2f$. At the front the term
$2f(0)\delta(u-r)/r$ cancels the residual of the point
kernel. These two conditions give the series. It also
equals $a I_1(a\sqrt w)/\sqrt w$ for $w>0$, with $I_1$
the modified Bessel function.

For elapsed time $t$ and unit step input, use
$r(u)=\sqrt{(x+vu)^2+b^2}$. The first term contributes
$e^{-au_*}/R$ when $t\ge u_*$, and the second integrates
from $u_*$ to $t$. At $(-2,3,1)$, $a=0.375$, $t=15$,
even the source at rest was still 44% below the steady
potential. Retain the tail in the numerical comparison.

## The collision center

A launch with endpoint $X$ after time $T$ arrives at
offset $Z=X-vT e_x$ relative to the **present** core.
For constant strength sum the fields above at displacements
$(x,y,z)-Z$. For zero damping, at large transverse $b$,

$$
\frac{j_x}{j_y}=-\frac{\mathbb E Z_x}{B b}+O(b^{-2}).
$$

For the [centered walk](../u003/arrival.md), $\mathbb E X=0$
and the leading numerator is $v\mathbb E T$. Allowing the
mark to retain the velocity of its launcher adds $vT e_x$
to its displacement. This removes the dipole. It costs
velocity memory. For $|v|=1/2$ some individual velocities
in that algebraic control exceed the wave speed. At the
lower two tested speeds, adding even the longest hop
velocity of $\sqrt2/2$ stays below one.

The timing construction in [U-003b.06](../u003/filter.md)
matches a point at each **past** launch site with a filtered
schedule. It cannot move that site forward. Nor is this
offset necessarily an internal force imbalance. If source
and meter are both displaced identically in a rigidly
translating setup the offsets can cancel in a relative
measurement. Varying a prescribed delayed source in the
[slow action](exchange.md) would sample future fields at
the delayed endpoints. A causal recoil law needs explicit
carriers or another local account.

## Checks

~~~sh
.venv/bin/python experiments/u004/check_moving.py simple
.venv/bin/python experiments/u004/check_moving.py reserve
~~~

[Symbolic equation, retarded integral and cloud sum](check_moving.py).
The first damped implementation used $vR$ in place of
$|v|R$ in the exponential. It solved the differential
equation but selected a growing branch for reverse motion.
The independent integral caught a 29.8% error at $v=-1/8$.
After correcting the boundary condition, 96 undamped
comparisons and six damped infinite-time checks had
errors below $5.3\times10^{-15}$. The time integral uses
numerical roots, differentiation and Bessel quadrature.

| $v$ | $j_x/j_y$ at 32 | At 64 | $b j_x/j_y$ at 1024 | Leading target | Retained velocity, ratio at 32 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1/8 | 0.018146 | 0.009023 | 0.574291 | 0.574074 | $-4.87\times10^{-7}$ |
| 1/4 | 0.038062 | 0.018943 | 1.206009 | 1.205556 | $-2.14\times10^{-6}$ |
| −1/2 | −0.095231 | −0.047366 | −3.015026 | −3.013889 | $-1.34\times10^{-5}$ |

The first column of readings falls approximately as $1/b$.
Retained velocity leaves much smaller errors. Test with
[local time evolution](motion_grid.md) next.
