# V-010 · How much splitting survives the loss of a parent label?

**The sharp lower bound at mean degree at least four drops from
$10/11$ to $453/527$ (about 85.96%).** Below that density a graph
with three or more sites still has at least $5/7$ births. Both
statements concern the next change on a fixed connected graph.
Neither predicts how often a growing history visits any one graph.

## Predictions before the held-out test

Keep the finite connected simple graphs and legal rewrites of
[U-001g.14](../experiments/u001/distinct_moves.md). Give each
resulting labeled adjacency one vote, with the same fresh identity
on every candidate birth. Let $B',C'$ count births and deaths.
The observable is the conditional probability $B'/(B'+C')$ per
accepted change. There are no random draws or fitted coefficients.

For $n\ge3$ and $m$ links predict

$$
B' + 14(2n-m) \ge 6 C'.
$$

This gives at least $6/7$ births at mean degree four or higher.
Expect [the old equality graph](../experiments/u001/branch_bias.md)
to give $17/19$ and refute the old $10/11$ threshold. Check the
one- and two-site rules separately. Count the two instructions
erasing the middle of a three-site path only once.

A second conjecture exploits connectedness. When $C'>0$, predict

$$
74B' + 1072(2n-m) \ge 453 C'.
$$

Try three complete graphs of order nine joined to 37 triangles,
with all triangle sites of degree three, as an equality test.
Also check the independently proposed $2B'\ge5C'$ at all densities.
Any counterexample rejects the corresponding bound. Use analytic
arguments and Lean on the census. Leave the reserved six-site test
of full labeled outputs to the independent experiment.

## What counts once

Let $k$ be a site's degree and $t$ the number of edges among its
neighbors. Write $b$ and $r$ for the site's contributions to $B'$
and $C'$. For $n\ge3$,

$$
b=k\max(1,k-1)-t.
$$

A shared split identifies the old link it removed and the third
neighbor of the new child. Both ends of that link can be the parent
exactly when those three sites form a triangle. Such a link has two
instructions and one result. Each triangle therefore costs three
births across the graph. Assigning one unit of this loss to each
corner gives the formula for $b$. It provides an accounting identity.
It does not identify the parent of an observed birth. A transfer
without sharing could have two presentations only on an isolated pair.

The [inverse criterion](../experiments/u001/inverse.md) fixes the
erased site. With degree three, either endpoint of an isolated
neighbor edge can restore its link to the third neighbor. These are
different links. If the neighbors instead form a path, its two ends
restore the same missing link. With degree two, a leaf must survive
the contraction. If both neighbors are leaves, either instruction
restores the same link. Thus

| Erased site | $r$ |
| --- | ---: |
| Degree two with at least one leaf neighbor | 1 |
| Degree three with $t=1$ | 2 |
| Degree three with $t=2$ | 1 |
| Otherwise | 0 |

The singleton has $(B',C')=(1,0)$. A pair has $(1,2)$ because
inserting the child between the ends has one result and either
identity may survive the reverse to one site. The three-site path
has $(4,1)$. The ordinary census above starts at three sites.

## How the old bound fails

In the [20-site control](../experiments/u001/branch_bias.md),
the complete graph on five hubs contributes ten triangles and
the five satellite triangles contribute five. Each degree-three
site has $t=1$. The 300 complete births become 255 while all 30
deaths stay distinct. The birth probability is $17/19$.

A smaller example uses a clique on $0,\ldots,4$ and a triangle on
$7,8,9$. Join site 5 to $0,1,7$, site 6 to $2,3,8$, and site 9 to
site 4. The five hubs have degree five and the remaining sites have
degree three. The same graph gives $130/(130+10)$ under complete
instructions and $91/(91+10)$ under distinct changes. The latter
falls below $10/11$. The ten-site construction makes no minimality
claim.

## Bounds from one neighborhood at a time

At every site

$$
b+7(4-k)\ge6r.
$$

At degree three use the table above. Equality holds at $t=1$.
Degree two has $r\le1$. Elsewhere $r=0$ and $b\ge k(k-1)/2$.
The remaining inequality is $(k-7)(k-8)\ge0$ for integer $k$.
Sum over sites and use $\sum k=2m$ to obtain the first prediction.

For the bound independent of density, $2b\ge5r$ except at degree
two with a leaf neighbor. There $2b=4$ and $5r=5$. Each leaf has
$2b=2$ and $r=0$ and can supply one unit to its only neighbor.
Summing after these transfers proves $2B'\ge5C'$.

For equality, take four disjoint triangles. Join each pair of
triangles by one edge, using each corner exactly once. Every site
has degree three and $t=1$, giving $B'=60$, $C'=24$ and a birth
probability of $5/7$. Two copies and a separate clique of order eight
give mean degree four and a birth probability of $6/7$. The latter
example concerns the local census without connectedness.

## Why connectedness improves the bound

The $6/7$ argument allows a site to have degree seven or eight and a
complete neighborhood at no extra cost. A connected graph with a
legal death must have a way out of each such clique. The missing
links at its exits improve the bound.

Consider a graph with $C'>0$. For a vertex $v$ of degree $h$ define

$$
S_v=37b_v+268(4-h)-\frac{453}{2}r_v.
$$

We will show $\sum S_v\ge0$. At degrees up to three this follows
locally from $b_v+7(4-h)\ge6r_v$ and $r_v\le2$. At larger degrees
let $d$ count missing unordered pairs in the neighborhood. Then

$$
S_v=37\binom h2-268(h-4)+37d.
$$

The first two terms can be negative only at $h=7,8,9$, where they
equal $-27,-36,-8$ respectively. One missing pair covers each
shortfall. Only vertices with complete neighborhoods need help.

### A transfer schedule for the proof

Let $c$ be the number of common neighbors on an edge from $v$. The
quantity $h-1-c$ counts the missing pairs at $v$ incident to the
other endpoint. Over all edges from $v$ these counts sum to $2d$.
Call a degree-eight site supported if it has an edge with $c=6$ to
a site of degree at least nine or to another degree-eight site with
at least two missing pairs.

Send the following amounts along each edge out of $v$. Entries in
the same cell are tried in order. All other transfers are zero.
This calculation leaves the moves and their probabilities unchanged.

| Degree $h$ | $c=6$ | $c=7$ | $c=8$ |
| --- | --- | --- | --- |
| 8 | 27 if $d\ge7$, 14 if $d=6$, 9 if $d\ge2$, 4 if supported | 0 | 0 |
| 9 | 27 | 36 if some incident edge has no common neighbor, 18 if $d\ge7$, 12 otherwise | 0 |
| At least 10 | 27 | 36 | 8 |

**Outgoing amounts.** At degree at least ten each payment is at most
$18(h-1-c)$, so the total is at most $36d$.

At degree nine, a link without a common neighbor forces $d\ge8$.
Its payment is zero, so total payment is at most $8\cdot36=288$,
covered by $37d-8$. Otherwise if $d\ge7$, payment is at most
$9\cdot27=243$. For $1\le d\le6$ each payment is at most
$27(h-1-c)/2$, giving at most $27d\le37d-8$.

At degree eight only links with $h-1-c=1$ can cost anything.
For $d\ge7$ the total is at most $8\cdot27$, and for $d=6$ at most
$8\cdot14$. For $2\le d\le5$ it is at most $18d$. Each is covered
by $37d-36$. With a single missing pair the site pays at most eight
if supported and zero otherwise. A supported site receives at least
nine on the supporting link. Vertices with complete neighborhoods
send nothing.

**Incoming amounts.** Suppose $w$ has degree $k\in\{7,8,9\}$ and
its closed neighborhood $K$ is a clique. A legal death somewhere
implies a site of degree at most three. Connectedness forces at
least one member of $K$ to have an outside neighbor. Write $q$ for
the number of such members. All have degree above $k$. Their links
to $w$ have $c=k-1$. At $k=9$ any one suffices. At $k=7,8$ a single
neighbor of degree at least $k+2$ also suffices.

It remains to consider $q$ neighbors of degree exactly $k+1$.
Each has one extra neighbor $x$ outside $K$. Its edge to $x$ has
at most $q-1$ common neighbors, so at least $k+1-q$ pairs are
missing in its neighborhood.

- At $k=8$, if $q=1$ the outside edge has no common neighbor
  and the payment is 36. If $q=2$ both payments are at least 18.
  Otherwise at least three payments of 12 suffice.
- At $k=7$, if $q=1$ the payment is 27. If $q=2$ each is at least
  14. For $3\le q\le6$ each is at least nine. For $q=7$ each
  payment is at least four, by the following last case.

In that last case take a neighbor $v$ with just one missing pair.
That pair is $w,x$. The other six neighbors in $K$ all touch $x$.
Each has exhausted its degree of eight. Thus $K\cup\{x\}$ can reach
the site of degree at most three only through another edge from $x$.
The degree of $x$ is at least eight. At degree eight its extra
neighbor misses all seven neighbors of $x$ in $K$. Either way
$v$ is supported by $x$. This supplies the needed four.

Summing cancels all transfers. Doubling the result yields

$$
74B'+1072(2n-m)\ge453C'.
$$

The condition $C'>0$ matters for this corrected count inequality.
A complete graph of order nine has $B'=252$, $C'=0$ and a negative
left side. For the probability bound, $C'=0$ simply gives probability
one. Thus at mean degree four or above the birth probability is
at least $453/527$ in every connected graph.

### Equality at mean degree four

Arrange 37 disjoint triangles in a ring. Link the second corner of
each triangle to the first corner of the next. Join the third corner
of each of the first three triangles to a separate clique of order
nine by one link. Match the remaining 34 third corners in two groups
of 17, pairing corresponding corners across the groups.

| Sites | Count | Degree | $b$ | $r$ |
| --- | ---: | ---: | ---: | ---: |
| Triangle corners | 111 | 3 | 5 | 2 |
| Clique sites with no outside edge | 24 | 8 | 28 | 0 |
| Clique sites with an outside edge | 3 | 9 | 44 | 0 |

The graph is connected with 138 sites and 276 links. It has 1,359
distinct births and 222 distinct deaths, attaining $453/527$.
Each clique contributes excess degree $8\cdot4+5=37$ and 268
births. The 37 triangle sites balancing that excess contribute
185 births and 74 deaths. This gives the constants $453$ and $74$.
These are prepared graphs. Equality makes no claim about typical
histories or likelihood of reaching any particular preparation.

## Verification scope

[Distinct.lean](Universe/Distinct.lean) proves the census bounds
on the same graph structure as [L-018](Universe/Graph.lean). It
counts neighbor edges directly and uses the ordinary directed
inverse count with the two duplicate cases removed. The proof
uses twice the number of missing pairs for integer arithmetic.
It also constructs and checks the ten-site counterexample and the
138-site equality graph, including connectedness.

The identification of the census with the set of labeled outputs,
the conversion $\sum k=2m$, the small boundaries and the other
prepared examples above are written arguments. The separate
[move test](../experiments/u001/distinct_moves.md) checks the
implementation. The Lean statements use no sampling or entropy
assumptions. From the repository root run

~~~sh
export ELAN_HOME="$HOME/.cache/universe/elan"
export PATH="$ELAN_HOME/bin:$PATH"
lake build Universe.Distinct
~~~
