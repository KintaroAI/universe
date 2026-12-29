# U-004a.06 · Is radial direction built into a current meter?

[Local field experiment](waves.md) · [Continuum comparison](response.md)

## Observation and protocol

The first static comparison in A gave maximum transverse
fractions below $2\times10^{-9}$ for the settled walk. One
of its **radial** errors exceeded one percent. These readings
were exploratory for the direction question. This is a poor
basis for claiming that space has become isotropic.

**New prediction.** On a translation-invariant lattice, combine
ordinary link currents into a vector using the same weighted
link displacement as in [U-003b.03](../u003/cloud.md). For a
single point input, every scalar propagation step built as a
polynomial in the lattice operator should give an exactly
radial vector at every lattice probe, even on an anisotropic
lattice. Test by counting walks with fixed endpoints. Seek
a proof for arbitrary times, including pulses. Separate
direction from sign and angular constancy of magnitude.
A boundary can affect this after a return.

1. Use exact path counts on unit axial and extended cubic
   stencils through four steps. Include unequal positive
   weights by axis. Test the moment identity and two
   nonparallel displacements at the same distance. Try a
   sensor using different weights, and a site dependence of
   the propagation weights. Predict both can change direction.
2. Reserve steps five to eight, oblique long steps, a
   noncubic two-dimensional example and a deliberately
   broken signature. Check a general first-neighbor meter.
   After the point impulse each coefficient vector must
   lie along its link. For the two three-dimensional
   stencils predict that requiring radial response at
   every site through step four already fixes the ratios
   to those of propagation. Use exact matrix rank and
   retain any unexpected null vector.
3. As a separate observation check point data in A and B
   off axis. Predict maximum transverse fraction of the
   continuum current below $10^{-10}$ in each. The earlier
   walk data are excluded from this decision. Check the
   terminal walk equality separately from the transient
   before assuming a point input.
4. Interpolation is an extra operation. Test trilinear
   interpolation of current at a non-lattice probe. Predict
   at least one fractional transverse component above $10^{-4}$
   at sites $(7.5,3,1)$, $(5,5.5,4)$ or $(2,7.25,9)$
   against the infinite stationary reference. These sites
   are independent of the initial angular samples.

Reject the exact claim on any nonzero transverse component
under its hypotheses. Include every zero vector as a
separate outcome where needed. No stochastic tests. V-031
will address the discrete argument.

## An exact direction even when the strength is wrong

Write $e$ for a link displacement, $w_e$ its constant weight
and $p_n=A^n\delta_0$, where
$(Af)(x)=\sum_e w_e f(x+e)$. Define the first moment
$Mf(x)=\sum_e w_e e f(x+e)$, twice the vector meter for the
symmetric stencils. The subtracted center term vanishes since
$\sum_e w_e e=0$. Then

$$
(n+1) M p_n(x)=-x\,p_{n+1}(x).
$$

**Proof by paths.** Sum over the sequences of $n+1$ steps
starting at $x$ and ending at zero, weighting each by the
product of its link weights. The first displacement contributes
$Mp_n(x)$. Every position in the sequence contributes equally
because permuting the steps preserves both the weight and the
endpoint. The sum of all displacements of each sequence is
$-x$. This gives the identity, even with different weights in
different directions. It does require translation invariance
and commutation of steps. If the mean displacement is nonzero,
an instrument that subtracts a center term differs from $M/2$.

Consequently $M$ applied to **any polynomial** in $A$
acting on $\delta_0$ is parallel to $x$ or zero.
The [two-level update](../u003/current.md#discrete-control-and-reduction)
uses just such polynomials for a single fixed point source,
from rest, at every finite time before boundary influence.
Time-varying source strength is allowed. Any pointwise limit
with finite neighboring readings retains that property.
A negative coefficient can make the result point outward.
At the source the moment itself vanishes. The proof extends
to shifted sources one at a time. Their sum need not be radial
around any single point.

The direction alone therefore gives unusually little evidence
for isotropic physics. Consider the 18-neighbor stencil with
axial weight two and face weight one, rescaling all weights
together. Three-step endpoint counts at $(3,0,0)$ and $(2,2,1)$
are 32 and 30. Both radii are three and the corresponding
two-step moment vectors are exactly radial. Their magnitudes
differ. In real experiments compare vector **strengths**
at common radius, vary the meter and use moving probes
between grid sites.

## Tests

- [V-031](../../verification/Universe/Direction.lean) checks the
  commutation, single-power and polynomial identities with
  rational weights, commuting shifts on an arbitrary location
  type and scalar coordinates additive under those shifts.
  The coordinate-wise polynomial result checks a vanishing
  cross component. The path proof above works over the reals.
- Exact counts matched on all 1,251 initial and 13,856 reserved
  endpoint and step combinations. Noncubic, unequal and
  longer-link stencils also passed. At $(1,1,0)$ a mismatched
  sensor gave $(-4,-6,0)$ in scaled units. Changing the
  conductance of only the undirected link from the origin
  to $(1,0,0)$ also produced a transverse reading.
- Test a one-link meter
  $\sum_e b_e e [P(x+e)-P(x)]$. The coefficient vector on a
  single link must already lie along it by applying the
  meter to an impulse. Each cross component at a site is a
  linear equation on the $b_e$. Exact elimination over
  the first five inputs $n=0,\ldots,4$ gave 960 and 5,496
  nonzero rows respectively. Each system had nullity one
  with the propagation weights as a solution. This uniqueness
  is limited to the specified support and difference form.
- On the reserved point readings the maximum transverse
  fraction of the continuum magnitude was $1.28\times10^{-13}$
  or less over 192 off-axis readings in A and
  $2.63\times10^{-13}$ or less over 240 in B. These small
  residuals are consistent with rounding. The statement applies
  to exact arithmetic with the specified instrument.
- For each stencil all three interpolated probes had
  transverse fractions between 0.0019 and 0.0052. At
  $(5,5.5,4)$ the second stencil gave 0.00520, slightly
  larger than the first at 0.00505. Improving propagation
  alone does not imply a better trajectory calculation.

[Reproduce the checks](check_direction.py). Only the last
command requires the [U-004a.05 samples](waves.md).
Use Python 3.12 with the same packages as the
[lattice reference](lattice.md#results).

~~~sh
cd experiments/u004
../../.venv/bin/python check_direction.py small
../../.venv/bin/python check_direction.py reserve
../../.venv/bin/python check_direction.py interpolate
../../.venv/bin/python check_direction.py point /data/universe/experiments/U-004a.05
~~~
