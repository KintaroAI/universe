# U-003b.05 · Can a moving disturbance look exactly like a pulsing point?

[Static identity](stopped.md) · [Registered cloud and pulse](../u004/waves.md) · [Continuum response](../u004/response.md)

## Test before calculation

Use the undamped three-dimensional continuum from rest.
One unit of emitted marks ends in a nonnegative normalized
distribution of loss displacements $X$ and flight times $T$
relative to launch. Assume compact support. The observation
at a distant fixed direction is the coefficient of $1/r$ in
the scalar signal after subtracting the point propagation
time $r/c_s$. No incident signal. Allow any one common
delay to calibrate the origin of time. Repeat an arbitrary
input pulse with finite variance and nonzero integral.

- Predict an irreducible variance of arrival time with a
  lower bound from the mean squared endpoint radius. Ask
  whether the static equivalence can survive for **all**
  pulses outside a cloud. Try to defeat the bound using
  correlations between endpoint and time. Include a
  single-direction cancellation as a negative control.
- Use six axes and an independent rotated set. Test exact
  moment arithmetic on the registered walk at 7 and reserve
  the 19-point walk. Use the previously specified ramp,
  switch and pulse units for a scale estimate. Extend the
  axis identity to any distribution with finite second
  moments. V-033 will check the finite arithmetic.
- Predict that asymmetric stopping can leave a directional
  variance even when the static mean has no residual and the
  first arrival moment agrees across directions. Seek a
  local criterion removing this residual. Check walks with
  endpoint-independent stop counts and preview as controls.
- Use a unit mass at two different delays with opposite
  displacements to test the distinction between a common
  filter and a common pure delay. No data fitting or random
  sampling. Failure of the variance forecast for a positive
  nontrivial cloud at all six axes rejects the bound.

Then translate the source uniformly and ask where its effective
center lies. Preserve a point source as the control.

## Result for a compact cloud

For a unit impulse launched at time zero, the retarded delay
in direction $n$ is $T+(|rn-X|-r)/c_s$. The amplitude
relative to the point is $r/|rn-X|$. At large $r$ these tend to

$$
Y_n=T-n\cdot X/c_s,\qquad 1 .
$$

Thus the leading far pulse is a convolution with the
distribution of $Y_n$. For a positive input with finite
first and second moments, normalize by the integrated rate.
Its mean and variance add to the terminal delay's. For a
signed pulse the transfer calculation still makes sense
but the variance interpretation of the input need not.
For **any** common time shift $a$, average over the positive
and negative directions of an orthonormal triad,

$$
\frac16\sum_n \mathbb E[(Y_n-a)^2]
=\mathbb E[(T-a)^2]+\frac{\mathbb E|X|^2}{3c_s^2}.
$$

Minimization gives $a=\mathbb E T$. The best six-direction
mean square mismatch therefore vanishes only for a point
with a fixed delay. [V-033](../../verification/Universe/Arrival.lean)
proves the finite identity and equality case with positive
rational weights. The calculation uses just pairwise
cancellation and the squared length identity, so finite
second moments suffice for the continuum moment identity.

Subtracting a **different** delay per direction instead gives

$$
\frac16\sum_n {\rm Var}(Y_n)
={\rm Var}(T)+
 \frac{\mathbb E|X-\mathbb E X|^2}{3c_s^2}.
$$

A displaced point can mimic the width in every direction,
but will have different mean delays. Equal weights at
$(T,X)=(1,-e_x),(3,e_x)$ with $c_s=1$ give a perfect
common arrival at 2 along $+x$ alone. Along $-x$ the
variance is 4. The **common time shift** restriction is
substantive. A point followed by a temporal *filter* is a
different comparison. For example a uniformly emitting
spherical shell at fixed time has a uniform distribution of
$Y_n$ of width $2R/c_s$ in every direction.

## When the shape becomes visible

Let a symmetric walk have independent centered increments
with covariance $\sigma^2 I$, an adapted bounded stop count
$N$ and time per hop $\ell$. Use $X_j$ for position after
$j$ hops and $X=X_N$, $T=\ell N$. At every continued step,
the expected increment is zero, and the expected change of
$X_jX_j^\top$ is $\sigma^2 I$. Summation gives $\mathbb E X=0$
and $\mathbb E XX^\top=\sigma^2\mathbb E[N] I$. Moreover,

$$
\mathbb E[N X_N]
=\sum_{j\ge0}\mathbb E[1_{N>j}X_N]
=\mathbb E\sum_{j<N}X_j = D.
$$

This uses the zero conditional mean of all the remaining
increments after deciding to continue. It identifies the
first spatial moment of **departures** as the directional
information in the variance.

$$
{\rm Var}(Y_n)=\ell^2{\rm Var}(N)+
 \sigma^2\mathbb E[N]/c_s^2 - (2\ell/c_s)n\cdot D .
$$

The [previous walk](../u004/waves.md#frozen-production-comparison)
has $\ell=2,c_s=1$. It stops early for positive $x$ and
then negative $y$. Results below use the continuum with the
same discrete endpoint distribution. They refer to a
distant sensor. They are not fits to finite-radius grid data.

| Rule | Mean delay | $D$ | Variance along $+x$ | Along $-x$ | Six-axis average |
| --- | ---: | --- | ---: | ---: | ---: |
| 7 | 44/9 | $(-11/36,1/4,0)$ | 353/81 | 155/81 | 254/81 |
| 19 | 217/48 | $(-41/96,7/24,0)$ | 12923/2304 | 5051/2304 | 8987/2304 |

The normalized ramp pulse in U-004a.05 is the convolution
of a uniform draw over the switch interval and a beta(9,9)
density over the rise duration. Its variance is
$L^2/12+R^2/76$ for switch time $L$ and rise $R$. The
19-point cloud adds 0.94% to A's variance and 0.55% to B's
on the six-axis average. Reversing every spatial choice
for half the launches removes the directional split while
retaining the average. A fixed three hops also removed the
split. Preview already changed the first moment.

~~~sh
.venv/bin/python experiments/u003/check_arrival.py simple
.venv/bin/python experiments/u003/check_arrival.py reserve
~~~

The [exact check](check_arrival.py) covered 12 clouds and
144 readings including a rotated orthonormal triad. The
first Lean draft used an unavailable comparison lemma.
A direct sign split proves positivity.

**Decision.** Reject a delayed but otherwise unchanged point
pulse. Ask whether a [local waiting rule](filter.md) can make
the **entire** exterior of a stopped walk equal to a point
with one common time profile, even on the discrete network.
