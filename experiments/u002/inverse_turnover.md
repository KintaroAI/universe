# U-002a.03 · How often can a triangle replace all three corners?

## Protocol before proof and enumeration

Consider any triangle on a connected graph. Use [the switching
tracker](triangles.md) without changing the graph or introducing
rates that depend on the triangle. A successful switch moves
one role to a new child. Full replacement requires all three
roles to switch before the triangle is lost, and all original
sites to be absent from the marked triple. Repeated switches of
the same role count only once for the first condition.

Test all [three inverse samplers](../u001/balanced_growth.md),
starting with uniform complete choices. Count opportunities
in [units of transfer ticks](../u003/lineage.md). Let $q$ be
the step probability of one specified channel, so one such
clock has mean increment $2q$. Predict the following.

1. Under uniform legal choices each living corner switches with
   conditional probability exactly $2q$. On four or more sites
   the whole triangle is lost with probability at least $4q$.
   For original and matched moves each switch probability is
   at most $2q$ and loss probability is at least $4q/3$.
   Find equality cases. Test the formulas directly against
   output graphs for every marked triangle in every connected
   labeled graph through five sites. Keep a separate test
   of a bare triangle and moves to or from it.
2. Under uniform moves the chance of replacing all three
   corners **before losing the triangle or returning to three
   sites** is at most 10%, over any horizon. Do not assume
   independent trials with frozen rates. Bound the correction
   for a visit to three sites starting at size $n\ge4$ by
   $2^{3-n}$. Seek a finite rational proof in Lean. A single
   counterexample in the specified domain defeats the bound.

An initial idea that the enclosing graph could never shrink to
a bare triangle while the track lives has a direct objection.
In a diamond (two triangles sharing an edge), let an outside
corner absorb an endpoint of the shared edge. Identifying that
endpoint with the outside site leaves a triangle. Test this
case explicitly. A ceiling that forbids splits and an instrument
that allows jumping to unrelated triangles are outside the test.

A low turnover probability can coexist with much better
persistence than a control. This bound alone neither explains
matter nor excludes it. Follow with a comparison matched on
initial risk if enough such pairs occur without planting them.

## Conditional switch and loss weights

Write $k_i$ for the three degrees and $c_i=k_i-1\ge1$. Let
$R$ contain the directed edges $(v,w)$ inside the marked triple
whose quotient onto $v$ is legal. Along these edges this means
$k_w=3$ with exactly one common neighbor. The degree-two
exception requires a leaf as survivor, impossible inside
a triangle. As in [L-009](triangles.md), a transfer of either
of the two triangle links by role $i$ needs to share the
remaining corner for a switch. Every other transfer on those
links loses the pattern. An internal contraction identifies
two roles. An external contraction carries the triangle intact
even when a marked site is erased.

Multiplying each entry by $q$ yields the one-step probability.

| Sampler | Switch of role $i$ | Loss of triangle |
| --- | ---: | ---: |
| Original | $2/c_i$ | $2\sum_i(1-1/c_i)+\#R$ |
| Matched | $2/c_i$ | $2\sum_i(1-1/c_i)+\sum_{(v,w)\in R}1/c_v$ |
| Uniform | $2$ | $2\sum_i(k_i-2)+\#R$ |

On four or more sites at least one external link is needed.
For uniform moves, two or more such links give loss weight
at least four from splits alone. With just one, the degree-three
corner can be erased into either of its degree-two partners,
adding two to the split cost of two. The pendant triangle
attains four. For the other samplers, two corners of degree
at least three already cost at least two. A single such corner
of degree three costs one plus both contractions. At degree
four or greater the split cost is at least $4/3$. A triangle
with two leaves attached to one corner attains that lower bound.

A bare triangle costs zero. A chorded four-cycle can reach
it without losing the track. The [output-graph enumeration](check_inverse_turnover.py)
confirmed this case, all 1,149 marked triangles on three to
five sites and all three weight formulas. Uniform loss met
the floor 132 times. Each of the other two met its own floor
60 times.
