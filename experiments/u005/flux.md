# U-005b.02 · Does a conserved charge imply a bounded flux on links?

## Protocol before the field test

On a snapshot of the [neutral ordinary model](../u001/ordinary.md)
write $q_v=4-k_v$ and $\sum q_v=0$. Ask if the state itself
can support an antisymmetric real number $F_{uv}=-F_{vu}$ on
each link, with $\sum_{v\sim u} F_{uv}=q_u$ at all sites.
This is a diagnostic divergence equation. The [event current](charge.md)
has a different role, explaining **changes** of $q$. Neither
a long-range force nor a specific field is included in the
graph rule. No field influences sampling.

1. Let $\lambda$ be the minimum possible maximum absolute
   flux on any link. Predict it equals the maximum, over
   nonempty proper sets of sites $S$, of
   $|\sum_{v\in S}q_v|/|\partial S|$, where the denominator
   counts links leaving $S$. Require a feasible flow and
   an attaining cut for every answer, with a special case
   for zero charges. Check against every cut of every
   connected labeled neutral graph through seven vertices.
2. Test the natural unit choice, $|F|\le1$. Predict this is
   equivalent to an orientation with exactly two outgoing
   links from every site. Compare to independent orientations
   on small graphs. Predict a split can preserve this property
   starting at the complete graph of five sites, but its
   reverse need not. Seek the smallest obstruction and test
   whether any fixed larger ceiling survives across shapes
   without leaves.
3. Compare growing neutral graphs from the complete five-site
   seed with a pure split control. Under pure splitting retain
   uniform selection of the complete ordinary splits. Use
   fresh graph IDs and determine an affordable scale after
   exact small checks and timing. Expect unit flux failures
   in growing ordinary graphs even in some without leaves.
   The first two [validation graphs](../u001/ordinary.md)
   already had zero and one leaf at 65,536, respectively.
   Never condition the primary test on absence of leaves.

Use integer residual capacities and compare exact rational
answers. Any mismatched primal or cut certificate halts
production. If unit flux holds only for the control, explain
the loss on a specific legal inverse before adding new rules.

### Validation and frozen trials

[The cut and orientation controls](test_flux.cpp) passed.
Two independent validation IDs 3020–3021, with pure and
mixed continuations, took 11.33 s on two CPU workers through
65,536. Both ordinary graphs required more than unit capacity
there, including one without leaves. The pure cases stayed
below one. These cases are excluded from outcomes.

Use two cohorts of 64 histories per arm, IDs 7200–7263 and
7264–7327. Sample at 127, 4,096, 16,384 and 65,536. The mixed
sampler has [the original keys](../u001/ordinary.md) and a
cap of eight times final size. The pure arm always splits,
drawing from the same streams for parent, transferred neighbor
and sharing choice, with no event draw. Require all arrivals,
both certificates, and no unit failure in any pure control.
Predict more than half the mixed histories will require above
unit capacity at 65,536, by three graph standard errors in
both cohorts. Require at least one such example with no leaf
in each cohort. Report the exact capacity distribution and
all smaller crossings. No fit or force law is part of the test.
