# U-005a.17 · Can a contact tell time without knowing its parent?

## Protocol before enumeration

Use the [distinct labeled rule](../u001/distinct_moves.md) on finite
connected simple graphs. Give one vote to each next set of live identities
and links. Use a fixed fresh name on births. Keep the singleton and leaf
actions. Write $Z'$ for the vote total. The denominator here is one
accepted graph change. An instrument can recognize a missing contact,
which endpoint identities remain live, and the local links described
below. It cannot read an instruction or the simulation counter.

1. Watch an ordered contact $uv$ selected in advance. Count K when both
   identities survive but their link vanishes. For an endpoint $u$, call
   its other neighbors its choices, substituting a single blank when
   there are none. Predict that K has weight $d_{uv}$, the cardinality
   of the union of both choice sets. Predict that nominating **one**
   choice at $u$ and counting K only when the new site joins that
   neighbor (or has degree two for a blank) has weight one at every
   contact. Check every nomination. A weight $w$ means conditional
   expectation $w/Z'$. Silence all watches on a singleton.
2. Compare raw K, separate counts of each endpoint's erasure, credit
   $1/d_{uv}$ for K, and fractional credit based on the first end alone.
   For the last, credit the reciprocal of the first end's choice count
   on any K matching one of its choices. Expect both fractional weights
   to be one. Predict failure for any nonzero fixed linear combination
   of K and the two erasure counts on all oriented contacts. Use the
   four-site path and triangle with a leaf. For credit based only on
   the two endpoint degrees, expect failure within a single graph first
   on five sites, on a triangle with a two-link tail. Compare to
   [complete sampling](branch_clock.md) with the parent recorded.
3. Recover legal contractions by trying all reverse splits. Group by
   the labeled result and compare possible positions of marks on the
   erased site under the old parent convention. Expect ambiguity on the
   three-site path and a diamond, and unequal old fractional scores on
   a triangle with a leaf. Test handing the record to the watched
   neighbor if its center is erased, renewing when either end disappears
   or K occurs. Check that the carrier survives, the contact persists
   between renewals and a replacement is available above one site.
   Expect this handoff to allow a distance increase on a contraction
   of the triangle with a leaf.
4. Check the local loss count for each erased identity and the
   [population stopping argument](../u003/lineage.md) in the new
   units. For $n\ge4$, split the credit of an ambiguous birth equally
   among its two possible parents for accounting. Predict at each
   site that birth weight exceeds loss weight by at least one and
   is at least twice the loss. With one tick channel set
   $u_1=0,u_2=1,u_3=1/2$, then $2u_n-u_{n-1}=1/n$. Predict
   $B'u_n-C'u_{n-1}\ge1$ for $n\ge2$ with $B',C'$ the distinct
   birth and death counts. Inspect all smaller boundaries separately.

Enumerate every connected labeled input of sizes one through five
using exact integer counts and rational credit on CPU. There are no
seeds or fitted parameters. Reserve six-site inputs and all growth
trials for independent work. Any mismatch fails the corresponding
prediction. Keep the smallest witness. The argument concerns a passive
instrument with memory. It presumes no mechanism for forming one.

### Follow-up protocol before testing the record convention

The initial checks found both ambiguous deaths and a distance increase
under automatic handoff. This motivates a different question. Can the
same two nominations already used at a center carry its record to
**some** compatible parent? Take the unique parent when there is one.
On a tie choose the first eligible site in the ordered list consisting
of the watched neighbor and then the nominated other neighbor. Predict
that this list always suffices, that using only the watched neighbor
cannot guarantee an equivariant choice, and that all distances from
the carried record to surviving marks stay fixed or drop by one on
that deletion. This convention defines a record path explicitly.

Check every prospective list on the original inputs, retaining all
earlier controls. Reserve two new seven-site constructions for this
follow-up, with identities 0 through 6.

- On links $01,02,03,12,23,24,45,56$ erase 0 and restore $13$.
  Watching 2 should leave a symmetry exchanging 1 and 3. Nominating
  either as second choice should select that site.
- On $01,12,23,34,45,36$, expect transfer weights 2 and 3 for the
  two leaves watching $01$ and $63$. Predict identical observations
  up to relabeling on each transfer when restricted to the center and
  its old and new immediate neighbors, with no external degree reports.
  Test the additional local yes/no observation in the first protocol.

For each clock also check the conditional second moment. Predict that
crediting every transfer equally has no larger second moment than
either one-end score with the same mean. A discrepancy would refute
that comparison in its stated domain. No random samples enter this
extension.

### Cross-sampler prediction

The four-site witnesses also suggest a sharper limitation on comparing
clocks. Take any fixed score depending on the visible transfer and its
context, with zero credit otherwise. Predict that the same score cannot
give a positive contact-independent conditional mean under **both**
complete and distinct sampling on the triangle with a leaf. Compare
the multiplicities of the two extreme links directly. As a fresh
check, on $01,02,12,23,34,45,56$ predict all transfers of $01$ have
multiplicity two and all transfers of $56$ have multiplicity one.
Check that separate inverse-count credits work on both kernels.

### Removing the accounting convention

As a robustness check on the clock bound, credit a site only those
births for which it is the **sole** compatible parent. On $n\ge3$
sites predict $k_u c_u-2T_u$ such births for degree $k_u$,
$c_u=\max(1,k_u-1)$ and $T_u$ incident triangles. Predict at least
twice its erasure count even with that minimum credit. The surplus
of one should fail at a degree-two corner of a triangle. Check by
direct counts on the same inputs. This is a sensitivity check on
the proposed ledger, with no additional sample.

## Results

**One nominated outcome keeps a uniform mean rate without a parent
label.** The same graph change need not tell an observer where a
deleted mark went. Carrying the record requires an explicit convention.
Even with such a convention, the calibration depends on how changes
are sampled.

### The observed change

On an ordered contact $uv$ define
$A_u=N(u)\setminus\{v\}$, replacing the empty set by $\{\bot\}$.
Define $A_v$ the same way. Then $|A_u|=c_u$ and

$$
d_{uv}=|A_u\cup A_v|
      =c_u+c_v-|N(u)\cap N(v)|-\mathbf 1_{n=2}.
$$

A split above a singleton deletes just one old link. When both old identities remain,
the only way to lose $uv$ is to replace it by a path through the
fresh site. Its third neighbor $y$, or the blank $\bot$ if there
is none, completely specifies the new links. The possible $y$ are
exactly the union above, each with one vote. A death cannot erase
a link between two surviving identities. Thus each of the following
scores can be read without an instruction. X, S and W below denote
new readings in one-channel units. All are zero outside K.

| Reading on transfer of $uv$ | Credit | $Z'$ times conditional mean | $Z'$ times conditional second moment |
| --- | ---: | ---: | ---: |
| K | 1 | $d_{uv}$ | $d_{uv}$ |
| X for a prior choice $s\in A_u$ | $\mathbf 1_{y=s}$ | 1 | 1 |
| S for the center | $\mathbf 1_{y\in A_u}/c_u$ | 1 | $1/c_u$ |
| W for the pair | $1/d_{uv}$ | 1 | $1/d_{uv}$ |

X needs just one additional yes/no test on a transfer. Does the
new site touch the nominee, or have degree two for a blank? The
observer need not know which end acted or the opposite degree.
Refresh a nomination before the next change whenever it ceases
to be valid, even if the watched link survives. Keep the record
silent on a singleton, and take a new contact when one appears.
W needs the overlap of the two neighborhoods. Among scores supported
on K of mean $1/Z'$, W minimizes the conditional variance. Given K,
the required mean is $1/d_{uv}$, attained with zero conditional
variance by constant credit. This compares single changes at a
given graph and contact.

The equal conditional means also give equal expected totals up to
a shared bounded stop. Sum the conditional means over steps entered
before the stop, with choices made from the past. Retrospectively
selecting surviving observers need not preserve equality. Single
histories can differ widely.

### What information matters?

- Let $E_u,E_v$ count erasures of the center and watched neighbor.
  On path $0123$ the weights for $(K,E_u,E_v)$ on ordered contacts
  $01,10,12$ are $(2,0,1),(2,1,0),(2,1,1)$. Equality across them
  forces both erasure coefficients to vanish in a fixed linear
  score. On triangle $012$ with leaf $23$, K has weights 1, 2, 3
  on $01,02,23$. Its coefficient must vanish too. The weight one
  on $01$ also proves that X attains the **largest universal**
  weight for a zero-or-one tick supported on K.
- Extend the leaf by $34$. Contacts $20$ and $23$ have the same
  ordered degrees $(3,2)$ but weights 2 and 3. No positive credit
  for K based only on those degrees equalizes both. Five sites is
  minimal for this conflict within one graph.
- Even seeing the induced links on a center and all its old and
  new neighbors is insufficient in general. On the seven-site
  tree in the follow-up, each leaf sees its one old link replaced
  by a two-link path through the child. A relabeling-invariant
  transfer score using only that view gives the same credit on
  every such outcome. The selected leaves 0 and 6 have two and
  three outcomes respectively.
  For these leaves the extra degree-two test distinguishes exactly
  one outcome at each. This lower bound concerns the stated local
  view and allows no outside reports or prior information.

### The calibration changes with the sampler

Under [complete sampling](branch_clock.md), K has weight
$c_u+c_v$ over $Z$, the number of full instructions. Crediting
$1/(c_u+c_v)$ gives mean $1/Z$ without ever reading a parent.
The older score $1/c_{\rm parent}$ had mean $2/Z$. The recorded
parent mattered to that particular score. On the triangle with
leaf, a transfer of $02$ sharing 1 gives identical links but
credits 1 or $1/2$ according to the instruction.

**No fixed observable transfer score works on both samplers**
if it must have positive contact-independent mean on each.
On the same four-site graph every outcome losing $01$ has two
instructions. Every one losing $23$ has one. Let $a,b$ sum the
respective credits over distinct transfers, allowing random
scores by averaging any independent draws. Equality for distinct
sampling gives $a=b$. Equality for complete sampling gives
$2a=b$. Only zero survives. This applies even with full knowledge
of the two labeled graphs at the transition, for the same
preselected instrument state. Up to three sites K itself has
equal rates across contacts in each graph under both samplers.

One can double W or sum an X from each end for a mean of $2/Z'$
in the old two-channel convention. Two nominations may then
credit the same transfer. Counting their union once loses that
normalization.

### What happens to a deleted observer?

Let $w$ disappear. At a pair there is one survivor. Otherwise the
new link $ac$ and the old neighbors of $w$ determine the possible
parents by the [inverse criterion](../u001/inverse.md).

- For degree two, the candidates are those of $a,c$ that had
  degree one. Both qualify only on a three-site path.
- For degree three let $b$ be the third old neighbor. The
  candidates are those of $a,c$ adjacent to $b$. Both qualify
  precisely when the old neighbors induced the path $abc$.

The transition law fixes which identity is gone. For each death
outcome $H$ let $w(H)$ be its erased identity. To send all marks
there to one compatible parent requires a distribution $\tau_H$
over the candidates, conditional on the preexisting records. A
particular parent $p$ receives the marks on this outcome with
probability $\tau_H(p)/Z'$ per graph change. For a watched pair
the old coalescence count M then has rate

$$
Z'\Pr(M_{uv}=1)=
\sum_{H:w(H)=u}\tau_H(v)+\sum_{H:w(H)=v}\tau_H(u).
$$

Nothing in the graph law supplies these probabilities on a tie.
On the path $a,w,c$, deleting $w$ gives the same pair for both
instructions. A mark following the parent ends at distance zero
or one from $a$. Any coalescence rate between 0 and $1/5$ per
change for the marks at $a,w$ is possible if the record convention
can favor a particular endpoint. On the diamond
with $w$ adjacent to $a,b,c$ and links $ab,bc$, deleting $w$
restores $ac$ with the same ambiguity. The transposition of $a,c$
preserves both graphs. Even knowing the watched neighbor $b$ cannot
give a deterministic choice respecting that symmetry. Thus the old
coalescence count and distances involving the erased mark need an
extra rule. A fair tie is one possible measurement convention.

For a continuing watch, renew on K or either endpoint erasure.
If the center disappears, handing its record to the watched neighbor
always leaves a live carrier. This can change geometry measured by
that record. In triangle $012$ with $23$, delete 2 into 0, restoring
$03$. A center at 2 watching 1 moves to 1 by automatic handoff.
Its distance to 3 increases from one to two on a death.

**The two prior choices used by X suffice for a compatible parent
convention.** Use a unique candidate whenever possible. On a tie
choose the watched neighbor if eligible, then the second nominee.
On the path both neighbors qualify. At degree three, two of three
neighbors qualify, so two distinct nominees always include one.
The seven-site diamond extension kept the symmetry at the watched
neighbor 2 and broke it when 1 or 3 was nominated as well.
Whichever compatible parent is chosen, the graph change is a
contraction onto that site. Every old route projects to a walk
of at most the same length, and a new shortest path lifts using
at most one extra edge. The distance to any surviving mark
therefore falls by zero or one.

This supplies a path for one record. To keep coincident marks
together, use one common decision per erased site. Different
watches can otherwise choose different carriers. A device able
to retain and transfer records has been assumed throughout.

### Upper bound to a size crossing

For $n\ge3$, write $r_u$ for the number of distinct changes
erasing $u$. The inverse cases give $r_u\le1$ at degree two,
with equality exactly when a neighbor is a leaf. At degree three
the counts for $T_u=0,1,2,3$ are respectively $0,2,1,0$.
All other degrees have zero erasures. Each incident triangle
duplicates two of the $k_u c_u$ complete birth choices at $u$.

Giving half of an ambiguous birth to each candidate yields
$b_u=k_u c_u-T_u$. Even giving the site only its forced births
yields $f_u=k_u c_u-2T_u$. At degree two, an incident triangle
precludes a leaf neighbor. At degree three the forced counts
are $6,4,2,0$. At every other degree $f_u\ge0$ and
$b_u\ge1$, since $T_u\le\binom{k_u}{2}$. Thus

$$
b_u-r_u\ge1,\qquad b_u\ge f_u\ge 2r_u .
$$

For $n\ge3$ any allocation of each birth to its compatible parents leaves
nonnegative conditional net production. The strict unit surplus
can vanish under a different allocation at a degree-two triangle
corner. Summing the symmetric ledger gives $B'-C'\ge n$ and
$B'\ge2C'$. At one, two, three on a path, and three on a triangle
the pairs $(B',C')$ are $(1,0),(1,2),(4,1),(3,0)$ respectively.

Let $F(n)=\sum_{i<n}u_i$ with the increments specified in the
protocol. For $n\ge4$, $u_n$ averages $u_{n-1}$ and $1/n$, so
$u_{n-1}\ge u_n\ge1/n$. Then

$$
Z'\mathbb E[\Delta F\mid G]
=(B'-C')u_n-C'(u_{n-1}-u_n)
\ge (B'-C')(2u_n-u_{n-1})\ge1.
$$

The left side is 1 on a pair or a three-site path, $3/2$ on a
triangle, and zero at a singleton, matching silence there. Sum
to first arrival at $h>n$ or a finite cutoff. The final potential
is at most $F(h)$, since changes are by one site. Before arrival
a block of $h$ births has conditional probability at least $3^{-h}$.
Thus arrival is almost sure, and monotone convergence bounds the
expected accumulated X, S or W by $F(h)-F(n)$. For $h\ge4$
summing the recurrence gives $F(h)=H_{h-1}+1/6-u_{h-1}$ with
$H_j$ the harmonic sum. Since $u_n\le 2/n$ for $n\ge3$ by
induction, the bound per quadrupling tends to $\log 4$ for
one channel or $2\log 4$ after doubling. This constrains means
at population crossings. It supplies no conversion to physical
time or to growth of distances.

## Verification and next comparison

Run `python3 -B experiments/u005/check_distinct_contact.py` from
the root. [The checker](check_distinct_contact.py) uses direct
splits and reverse searches, Python 3.12.3 standard library,
integer counts and exact fractions on CPU. No simulations or
external data are needed.

| Input sites | Graphs | Ordered contacts | Nominations | Distinct births | Unequal old credit | Distinct deaths | Ambiguous carrier |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| 2 | 1 | 2 | 2 | 1 | 0 | 2 | 0 |
| 3 | 4 | 18 | 18 | 15 | 0 | 3 | 3 |
| 4 | 38 | 288 | 384 | 300 | 48 | 60 | 12 |
| 5 | 728 | 8,280 | 14,200 | 10,840 | 2,160 | 1,500 | 420 |
| Total | 772 | 8,588 | 14,604 | 11,157 | 2,208 | 1,565 | 435 |

All checks passed. Automatic handoff allowed an increase to at
least one surviving mark in 1,728 death and watch combinations.
All 8,312 prospective lists on erased centers gave a compatible
carrier. The degree-only conflict occurred on 210 five-site
graphs. The three additional seven-site constructions passed
separately. These counts weight labeled inputs and choices. They
give no estimate of frequencies during growth. The bounds above
are written derivations.

For a growth comparison retain raw K and score the same contacts
by both inverse counts. Keep the uniform, lowest and highest degree
renewal policies from the earlier comparison. Report the fraction
of X watches with no tick separately from mean credit. Record the
frequency of ambiguous erasures of marked sites. Compare the same
graph histories under a common fair tie and a fixed prospective
priority, keeping coincident marks together. Freeze the policy,
renewal and score before forecasting. The
[earlier numerical forecasts](branch_clock.md) have yet to be
tested under these changes.
