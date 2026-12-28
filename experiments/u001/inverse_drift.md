# U-001g.04a · Can a fair inverse shorten old distances?

## Protocol before enumeration

This independent check of the [three arms](fair.md) concerns a
single attempted update. Keep a finite connected simple graph,
unit links and fixed-parent markers. Toss a fair coin. On heads
transfer the selected neighbor and share one uniformly chosen
other neighbor when available. On tails absorb the second end
into the first only if a split can restore the graph. Sample
ordered links uniformly and retain every rejection. Track a
[watched contact](../u005/contact.md) through outside mergers,
including ones that suppress duplicate links.

Let $a_e$ be half the number of [legal orientations](inverse.md)
of link $e$. Let $U$ and $C$ be the union and intersection of the
shortest routes for a pair, $A_X=\sum_{e\in X}a_e$ and $S$ the
[split coefficient](drift.md). For $m>0$ links predict

$$
2m\,\mathbb E[\Delta d]=S-A_U,\qquad
S-A_C\ge0,\qquad
2m\,\Pr(\text{contact }e\text{ expires})=1+a_e .
$$

Thus negative drift should require at least two shortest routes.
Expect strictly negative drift even for **all pairs summed** on
a triangular prism and on a prism with a leaf, despite positive
count drift. Predict unequal tick rates at a single site, and a
wrong sign on a path attached to the prism if contraction weights
are replaced by their global average.

Enumerate all connected labeled graphs on two through five sites.
Reserve six sites and the seven- and nine-site constructions below
for separate checks. Include the singleton action and coincident
markers. Independently enumerate actual splits with all choices
of shared neighbor, contract both ways and decide acceptance by
trying all reverse splits. Measure post-event distances and loss
of adjacency. Compare exact weights separately for lengthening,
shortening and ticking. Check the unrestricted fair control by
accepting every contraction. A single discrepancy fails the
corresponding prediction. These CPU tests use no random numbers
and inspect no growth trials.

### Reserved constructions

Number vertices in order of birth from zero. Start with $01$
and write each split as (parent, transferred, shared), using
a dash for no sharing. The sequence
$(0,1,-),(2,1,0),(2,3,0),(0,3,2),(5,0,3)$ should give a
prism on triangles $024$ and $356$ with cross links $06,25,34$
and leaf link $13$. Mark all seven. Predict
$\mathbb E[\Delta\sum d]=-2/15$ and
$\mathbb E[\Delta N]=1/4$ per attempt. Compare observer 6
watching each of its three links. Append $(1,3,-),(1,7,-)$
for the nine-site control. Predict positive drift on pair $1,3$
but negative drift if $A_U$ is replaced by $|U|$ times the
mean $a_e$ over the whole graph.

### Follow-up protocol after the first enumeration

The count of **105** falling distance sums at five sites was
exploratory. Check a smaller explicit witness by taking only the
first three splits after the pair in the seven-site construction. They
give a diamond (a complete four-site graph missing one link)
with a leaf on a degree-two corner. Predict drift $-1/8$ for
the sum of ten distances. As a fresh test beyond the exhaustive
range, lengthen the leaf link repeatedly by splitting at leaf 1
without sharing. For four and five links in the attached path
predict $-1/36$ and $+1/8$ respectively for the sum over **all**
pairs in each new graph. Check by the same direct enumeration
without changing the proposal probabilities.

### Test at the marker count

After checking the single attached path, put paths of lengths
$k,l\ge2$ on **opposite** corners of a diamond. Predict
$4m\,\mathbb E[\Delta\sum d]=k^2+l^2-6kl-6(k+l)-12$.
Start with $01$ and split by
$(0,1,-),(1,2,-),(2,0,3),(4,0,2)$ to give the two leaves
0 and 1. Keep splitting at the same leaves to reach lengths
61 and 62. This reaches exactly 127 sites for the first time.
Mark all 8,001 pairs. Require direct enumeration to give
$-15877/512$ hop in the sum and $+123/256$ site per attempt.
This is a prepared counterexample test. It samples no trial IDs.

## Signed drift per attempt

**A negative conditional mean requires an eligible contraction
on a link used by some but not all shortest routes.** This
holds for each fixed pair on any graph in the protocol.

For distinct markers and $e\in C$, let $k_v$ count links at end
$v$ that can continue a shortest route away from $e$. This is
zero at a marker. Put $h_v=k_v/(\deg v-1)$, or zero at degree
one. Then

$$
S=\sum_{e\in C}\sum_{v\in e}\frac{1-h_v}{2},\qquad
\Pr(\Delta d=1)=\frac{S}{2m},\qquad
\Pr(\Delta d=-1)=\frac{A_U}{2m}.
$$

The [path argument](drift.md#result-and-proof) applies separately
to each actual move. If a shortest route avoids the transferred
link, that route survives. Otherwise the only lift of equal length
uses the shared neighbor to continue through the child. This
succeeds with probability $h_v$ at the parent. The other outcomes
add one hop. A contraction shortens a distance by one precisely
when a shortest route uses that link. A shorter route in the
quotient lifts by inserting at most one link, which proves the
converse even at a marker. Both survivor choices induce the same
marker distances. Their acceptance can differ, so test the
proposed direction **before** any survivor swap. A rejection
leaves every distance fixed. Renaming the survivor can change
how a later sampled index maps to a link in a replay.

### Unavoidable links

Write the result as

$$
2m\,\mathbb E[\Delta d]=(S-A_C)-A_{U\setminus C}.
$$

To show $S\ge A_C$, assign each legal orientation of an
unavoidable link a distinct half unit from the contributions to
$S$. Suppose it removes $w$ into $v$ on at least three sites.
The [local inverse criterion](inverse.md) gives two cases.

- If $w$ has degree two, $v$ must be a leaf. It is a marker and
  supplies $1/2$ on its only link.
- If $w$ has degree three, write $y$ for its common neighbor with
  $v$ and $z$ for its remaining neighbor. If $w$ is a marker it
  supplies $1/2$ on its only shortest-route link. Otherwise a
  shortest route cannot use $v,w,y$, because $v,y$ is shorter.
  Every shortest route therefore uses $v,w,z$ in one order or
  the other. Both links are unavoidable. At $w$ each contributes
  $(1-1/2)/2=1/4$. To remove $w$ also into $z$ would require
  a common neighbor. It cannot be $v$ by shortestness. If it
  were $y$, the bypass $v,y,z$ would give an equally short
  route without $w$, a contradiction.

No two assignments use the same contribution. A leaf supplies
only its own fallback, and a degree-three site supplies only
its own removal. At two sites the two endpoint contributions
cover the two orientations. This proves the bound. In particular,
a unique shortest route has nonnegative drift, including the
case of a three-site path with both leaves as markers.

### Clocks and denominators

Let $r=m^{-1}\sum_e a_e$. Per fair attempt the graph gains a
site with probability $1/2$, loses one with probability $r/2$
and stays fixed with probability $(1-r)/2$. An old contact $e$
expires on a transfer of $e$ or an accepted contraction of $e$.
Even when a contraction elsewhere suppresses a duplicate link,
the watched sites stay distinct and adjacent. Thus

$$
\Pr(\Delta C_e=1)=\frac{1+a_e}{2m},\qquad
\Pr(v\text{ is the splitting parent})=\frac{\deg v}{4m}.
$$

For a fixed state and watched link, divide the one-attempt
probabilities of nonzero changes by $(1+r)/2$ to condition on
an accepted update. For a collection of contacts chosen before
the draw, let $\bar a$ be their mean $a_e$, counting repeated
watches, and let $C_{\rm obs}$ average their tick counts.
For total distance $D>0$ over fixed old marker pairs,

$$
\frac{\mathbb E[\Delta D]}{D\,\mathbb E[\Delta C_{\rm obs}]}
=\frac{\sum_{\rm pairs}(S-A_U)}{D(1+\bar a)} .
$$

All expectations condition on the graph and current probes.
Coincident markers stay together and contribute zero. The
ratio does not predict a finite waiting time or a distance
at the first tick. Sampling centers uniformly and choosing a
neighbor need not give a uniform link. A renewal clock may
retain its current link over many attempts. Neither practice
justifies replacing $\bar a$ by $r$.

On a pair $a_e=1$, the contact always expires and the mean
distance and site changes are zero. A singleton has no contact,
no orientation and no distinct pair. The boundary split adds a
site with probability $1/2$ and a merger attempt does nothing.

## Counterexamples

### All 8,001 marker pairs

**Even at first arrival at 127 sites the sum can have negative
drift.** The two attached paths gave the predicted $-15877/512$
hop and $+123/256$ site per attempt. Across 268 split choices
and 256 ordered merger proposals, 10 merger directions were
legal. The mean change was negative for 3,906 pairs, zero for
8 and positive for 4,087. Thus even the majority sign among
pairs can differ from the sign of their summed drift.

To see the effect for arbitrary lengths $k,l\ge2$, group each
attached path with its own corner. The diamond's two central
sites are the remaining pair. The four diamond sides have
$a_e=1$, the two leaf links have $a_e=1/2$ and the other links
have $a_e=0$. The following groups partition $\sum(S-A_U)$.

| Pairs | Contribution |
| --- | ---: |
| Within either path, including its corner | $(k^2+l^2)/2$ |
| Between the two central sites | $1$ |
| From either central site to either path | $k+l-2$ |
| From one path to the other, including corners | $-3kl-4(k+l)-5$ |

Within one path each pair has $S=1$. From a central site to
an attached site beyond a corner, $S=3/2$ and one diamond
side lies on the route. The adjacent corner contributes zero
net drift. Across paths the two equal routes use all four
diamond sides in union. Only the attached segments are
unavoidable. Each end beyond a corner adds $1/2$ to $S$.
In all groups each leaf endpoint adds $1/2$ to $A_U$. Summing
and dividing by $2m$ gives the predicted polynomial divided by
$4m$. This preparation is possible by pure splits. Nothing in
the construction establishes how often this geometry occurs.

### Smallest falling sum

**Five sites suffice for a falling sum over all old pairs.** In
the [prism construction](#reserved-constructions) the first
three splits after the initial pair give links
$02,03,04,13,24,34$. The eligible weights on those links are
$1/2,1,0,0,1/2,1$. Mark all five sites. The six adjacent
pairs contribute $3$ in total to $\sum(S-A_U)$. Pair $2,3$
has two shortest routes and contributes $-3$. Pair $1,2$
contributes $-5/2$, and pairs $1,0$ and $1,4$ each contribute
$1/2$. Thus the expected change is $-1/8$ hop in the distance
sum, with an expected gain of $1/4$ site. Every split used in
the preparation is possible from the singleton.

For the same diamond with a path of $k\ge2$ links attached
at site 3, $m=5+k$. Sum $S-A_U$ over four groups of pairs.

| Pairs | Contribution |
| --- | ---: |
| Within the diamond | $-1$ |
| Within the attached path including site 3 | $k^2/2$ |
| From site 2 to the $k$ added sites | $-5k/2-1/2$ |
| From sites 0 and 4 to the $k$ added sites | $k-1$ |

Each path pair has $S=1$. Each route from 2 to a new site has
only the attached segment in common, giving $S=1/2$ and at
least $3$ in contraction weight. Each pair from 0 or 4 to
a new site has $S=3/2$ and at least $1$ in contraction weight.
The leaf link adds $1/2$ in contraction weight exactly when
the pair includes the leaf. Dividing the sum by $2m$ gives
$(k^2-3k-5)/(4m)$, including the verified reversal from $-1/36$
at four links to $1/8$ at five.

### Clock and acceptance controls

On the plain triangular prism, triangle links have $a_e=1$
and cross links have $a_e=0$. The adjacent pairs contribute
$3$, the six remaining pairs
each contribute $-2$, and the distance sum loses $1/2$ hop in
expectation. On the seven-site construction the measured exact
changes are $-2/15$ hop and $+1/4$ site. Simply watching $60$,
$63$ or $65$ at the same site gives tick probabilities of
$1/20$, $3/40$ and $1/10$ per attempt. A single attempt
already separates these mean readings without any motion.
The [equal-rate proof](../u005/race.md) still covers counters
of selections, which tick even on rejected choices. Actual
contact loss excludes those choices.

On the nine-site construction $r=11/24$. Pair $1,3$ has a
unique three-link route with $S=1$ and $A_U=1/2$. Its exact
drift is $+1/48$ hop per attempt. Substituting $3r$ for
$A_U$ would predict $-1/64$. A correct global acceptance
count alone can therefore give the wrong sign.

## Enumeration

[Direct enumeration](check_inverse_drift.py) on two through six
sites agreed on all 408,081 distinct pairs and 218,494 contacts.
It also checked coincident markers. It tried 926,844 split choices and
436,988 ordered contraction proposals, accepting 87,200 and
rejecting 349,788. The unrestricted control agreed for both
survivors. Every comparison used integer or rational weights.

| Sites | Graphs | Falling pairs | Flat pairs | Rising pairs | Graphs with falling sum |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 1 | 0 | 1 | 0 | 0 |
| 3 | 4 | 0 | 3 | 9 | 0 |
| 4 | 38 | 6 | 18 | 204 | 0 |
| 5 | 728 | 540 | 800 | 5,940 | 105 |
| 6 | 26,704 | 52,155 | 39,225 | 309,180 | 1,917 |
| Total | 27,475 | 52,701 | 40,047 | 315,333 | 2,022 |

These counts weight labeled inputs. They give no frequencies
along a growing history. For the [growth comparison](fair.md),
track $S-A_C$ and $A_{U\setminus C}$ separately over the
original pairs, retaining later coincidences. The sign at one
graph cannot decide a finite interval or a first-arrival test.

Run `python3 experiments/u001/check_inverse_drift.py` from the
repository root with Python 3.12.3, standard library, CPU.
The summary above contains the results. No external data required.

The lead replay took 49.0 seconds. Its text summary is also
available on the NAS under `experiments/U-001g.04a/check.txt`.
