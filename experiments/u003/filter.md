# U-003b.06 · A time profile that hides all departures

[Arrival restriction](arrival.md) · [Discrete transport](current.md) · [Static case](stopped.md)

## Forecast before calculation

The failure for a pure time shift leaves a more useful question.
Can every exterior probe at **every step** see the same field as
a point emitter with a common causal time profile? Preserve
actual terminal mergers as nonnegative sinks. Use the existing
undamped discrete wave law, fixed symmetric link conductances,
a quiet history and a fixed outer reservoir. No negative
deposits, no external field imposed and no information from a
distant probe in the local recipe.

1. Seek a local replacement of one moving mark by a mark
   waiting at the same site. Require identical exterior and
   a positive normalized distribution of integer delays for
   both. The wave equation away from the probe relates a
   neighbor average to a three-time expression on site.
   Test whether timing jitter can avoid signed coefficients.
   Write $z=c_s^2\tau^2\sum_j a_{ij}$ with step $\tau$.
   Predict deterministic hop timing fails for $z<2$ in this
   three-time construction, but two consecutive hop delays
   suffice for $1\le z<2$. Include a smaller $z$ as a
   control. Find a sharp minimum width within this recipe.
2. With a finite number of allowed moves, switch to waiting
   after a stopping decision. Require exact agreement with
   one time-filtered point even for an asymmetric stopping
   policy, if the local delay distributions make the same
   point profile. Do not assume translation invariance for
   the argument. Check whether unequal total conductance can
   also work. Attempt to allow general graphs and pulses.
3. Compare independently evolved exact rational fields at
   every step and exterior site. Test the center itself and
   the stopping set separately. Compare with naive immediate
   loss, preview and wrong conductance. Include a graph with
   cycles and a clamped wall, and the 7-point cloud.
   Reserve the full 19-point asymmetric walk. Predict zero
   exterior residual for the waiting rule and nonzero
   residuals for the controls. Check costs, mean delay,
   variance and at least one wall reflection. Use Z3 and
   an explicit witness to challenge the width claim.
   No random seeds.
4. V-034 will check the algebra of a local replacement.
   A mismatch under the stated hypotheses rejects exact
   equivalence. Record what timing information must be
   supplied to the mark. Distinguish equality of mean fields
   from equality of individual event histories.

## One hop can be replaced by one wait

Use $h=\tau^2c_s^2$ and positive total incident conductance
$a_i=\sum_j a_{ij}$. An initial mark at $i$ takes a step to
$j$ with probability $a_{ij}/a_i$. Give that step a delay
distribution $D_i(k)$ in update units, independent of
direction. Require $D_i(k)=0$ for $k<1$. Compare consumption
at the endpoint to consumption **at $i$** with time profile

$$
W_i(k)=D_i(k)+
\frac{D_i(k-1)-2D_i(k)+D_i(k+1)}{z_i},
\qquad z_i=h a_i .
$$

This is a recipe computed in advance, with no look ahead
at the transport. For appropriate choices both distributions
are positive or zero and have total mass one. A hop delay
of at least two also makes every wait strictly positive.

In the undamped [update](current.md#discrete-control-and-reduction)
subtract the motion solution from the waiting solution.
Their scalar difference is exactly

$$
P_{\rm wait}(k,x)-P_{\rm move}(k,x)=1_{x=i} D_i(k)/a_i.
$$

Indeed take its second difference divided by $h$, minus
its weighted spatial Laplacian. At site $i$ the result is
$W_i(k)$. At each neighbor $j$ it is $-a_{ji}D_i(k)/a_i$,
exactly minus the moving source by symmetry. Everywhere
else it vanishes. The two quiet levels match and determine
the whole solution. Source rates here are discrete impulse
weights. A common change of units multiplies both responses.
[V-034](../../verification/Universe/Waiting.lean) proves the
history identity under the linear column relation, with one
index offset for the initial level. It allows another common
source already in both histories.

### How much jitter is needed?

The mean of $W_i$ equals that of $D_i$. Its variance is
larger by $2/z_i$ in **squared step units**. This follows by
shifting indices in the second moment. For a deterministic
hop, $W_i$ has a negative center if $z_i<2$. Instead put
half the mass at each of two adjacent hop times. The four
successive wait weights then are

$$
\frac1{2z_i}(1,\ z_i-1,\ z_i-1,\ 1).
$$

This works even at $z_i=1$. For the 19-point solver with
$h=1/4$ a coin choosing a two- or three-step hop replaces
a coin choosing a one- or four-step wait. If a slower mark
is needed, shift **both** ranges by the same integer.

For general $z>0$, let $L$ count positions from the first
to the last possible delay, including gaps. Place the hop
weights in a vector $d$ of length $L$. The outside wait
coefficients are always nonnegative. The inside condition
is $A d\ge(2-z)d$, where $A$ adds the left and right
neighbors and uses zero outside. The vector
$u_j=\sin(\pi j/(L+1))$ for $j=1,\ldots,L$ is strictly
positive with $Au=2\cos(\pi/(L+1))u$. Multiply the inequality
by $u^\top$ for necessity. Normalize $u$ as $d$ for
sufficiency. Thus the sharp condition for this construction is

$$
2\cos\!\left(\frac{\pi}{L+1}\right)\ge2-z.
$$

V-034 also checks the necessary two-slot bound. The general
argument above does not address other ways of hiding a source.

## After a decision to stop

Allow $N$ attempts. Any decision to stop must precede the
next draw of direction and hop delay. Once stopped at step
$k$, wait there for $N-k$ successive independent draws from
a **common** $W$. The mark then causes one loss. An active
mark moves normally until the next decision or the last step.
This changes times but leaves the static terminal sites
unchanged.

Work backward from the last attempt. Each continued hop
can be replaced by the common wait with scalar disagreement
only at the departure site. Earlier steps now lead to the
same remaining time profile regardless of their endpoint.
Convolving a localized discrepancy with a time distribution
keeps it localized. Induction gives a point at launch with
delay law $W^{*N}$, the $N$-fold convolution. This holds for
any sequence of launches. For a departure at site $i$ after
$k$ attempts, with arrival mass profile $f$, the point field
exceeds the moving field there by the contribution

$$
(f * D_i * W^{*(N-k-1)})(t)/a_i.
$$

Add over departures, including repeated visits. In steady
operation this recovers the [static visit count](stopped.md).
Scalar and shortage are identical off departure sites.
Compare currents only on bonds with **both** endpoints off
those sites. The equality is for linear mean fields. A single
random mark cannot split its one loss among all endpoints.

Different $z_i$ need not spoil a common clock. For finitely
many distinct $z$ take one feasible pair $(D_z,W_z)$ for
each. Use the convolution of all $W_z$ as the common wait.
At a vertex of type $z$ convolve $D_z$ with all the other
wait laws. The temporal second difference commutes with
convolution. This costs extra delay and knowledge of the
allowed conductances. A regular graph needs no type list.

## Exact tests

[Direct integer evolution and Z3 check](check_filter.py)

~~~sh
.venv/bin/python experiments/u003/check_filter.py simple
.venv/bin/python experiments/u003/check_filter.py reserve
~~~

The solver found positive normalized profiles allowing zeros
and excluded every shorter span, 23 exclusions in total.

| $z$ | 1/7 | 1/4 | 1/3 | 1/2 | 2/3 | 1 | 3/2 | 2 | 5/2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Minimum $L$ | 8 | 6 | 5 | 4 | 3 | 2 | 2 | 1 | 1 |

For three attempts use the earlier asymmetric policies on
cubes with clamped walls at radius four in maximum norm.
In the cycle test, use seven sites with two chords, one
of weight two, and a tail to a clamped vertex. There
$z$ takes three values. Compare the fields for steps
0 through 48. All arithmetic is exact.

| Graph | Scalar comparisons | Departure sites | Nonzero inside | Nonzero outside | Point time mean | Variance |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Cycle and tail | 490 | 5 | 103 | 0 | 21 | 29/2 |
| 7-point | 16,807 | 18 | 86 | 0 | 15/2 | 19/4 |
| 19-point | 16,807 | 54 | 246 | 0 | 15/2 | 27/4 |

The predicted **interior values** also matched at every
time. Moving the wall changed exterior values in all three
tests. Ending immediately, biasing the first direction or
previewing the next direction each produced exterior
discrepancies for every graph.

**Decision.** A fixed stage budget and a choice of local
delays can remove the entire exterior signature of a cloud
relative to a **filtered** point on this grid. The
[finite width requirement](arrival.md) survives. This
construction uses linearity and a shared update clock.
It does not cancel the distance a source travels during
the delay. Test that distance next.
