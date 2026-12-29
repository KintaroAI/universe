# U-003b.04 · Can a crooked emission cloud be invisible outside?

[Local current](current.md) · [Direction problem](cloud.md) · [Probe rule](../u004/response.md)

## Protocol before exact examples

The previous angular design suggests using the same links
for emitted disturbances and ordinary current. Test whether
this removes the need to prepare an isotropic shell at all.
No symmetry assumption about the emitter's surroundings.

Start with a finite connected network, symmetric positive
conductance on each edge, and nonempty clamped outer boundary.
Use the steady linear current from rest. Send a mark from the
core. At each visited site choose whether to stop **before**
the next direction is drawn. If continuing, use the current
conductance to each neighbor divided by the site's total.
It may be an irregular region, a time limit, or a decision
depending on the entire past. Keep all flights off the clamped
boundary. Assume finite expected number of steps. A mark passes
without transferring inventory and ends in one local merge.

1. Predict that the difference between steady potentials for
   unit point loss and for expected terminal loss equals
   expected departing visits divided by total conductance at
   each site. All sites with zero such visits should see
   identical potential, and every bond between them identical
   current. Try to prove this for arbitrary stopping policies.
   Test immediate stopping, one hop, two hops, first exit
   from an asymmetric set and a decision using previous sites.
2. Try to reverse this result. Given a positive distribution
   of terminal losses, is exact exterior equality sufficient
   for such a mark process? Predict that nonnegative potential
   difference everywhere is necessary and, with support
   away from the boundary and no leakage, sufficient. Look
   for exterior equality masking an impossible interior.
   A successful converse must actually construct the process.
3. Start on paths, a small two-dimensional grid and an
   asymmetric weighted graph. With exact rationals compare
   transition trees, an absorbing chain and independently
   solved stationary fields as applicable. Reserve a nonconvex
   stopping region, a nonsymmetric graph with a cycle and nonuniform
   conductances, targets with mass at the core, two origins
   and controls using prospective direction selection or
   different transport weights. Seek the smallest offending
   graph by increasing size under stated boundary tests.
   Reject the claim on any unexplained nonzero exterior
   residual or failed reconstruction within its assumptions.
4. Keep a finite-time control. A delayed collision cannot
   reproduce the turn-on of an instantaneous sink. Seek a
   leading correction that a measurement can separate from the
   static degeneracy. Leave that comparison to a new test.

No random sampling or fitted mass. V-030 will check the finite
identity independently of any physical identification.

## A point and a cloud can have identical exteriors

**A mark can wander through an asymmetric cloud before
consuming one site. The stationary mean scalar field at every
site from which it never departs is exactly that of immediate
consumption at launch.** There is no need to aim the mark
uniformly into an external space or set a spherical surface.
The essential condition is that it chooses its next neighbor
with the same relative weights that carry ordinary current.

This is an application of the relation between
[random walks and network potentials](https://arxiv.org/abs/math/0001057)
and the [exit-frequency equations for stopped walks](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8A3B451B44952DD5FBC288FFC02D1DAA/S0963548310000118a.pdf).
The use of the same weights for a traveling excitation and
for ordinary space is a model choice.

### Identity

Let $a_{ij}=a_{ji}\ge0$ be the link weights and
$C_i=\sum_j a_{ij}$. Take an outer set held at zero
potential, reachable from every site. In fixed units, set

$$
(Lp)_i=\sum_j a_{ij}(p_j-p_i),\qquad -L P_s=s
$$

on interior sites with zero boundary values. The last
equation is the stationary [ordinary current balance](current.md)
for a unit total loss rate distributed like $s$. The solution
is unique. A harmonic difference with a positive maximum must
equal that maximum at every neighbor, then all the way to the
boundary. The same applies to a negative minimum. On a finite
network uniqueness of the homogeneous solution also gives
existence for any source.

Let $s$ now be the distribution of launch sites and $b$ the
distribution of terminal mergers. For each site let $v_i$ be
the expected number of departures of a single mark, including
repeated visits, and $u_i=v_i/C_i$ on interior vertices.
Set $u_i=0$ on the boundary. A stop at a site counts as an
arrival without a departure. Given the history and a decision
to continue from $i$, use $a_{ij}/C_i$ as the next hop
probability. Thus expected arrivals from neighbor $j$ are
$a_{ij}u_j$. Every arrival either departs or stops, so

$$
s_i+\sum_j a_{ij}u_j=b_i+C_i u_i,\qquad
b=s+L u .
$$

Hence $-L(P_s-u)=b$ with the same boundary values. Uniqueness
gives the useful identity

$$
\boxed{P_s(i)-P_b(i)=v_i/C_i .}
$$

It extends by linearity to any launch rate. On a bond between
two sites with no departing marks, the gradient current is
unchanged. A terminal site from which the mark never leaves
is included in the equality. A current meter using several
bonds must check all its endpoints. There is no assertion
that the point response is already spherical on a lattice
or Newtonian on an arbitrary graph.

The steady inward ordinary current from $i$ to $j$ is
$a_{ij}(P_b(j)-P_b(i))$ in the chosen direction. It equals
the point-loss current plus $a_{ij}(u_i-u_j)$, the signed
mean number of emitted marks crossing from $i$ to $j$ per
launch. The two currents can oppose each other. A mark is
passed by a change of state. It contributes no separate
volume to an ordinary crossing count. Charging a split
at launch would subtract the point response from the net
source and destroy the exterior signal.

## A converse with an interior test

Suppose $s,b$ are probability distributions off the boundary.
There is a stopping rule of this class avoiding the boundary
**if and only if** $u=P_s-P_b\ge0$ at every interior site.
Necessity follows from the identity. For sufficiency form a
local stop probability

$$
p_i=\frac{b_i}{b_i+C_i u_i}
$$

and set it to one for zero denominator. Take the next step
with the prescribed weights whenever the mark continues.
Summing $-Lu=s-b$ over interior sites gives
$\sum_{i\ \text{interior},\,j\ \text{boundary}} a_{ij}u_i=0$.
Nonnegativity forces $u_i=0$ at every neighbor of the
boundary. The rule stops there, so no path escapes. On a
finite graph there is a positive chance to reach a stop
in a bounded number of steps from any starting point.
Indeed choose a path to the boundary, stopping no later
than the first site on it where stopping is certain. This
gives a geometric tail by taking the minimum probability
over the finite set of starts.

The arriving visit counts $b_i+C_i u_i$ solve the linear
recursion of this absorbing process. The recursion has a
unique solution because the chance to continue for $n$ steps
tends to zero geometrically. Thus these are the actual expected
arrivals and multiplying by $p_i$ recovers $b_i$. The construction
can use a globally designed table of probabilities. A **forward**
walk, such as first exit from any chosen set, needs no such table.

### Exterior equality alone is insufficient

On a unit path in the order wall, observer, core, leaf,
the potentials at those four sites are $(0,1,2,2)$ for a
unit loss at the core and $(0,1,2,3)$ for a loss at the leaf.
The observer and its bonds agree. The difference is negative
at the leaf. Requiring four distinct roles makes this example
minimal. Of the four connected labeled graphs with the wall
adjacent only to that observer, all gave exterior equality
and three failed the interior test.

This is possible on a grid without a dangling branch. On the
interior seven-by-seven square start at one corner of the
eight-site ring around the center. Stop with probability
one half on that ring and surely elsewhere. Shift $1/1860$
of terminal probability from **each** of the four nearest
neighbors of the center to the center. All probabilities
stay nonnegative. Only the center potential changes. It
increases by $1/1860$ and was already equal there to that
of the initial point, so the reverse test fails.

## Verification and decision

[V-030 in Lean](../../verification/Universe/Stopped.lean)
proves a maximum principle, uniqueness, the shifted solution
and the identity given rational finite visit balance equations.
The probability argument, existence of the linear solve and
the constructive converse are written proofs. The first Lean
draft needed explicit rational subtraction simplification.
No assumption changed.

The [rational replay](check_stopped.py) checked 15 initial
distributions from finite history trees or absorbing chains
and 407 exterior bonds. Twelve reserved weighted distributions
included unequal launch weights at two origins and 18 exterior
bonds. Both nonconvex ring cases passed, including a finite
absorption probability on each visit. All feasible examples
were recovered by the converse. Choosing to stop after
previewing the next direction or using different link weights
changed the exterior on a path.

~~~sh
.venv/bin/python experiments/u003/check_stopped.py all
.venv/bin/python tools/verify.py
~~~

The calculation concerns mean static signals. Finite packets,
transients, a moving source, gradients measured inside the
cloud, and the mechanism of a merger are independent tests.
Carry the shared-link rule forward. Retain the designed shell
as an angular control.
