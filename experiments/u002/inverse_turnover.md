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

## A bound that survives changes of neighborhood

For uniform legal moves let $k$ be the number of roles yet
to switch. While the triangle lives on four or more sites,
a new role switches with probability $a=2kq$. Loss occurs
with probability $b\ge4q$. A repeated switch leaves $k$
unchanged. To obtain an upper bound ignore whether old IDs
are still present after all three roles have switched.

Let $u(0)=1$ and $u(k)=k\,u(k-1)/(k+2)$. Up to the first visit
to three sites, give a lost or stopped track value zero and a
completed track value one. A still living track has potential

$$
u(k)=\frac{2}{(k+1)(k+2)}.
$$

At $k\ge1$, conditional on all the history, its next mean value
is at most $a\,u(k-1)+(1-a-b)u(k)$. Subtract $u(k)$. The
change is at most $(2a/k-b)u(k)\le0$. Iterating for a finite
horizon bounds success by $u(3)=1/10$. Increasing the horizon
gives the same bound on ever succeeding before the boundary.
The three factors are $3/5$, $1/2$ and $1/3$ for getting
the next previously unswitched role ahead of a loss.

Now let $j=n-3$. [L-028](../u001/balance.md) gives birth
probability at least twice the contraction probability.
The mean of $2^{-j}$ cannot increase before a return to zero.
At zero its value is one. Starting at size $n$ the probability
of ever visiting three sites is therefore bounded by $2^{3-n}$.
Even allowing guaranteed success on every such visit, the
probability of full replacement in the original test is at most

$$
\min(1,1/10+2^{3-n}).
$$

This does **not** imply most histories approach the bound.
The replacement test can only pass if all three switches occur.
An old site returning via a merger can disqualify a track.

### Scope and reproduction

[Lean](../../verification/Universe/Turnover.lean) checks the
finite bounds for rational histories with the specified
inequalities. A mixture permits distinct future histories
within each outcome. The local graph counting, attribution to
a tracker, union bound and increasing-horizon limit are written
arguments. Histories can end early. No assumption about future
degrees staying fixed is required.

~~~sh
python3 experiments/u002/check_inverse_turnover.py
.venv/bin/python tools/verify.py
~~~

Use Python 3 standard library and the [project verification
environment](../../verification/README.md). Enumeration log
in `experiments/U-002a.03/` on the NAS.
