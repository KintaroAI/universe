# U-005b.01 · What can the interior moves conserve?

## Protocol before calculation

[Full reachability](../u001/reachability.md) prevents any
nonconstant function of unmarked shape from being conserved
by every move. Separate ordinary splits with sharing and their
inverses from the boundary actions at leaves, the pair and
singleton. This is an algebraic restriction on allowed moves.
Do not add labels or field variables. Keep connected simple
shapes on at least three sites.

1. Predict $D=2n-m$ classifies the connected components for
   ordinary moves. Any two graphs with the same $D$ should
   be connected with one spare site beyond the larger size.
   Test all pairs through five sites and the first counterexample
   to this prediction if any.
2. Look for an additive local representative. Allow general
   symmetric link weights depending on the two endpoint degrees,
   plus constant coefficients times the number of triangles
   and the number of bridges. This includes all sums of vertex
   functions of degree, by distributing each contribution over
   its incident links. Predict a single nontrivial direction,
   proportional to $\sum_v(4-k_v)=2D$. Test the linear constraints
   by exact elimination on finite degrees before using them
   as a general argument. Verify every local transfer and the
   exceptions using the actual output of the graph rewrite.
3. Restore a fallback in a path and require the same conservation.
   Predict the only solution vanishes. Check a wrong degree
   offset as a negative control. If local continuity survives
   only in the interior, test whether a simpler dynamics using
   just those moves can reproduce any earlier predictions.

Call the proposed signed sum **charge** for this calculation.
The name denotes a conserved count. No force, energy,
gravitational mass or electric charge is identified with it.

## Results

### Classification without a degree assumption

**Exactly the deficit labels the components.** An ordinary
split adds one site and two links. Thus $D$ is constant along
ordinary moves, including their inverses. Given two connected
graphs with the same $D$, grow the smaller by ordinary splits
to the size of the larger. A connected graph on at least three
sites always has some degree of at least two. The two graphs
now have the same link count. [Steps 1 and 2 of the construction](../u001/reachability.md#construction-for-arbitrary-size)
use only ordinary splits and their inverses, needing at most
one extra site. This proves the converse.

In particular **every invariant of unmarked shape** for the
ordinary dynamics is a function of $D$. This includes functions
that depend on the whole graph. The full model reconnects the
components by adding or removing a single unit of $D$.

### A local continuity equation

Take the integer value $q_v=4-k_v$. Then $Q=\sum_v q_v=2D$.
A split with sharing has the following complete accounting.

| Site | Degree change | Change in charge |
| --- | ---: | ---: |
| Parent $v$ | 0 | 0 |
| Transferred neighbor $x$ | 0 | 0 |
| Shared neighbor $y$ | +1 | −1 |
| New child $w$ | created with 3 | +1 |
| All other sites | 0 | 0 |

Use zero for the value of an absent site. An ordinary split
sends one unit along the new link from $y$ to $w$. Its inverse
sends it back on that link immediately before deletion. This
is a discrete continuity law. For any set of fixed site
identities, including slots for future births, the change in
its total equals the signed number of transfers across its
boundary. A moving region also requires the usual
[membership correction](../u003/balance.md).

The no-sharing fallback introduces a degree-two child without
a balancing transfer. $Q$ rises by two, and reversing the move
lowers it by two. At a singleton the parent loses one unit and
the new leaf gets three, again a net source of two. Applying a
different offset, for example $3-k_v$, changes the total by
minus one even on an ordinary split.

### Why this local expression?

Allow an arbitrary symmetric real link weight $h(i,j)$ on
endpoint degrees. Add $\alpha$ times the triangle count and
$\beta$ times the number of bridges (links whose removal would
disconnect the graph). Require conservation for every ordinary
move on **all** connected graphs of size at least three.

**Endpoint separation.** In a tree take a parent $v$ of degree
two, transferring its leaf $x$ and sharing $y$ of degree
$c\ge2$. Let $z$ be one of the other neighbors of $y$.
Vary the degree $d$ of $z$ by attaching leaves to it. In the
change of total weight only $yz$ has a contribution depending
on $d$. The triangle count rises by one and the bridge count
falls by one for every such tree. Subtraction gives

$$
h(c+1,d)-h(c,d)=h(c+1,2)-h(c,2)\quad(c\ge2,\ d\ge1).
$$

Summing these differences from degree two and using symmetry
gives $h(i,j)=s(i)+s(j)$ with $s(i)=h(2,i)-h(2,2)/2$. This
covers every link except $(1,1)$, absent above the pair.
The link sum is therefore the site sum of $f(i)=i\,s(i)$.

**Three witnesses.** Write $A_c=f(3)+f(c+1)-f(c)$, the change
in the site sum when sharing a degree-$c$ neighbor.

- On a tree, including $c=1$, conservation requires
  $A_c+\alpha-\beta=0$.
- On a triangle with a pendant leaf, let the attachment transfer
  the leaf and share a triangle neighbor. One new triangle,
  unchanged bridge count. Thus $A_2+\alpha=0$ and $\beta=0$.
- At that same attachment transfer a triangle neighbor and
  share the leaf. The old triangle disappears, a new one
  appears, and the leaf link ceases to be a bridge. Hence
  $A_1-\beta=0$ and $\alpha=0$.

Now $f(c+1)=f(c)-f(3)$ gives $f(c)=(4-c)f(3)$ for all positive
degrees. Conversely this works by the explicit transfer
above. Restoring an ordinary leaf fallback forces $f(2)=0$,
so every such $f$ vanishes. The full shape result is stronger
still, covering the pair and singleton separately.

### Checks and scope

[Exact Python checks](check_charge.py) used 7,844 verified
transitions via common representatives covering all 69,787
unordered same-deficit pairs in seven sectors through five
sites. On 13,788 ordinary splits, 816 fallbacks and one
singleton split the change agreed at every site. Integer
elimination of the witness equations for maximum degree 3
through 12 gave exactly one free direction in each case.
At degree 12 there were 79 unknowns with rank 78, or 79
after adding the fallback. Each test also checked that the
predicted vector solves the ordinary equations.

[Lean](../../verification/Universe/Charge.lean) proves endpoint
separation, uniqueness and the fallback consequence for
rational coefficients given the witness equations. The graph
reduction, the real-valued argument and the physical scope
are separate. The signed transfer does not imply a long-range
force, positive energy or production of mass.

From the repository root run the following. Python uses the
standard library, with the [project toolchain](../../verification/README.md)
for the formal audit. NAS `experiments/U-005b.01/check.txt`.

~~~sh
python3 experiments/u005/check_charge.py
.venv/bin/python tools/verify.py
~~~
