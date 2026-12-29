# U-002a.10 · Is an expanding perimeter also expanding in space?

## Protocol before trajectories

A [surviving material circuit](circumference.md) must
leave every finite length. Outside shortcuts could
still keep all its members close together. Measure
their separation in the **whole** graph. Compare
compact and dispersed control sets in the same world.
Distinguish survival, membership change and distance.

### Start and measurements

Use the first eligible [birth after arming at 63](../u005/loop_bit.md)
on the unprotected distinct graph from one. This birth
can be recognized from the changed neighborhood. The
child $w$ has two linked neighbors and one isolated
neighbor $x$ in its neighborhood. Uniformly choose a
square $w,u,z,x$ in lexicographic order of the pair
$(u,z)$, with $u$ one of the two linked neighbors,
$z$ a common neighbor of $u,x$ other than $w$.
Use key (83, ID). The detector guarantees a choice.
All choices have a part witness at $w$. No sign is
needed to identify or move the circuit.

Keep a separate [old sign](../u005/loop_bit.md) from
the link $wx$ as a diagnostic, with no effect on the
circuit. Check that every surviving sign and circuit
on this shared history give odd sum on the circuit.
Choose one current member uniformly with (84, ID, age).
When the old sign is still live, measure shortest odd
return length $L$ at that site. Predict

$$
L\le 2D+1,\qquad 2D\le k ,
$$

where $D$ is the largest ordinary graph distance between
two current circuit members and $k$ the perimeter. Test
whether length alone ever forces a growing diameter
in arbitrary snapshots without any bound on shortcuts.

At size multipliers 1, 4, 16, 64, 256 and 1,024 record
the following.

- Survival of circuit, sign and both. Record the cause
  of the first failure of the track. While it continues,
  count extensions, slides, shortenings and replacements
  on erasure. Count whether all four starting identities
  are absent from the current rim. Separately test the
  stronger condition that **every** member was born after
  detection. Either condition can reverse.
- Measure $D$ and the mean distance of distinct members.
  Compare $D$ against two sets of **equal** current size
  sampled anew in the same graph. Sample uniform live
  sites without replacement (85, ID, age). Also choose a
  uniform start and take the first $k$ sites of a
  breadth-first search, randomizing ties (86, ID, age).
  These controls compare spatial spread, not lifetimes.
- Report first return to four after reaching eight
  or sixteen. These are joint finite events within
  the histories. No minimum number of returns required.
  Log losses before reaching these thresholds. Use the
  512-change detection and eight-times-target growth
  caps. Every world continues after loss and must hit
  every target.

### Tests

Check the explicit carrier and eligible circuit against
a separate slow replay, including changes away from
the rim. Confirm parity when intact. Require whole
CPU/GPU files identical over the reserved histories,
including all distances. Use 3622–3629 for checks
through age 64 and 3630–3633 for full-size timing.
Use separate CPU controls for the small fixtures.
If acceptable, freeze at least 128 histories per group
from 140000 with two consecutive groups before production.
No device dependence in graph or sampling streams.

Require over half the circuits alive and more surviving
signs than circuits at 1,024. Among live tracks there
expect under half with no founding member and a majority
of members on average born since detection. Require
at least half the original cohort available for
comparisons through both 256 and 1,024. Use one
observation per graph. Require three graph standard
errors in both groups for each prediction separately.

Predict that mean $D$ is larger than the compact
control but smaller than the uniform control at
1,024. Expect a growing $D$ from 256 to 1,024 yet
a falling ratio $2D/k$. Try the earlier
[distance](../u001/distinct_growth.md) multiplier
1.486 for each of $D$ and $k$. Use absolute mean
paired forecast error plus three errors below 10%
of the final mean. Compare only circuits active at
both launches. Neither universal size scaling nor a
local time law follows from these population windows.

## Exact relation and controls

A surviving old sign is odd on the original square.
On an insertion, summing on the two replacement links
gives the original value. A slide also removes a
triangle boundary, with sum zero. Erasures reverse this
calculation whenever the sign survives. This proves
oddness on the tracked circuit. It does not guarantee
that an odd circuit will keep its shape, or that losing
this one destroys the old sign.

From a member $h$ choose a shortest-path tree. Some
rim link must have a [discrepancy](../u005/return_length.md)
because the rim sum is odd. Its two tree depths are
at most $D$. Thus $L\le2D+1$. The other bound comes
from the two arcs available on the rim. There is no
uniform lower bound on $D$ tending to infinity as a
function of perimeter alone. Take the paired fans
of [the return bound](circumference.md#optimality-within-a-class-of-bounds).
Every rim member lies within two steps of the shared
endpoint. Thus $D\le4$ at arbitrary length. At each
shared endpoint the two neighboring rim sites belong
to distinct parts, verifying an unfilled rim.

[Explicit cycles](test_perimeter.cpp) passed 25 changes,
including a fatal shortening, all four update types
and their inverse checks. For eight histories through
age 64 the [tracker](perimeter.hpp) agreed after each
change with direct candidate generation and checking
every pair on the rim. All joint signs agreed. The
[distance program](perimeter_trials.cu) produced
identical files on CPU, RTX 3090 and RTX 4090. Times
were .23, .37 and .34 s. On the four full-size
timing histories both cards matched CPU again, in .47
and .40 s against .80 s. One of the four lost the rim
to a chord despite retaining the sign.

Freeze **1,024 worlds per group**, IDs 140000–141023
and 141024–142047. Use six workers per card and split
worlds by queue. The timing histories do not enter
any comparison. Preserve both control comparisons
even if they fall on the same side of the rim.
