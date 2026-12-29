# U-002c.02 · Does the clock survive a distortion?

[Radial solution](loop_action.md) · [Previous graph branch](competition.md)

## Protocol before the mode tests

Work in a constant local field. Keep the same action with
$c=1$, negligible core thickness and no self force. Test
the release of circular symmetry in two stages.

1. Around the equilibrium with pure spatial winding,
   allow arbitrary small in-plane, normal and phase
   disturbances. Check the full quadratic action. Determine
   whether a freely propagating signal could be a normal
   mode with exactly the assumed speed. Distinguish a
   propagation front from a periodic eigenmode.
2. Around a breathing circle, perturb **out of the plane**.
   This sector decouples at linear order by reflection.
   Derive its mode equation directly from the induced
   action and test high-frequency stability locally at
   compression. Look for net amplification after one period.
   Verify the two rigid-motion controls before interpreting
   higher modes. If there is an exponentially growing mode
   the circular clock fails a necessary stability condition.
3. As a control allow a conserved temporal phase rate in
   addition to spatial winding. This uses the same local
   action with a new initial condition. Predict it can
   change stability without changing the radial solution
   except through the coefficient of $1/r$. Test the
   special case of a null phase gradient analytically.
   Track any angular momentum and compare to the
   [chiral string solution](https://arxiv.org/abs/astro-ph/0004410).
4. Before computing the growth rates, freeze the reserved
   backgrounds and tolerances. Check a one-period mode map
   against direct evolution in a second set of variables
   and the algebraic special cases. A stable normal sector
   alone cannot certify stability. No finite-width,
   in-plane breathing, reconnection, quantum or gravitational
   effects enter this test.

## Static pure winding

Use the embedding $((r_0+u)\cos\theta,(r_0+u)\sin\theta,z)$
and $\phi=n(\theta+v/r_0)$. Time derivatives here are
with respect to local $T$. Expanding the action to second
order, using $K n^2=2\mathcal T r_0^2$, gives

$$
\mathcal L_2=\mathcal T r_0
  \left[u_T^2+v_T^2+z_T^2-\frac{(u-v_\theta)^2}{r_0^2}\right].
$$

The gradient terms for pure bending cancel because the
net longitudinal stress is zero. Normal modes $z$ have
zero restoring force. Perturbations with $u=v_\theta$
are also neutral. For the length and phase mismatch
$e=u-v_\theta$ one obtains

$$
e_{TT}=(e_{\theta\theta}-e)/r_0^2.
$$

Its front can travel with unit local speed but its
frequencies are $\sqrt{1+m^2}/r_0$ at angular mode $m$.
A standing phase harmonic of this coupled system cannot
be identified with the test ray used in the lap test.
The radial clock is its $m=0$ mode.

## Give the phase a second initial condition

Take $\phi=n\theta+\Phi(T)$, and use
$\alpha=\sqrt{1-r_T^2}$ as before. Cyclicity of $\Phi$
conserves $2\pi K l$ where $l=r\Phi_T/\alpha$.
Eliminating $\Phi_T$ at **fixed canonical momentum**
means subtracting $2\pi K l\Phi_T$ from the angularly
integrated Lagrangian. It gives exactly the previous
radial action with

$$
b=\pi K(n^2+l^2),\qquad
\chi=\frac{2nl}{n^2+l^2},\qquad |\chi|\le1.
$$

The total angular momentum about the center has
magnitude $2\pi K |nl|=|\chi|b$ in units $c=1$.
For example a rotation of the line at rate $\omega$
changes the time derivative in fixed polar coordinates to
$\Phi_T-n\omega$. Differentiation gives the signed value
$-2\pi K nl$. The gradient is null at $|n|=|l|$.
The original winding had $l=\chi=0$.

## Normal displacements during a cycle

Perturb only $z$ about the breathing circle. The change
in the induced metric is $\delta h_{ij}=\partial_i z\partial_j z$,
already quadratic. The part of the Lagrangian of this order is

$$
\mathcal L_2=\frac12\left[P z_T^2-2D z_T z_\theta-C z_\theta^2\right],
$$

$$
P=\frac r\alpha\left(\mathcal T+\frac{b}{2\pi r^2}\right)=\frac E{2\pi},
\quad D=\frac{Knl}{r^2},\quad
C=\frac\alpha r\left(\mathcal T-\frac{b}{2\pi r^2}\right).
$$

For a perturbation about the cyclic solution, the shift
of $\Phi_T$ at fixed charge first enters at order $z^2$
and its contribution to the reduced quadratic action
cancels against the momentum subtraction. Equivalently
the full linearized normal equation decouples.

Use the radial phase $\eta=\Omega T$ and denote derivatives
with respect to it by primes. Put

$$
d=\frac b{a r^2}=\frac{1-s^2}{1+s^2+2s\cos\eta},\qquad
h=\frac D{P\Omega}=\frac{\chi d}2.
$$

With $z=Z(\eta)e^{im\theta}$ the equation becomes

$$
Z''-2im h Z'-im h' Z+\frac{m^2}4(1-d^2)Z=0 .
$$

Writing $Z=\exp(im\int_0^\eta h)\,X$ gives a real equation

$$
X''+Q(\eta)X=0,\qquad
Q=\frac{m^2}4\left[1-(1-\chi^2)d^2\right].
\tag{1}
$$

The phase multiplier after a period is $e^{im\pi\chi}$
and has unit modulus. The matrix mapping $(X,X')$ through
a period has determinant one because the Wronskian is
constant. Thus an absolute trace above two proves exponential
growth for a mode. At equality one must still check for a
linear drift.

### Predicted controls and limitations

- For $m=0$ there is free motion of the center. At $m=1$
  a rigid tilt $Z\propto r(\eta)$ solves the original
  equation since $h r^2$ is constant and $r''/r=-(1-d^2)/4$.
  It therefore predicts a trace $2\cos(\pi\chi)$ for (1).
- At $s=0$ the trace is $2\cos(\pi m\chi)$ for every $m$.
  For $\chi=0$, the free normal velocities give linear drift.
- When $|\chi|=1$, (1) has constant frequency $|m|/2$
  at **every** amplitude. For $m\ne0$, both the reduced
  map and the phase factor acquired over one period are
  $(-1)^m$. The physical map is the identity. This is a
  neutral result for linear normal displacements. It does
  not address the remaining coupled in-plane disturbances.
- At compression, $Q<0$ for some interval for every nonzero
  mode if $\sqrt{1-\chi^2}>(1-s)/(1+s)$. At those phases
  the normal equation loses real characteristic speeds.
  Pure spatial winding always has such an interval for
  $s>0$. A finite width may cut off very large $m$.
  The sign alone need not imply a growing map over a cycle.

## Frozen mode and enclosure tests

Compute the real transfer map in (1) over a period for
$m=0,1,2,3,4,5,8,12$ and
$\chi=0,0.25,0.8,1$. First use $s=0.2$. Reserve
$s=0,0.02,0.1,0.4,0.65,0.92$. Compare DOP853 at two
tolerances. Require the error in trace divided by
$\max(1,|\mathrm{trace}|)$ below $10^{-6}$.
For rigid, stationary and chiral controls require
absolute error below $10^{-7}$. Check the original
complex equation with the mixed derivative independently
for $m=1,2,4$, all amplitudes and flows. Require the
normalized physical matrix error below $10^{-7}$.
Use determinant as an extra diagnostic when its evaluation
is well conditioned. Large entries can make its relative
roundoff error arbitrarily high. Make no stability claims
from near-boundary floating-point values alone.

Attempt a rigorous rational enclosure in the pure winding
$m=2$ sector first at $s=1/5$, then $1/10,2/5,13/20$.
Use the half-period map, its reflection and preservation
of the Wronskian. Double the partition up to 16384
intervals per quadrant if needed. Stop once at least one
growing case and one bounded case have been certified or
the budget has been exhausted. A single growing case
suffices to refute general normal stability.

## Validation

[Metric expansions](check_loop_modes.py) · [Rational enclosure](enclose_loop.py) · [Transfer matrices](loop_modes.py)

~~~sh
.venv/bin/python experiments/u002/check_loop_modes.py
.venv/bin/python experiments/u002/enclose_loop.py reserve
.venv/bin/python -m pip install -r experiments/field-requirements.txt
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u002/loop_modes.py simple
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u002/loop_modes.py reserve
~~~

Symbolic second derivatives of the original induced action
gave both quadratic forms. The phase elimination, tilt,
strain eigenvalues and reflected trace checks passed.
All 224 mode cases passed the trace comparison, worst
scaled change $2.36\times10^{-7}$. The 165 analytic checks
agreed within $3.39\times10^{-11}$. The 84 comparisons
with the original equation agreed within $1.03\times10^{-11}$
in scaled matrix entries. For the 168 matrices with entries
below 100 the determinant error stayed below $7.5\times10^{-12}$.

Selected traces of the reduced map are

| $s$ | $\chi$ | $m=2$ | $m=3$ | $m=4$ | $m=5$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.02 | 0 | 1.9053 | 1.4326 | 0.1193 | −2.6458 |
| 0.10 | 0 | −0.3690 | −11.5093 | −36.6266 | −62.3266 |
| 0.20 | 0 | −7.4787 | −43.5311 | −54.9465 | 240.7118 |
| 0.20 | 0.80 | 0.2065 | 1.3423 | −2.1033 | 1.7299 |
| 0.20 | 1 | 2 | −2 | 2 | −2 |
| 0.92 | 1 | 2 | −2 | 2 | −2 |

For pure spatial winding at $s=0.2$, the growing solution
in mode two increases by a factor about **7.34 per cycle**
in magnitude as long as the linearization applies.
At $s=0.1$ the same mode is bounded and mode three grows.
There is no generally safe breathing amplitude in these
examples even where a lower harmonic stays bounded.

### Independent rational certificate

Let the map over the first half period be
$H=\left(\begin{smallmatrix}u&v\\w&y\end{smallmatrix}\right)$.
Even reflection of the coefficient about $\pi$ gives
the next map $D H^{-1}D$, $D=\mathrm{diag}(1,-1)$.
The full trace is $2+4vw$ using $\det H=1$.

Integrate $X'=V,\ V'=-Q X$ over two quadrants.
In the first, $t=\tan(\eta/2)$ goes from zero to one,
$d=\rho(1+t^2)/(1+\rho^2t^2)$ and $\rho=(1-s)/(1+s)$.
In the second, use $t=\tan((\pi-\eta)/2)$ from one to
zero with reciprocal $\rho$. The positive interval lengths
use the Jacobian $2/(1+t^2)$ in both. The two Jacobian
and $d$ ranges follow from their endpoints. Enclose their
products by interval arithmetic.

For a step let $A,B$ bound its length times the absolute
coefficients multiplying $V,X$, respectively. For suprema
$M_X,M_V$ during this step,

$$
M_X\le |X_0|+A M_V,\qquad M_V\le |V_0|+B M_X.
$$

Substitution gives $M_X\le(|X_0|+A|V_0|)/(1-AB)$ for
$AB<1$, then a bound for $M_V$. Enlarge the starting
intervals by $A M_V$ and $B M_X$ to cover the step.
Use these ranges in the integrated equations for endpoint
intervals. Start from the two basis columns. The program
rounds intervals outward to multiples of $2^{-72}$ by
integer operations. Fractional decisions are exact.
This certificate uses the enclosure argument and code,
without machine verification of the ODE reduction.

With only 64 steps per quadrant the traces were enclosed in
$[-9.713,-5.346]$ at $s=1/5$ and $[-0.850,0.097]$ at
$s=1/10$ for $\chi=0,m=2$. Both comparisons decided,
so the larger enclosure cases were unnecessary.

**Decision.** Reject the unsupported pure-winding ring
as a robust breathing clock. Keep the null-current branch
as a more restrictive preparation of the same line action.
Test a [discrete version](crossings.md) with a local
emission law, then challenge the [proton comparison](moments.md).
