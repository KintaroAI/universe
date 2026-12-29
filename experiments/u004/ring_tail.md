# U-004c.02 · Is the extra harmonic a startup transient?

[Initial failures](ring_field.md) · [Energy ledger](../u003/current.md)

## Protocol

Repeat the prescribed period-two or period-four drive
indefinitely on the **unbounded** 7-point grid. This
assumes an external stock, extending only the measured
terminal sequence. Use a new algorithm for the impulse
response at selected offsets. A cumulative result for the
first 384 steps must agree with the earlier CPU field
at every recorded time at those sites to within $10^{-10}$
of the point potential. Do not use those measurements
as inputs to the new solution.

1. Derive an exact recurrence in elapsed steps for a
   single spatial offset, without growing a cube.
   Check integer impulse coefficients against direct
   local stepping on a small grid. Include asymmetric
   offsets, one or more zero components, a diagonal
   and sites outside the causal cone.
2. Retain both worst sites from the earlier fixed cases
   and the worst sites from the folded cases, the square
   diagonal 24 and the hexagon diagonal 12. Test both
   drives at the selected sites of each shape. Use lengths
   384, 768, 1536, 3072 and 6144 with the same last-half
   sine-power window and no parameter adjustment.
   Expect the fixed residual to be below $10^{-3}$ at the
   last time and reduced by at least tenfold from 384 at
   each of the original failed sites. For each folded
   case expect the largest harmonic among those sites
   to remain above 1% at the final length.
3. Recover energy by local work at the actual collision
   addresses, including every transient. Check the work
   formula against direct evaluation on the small grid.
   Use initial zero energy. Compare $\mathcal E(2N)$ with
   $\mathcal E(N)$ over the last doubling. Predict a ratio
   in $[0.95,1.05]$ at fixed placement, $[1.9,2.1]$ for
   folded placement. Retain the earlier failed thresholds
   regardless of outcome. Report scales in field units.
4. These tests check time behavior and a fast evaluation
   method. They do not give a microscopic reservoir for
   the work, or establish any universal response of a
   detector to a time-dependent field.

## A fixed-offset integer recurrence

Let $\mathcal A$ sum the six axial neighbors.
The undamped update on the 7-point grid at half steps
has the form

$$
P_{n+1}=\frac{2I+\mathcal A}{4}P_n-P_{n-1}+s_n/4 .
$$

For a unit initial displacement at time one and zero at
time zero, let $H_n(x)$ be $4^n$ times the field at
time $n+1$. It counts signed histories by
$H_{n+1}=(2I+\mathcal A)H_n-16 H_{n-1}$, $H_0=\delta_0$,
$H_{-1}=0$. Growing a cube is unnecessary for a fixed
meter. Here is a derivation using formal series only.

Let $r_i=|x_i|$, $D_t=t\partial_t$, and use three series

$$
f_i(t)=\sum_{j=0}^{\infty}
     \frac{t^{2j+r_i}}{j!(j+r_i)!},\qquad
D_t^2 f_i=(4t^2+r_i^2) f_i .
$$

These count positive and negative steps along each axis.
Define eight components indexed by subsets $S$ of the
three axes. Let $W_n(S)$ be $n!$ times the coefficient of
$t^n$ in $e^{2t}\prod_i D_t^{[i\in S]}f_i$. The empty
component counts $(2I+\mathcal A)^n$ from zero to $x$.
Let $M_i$ replace the input index $S$ by the index with
$i$ flipped, using coefficient $r_i^2$ when $i\in S$
and one otherwise. Set $M=\sum_i M_i$ and
$(N v)_S=\sum_{i\in S}v_{S\setminus\{i\}}$.
The product rule gives

$$
(nI-M)W_n=2nW_{n-1}+4n(n-1)N W_{n-2}.
$$

Turn this into a wave recurrence. For ordinary generating
series $W(y)=\sum_n W_n y^n$ the identity becomes

$$
(D_y-M)W=2D_y(y W)+4N(D_y-1)D_y(y^2 W).
$$

Use $a=1+16z^2$, $b=1-16z^2$, $y=z/a$ and
$\mathbf H(z)=W(y)/a$. The empty component generates
the desired wave since its operator series is
$[I-(2I+\mathcal A)z+16Iz^2]^{-1}$. Substituting
$D_y=(a/b)D_z$ and clearing factors gives

$$
b^2 D_z[(a-2z)\mathbf H]-b^3 M\mathbf H=
 4N z^2[bD_z^2+(b+2)D_z+2]\mathbf H.
$$

Only six previous coefficient vectors enter the next
one. At $n_0=\sum_i r_i$ take
$\mathbf H_{n_0}(S)=n_0!\prod_{i\in S}r_i/\prod_i r_i!$
with previous vectors zero. At $n>n_0$ the new coefficient
matrix is $nI-M$. Invert it by multiplying its other seven
sign choices. The $M_i$ commute and $M_i^2=r_i^2 I$,
so the full product is
$I\prod_{\epsilon_i=\pm1}(n-\sum_i\epsilon_i r_i)$,
a strictly positive multiple of the identity. The
implementation multiplies and divides integers and
checks the defining equation after **every** division.

This takes a constant number of integer operations per
step at each fixed offset. The integers themselves grow
in bit length. Convolution and measurement use double
precision after normalizing the impulse by $4^n$.

## Check the field energy at the source

With $L=-\Delta$ and $\tau=1/2$, use the leapfrog energy

$$
\mathcal E_{n+1/2}=
\frac{\|P_{n+1}-P_n\|^2}{2\tau^2}+
\frac12\langle P_{n+1},L P_n\rangle .
$$

The free stability condition $\tau^2\lambda_{\max}<4$
makes this nonnegative by expressing it in the mean
field and the difference. Multiplying the recurrence
by $(P_{n+1}-P_{n-1})/2$ after dividing by $\tau^2$
gives the energy increment
$\langle s_n,P_{n+1}-P_{n-1}\rangle/2$.
From rest the sum of these local contributions is the
entire energy on the unbounded grid. It includes stored
field and the disturbance from switching on the source.

## Results

[Integer impulse](impulse.py) · [Direct controls](check_impulse.py) · [Long histories](analyze_tail.py)

~~~sh
cd experiments/u004
../../.venv/bin/python check_impulse.py
mountpoint -q /data
OPENBLAS_NUM_THREADS=1 ../../.venv/bin/python analyze_tail.py /data/universe/experiments/U-004c.01
~~~

All 11,308 integer coefficients across 514 offsets and
11 rational work checks passed. The long calculation
took 9.3 seconds with six CPU processes for 27 distinct
offsets. All 1,152 direct comparisons with the earlier
CPU simulation agreed within $1.45\times10^{-14}$ of
the point potential. The following are ratios of harmonic
amplitude to point potential. The diagonal meter $d$
means $(d,d,d)$.

| Shape, site, placement | 384 | 768 | 1,536 | 3,072 | 6,144 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Square, diagonal 24, fixed | 0.004683 | 0.000787 | 0.000138 | 0.0000243 | 0.00000430 |
| Square, diagonal 24, folded | 1.957 | 1.511 | 1.444 | 1.473 | 1.491 |
| Hexagon, $x=40$, fixed | 0.009252 | 0.003185 | 0.000793 | 0.000562 | 0.000139 |
| Hexagon, $x=40$, folded | 0.00498 | 0.173 | 0.355 | 0.248 | 0.671 |
| Hexagon, diagonal 12, fixed | 0.002124 | 0.000750 | 0.000265 | 0.000094 | 0.0000332 |
| Hexagon, diagonal 12, folded | 0.446 | 0.427 | 0.420 | 0.418 | 0.417 |

| Shape and placement | Energy at 384 | Energy at 6,144 | Last doubling ratio |
| --- | ---: | ---: | ---: |
| Square fixed | 0.14149 | 0.14150 | 1.000003 |
| Square folded | 15.904 | 250.13 | 1.99764 |
| Hexagon fixed | 0.11109 | 0.11110 | 1.000001 |
| Hexagon folded | 18.520 | 313.36 | 2.01594 |

Energy is divided by the square of each shape's mean
volume loss per time. Both originally failed fixed-drive
meters passed the late test. One folded meter varied
strongly even at later times. The whole-grid work
discriminated the cases more clearly than a single site.

**Decision.** Retain the two original finite-window
misses. Their late behavior agrees with a transient.
For the folded drive the global cost is persistent.
Try a [minimal integer redistribution](quiet_fold.md)
that leaves the mean exterior intact.
