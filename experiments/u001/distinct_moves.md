# U-001g.14 · Does a hidden parent choice affect the growth bias?

## Protocol before enumeration

The [uniform legal rule](balanced_growth.md) counts complete
choices. Suppose a split removes the edge between $v$ and
$x$, inserts $w$ between them and joins $w$ to $y$. If both
$v$ and $x$ already touch $y$, either could have been the
parent. Both choices leave **exactly the same adjacency on
the same identities**. Likewise two legal contractions can
erase the same site and restore the same link. Counting
complete instructions may give one observable change
extra weight.

Try a minimal alternative with no arrow, shape preference,
fitted coin or new state. Give equal weight to each distinct
next adjacency on the live identity set, using one fixed
fresh identity for a birth. Keep track of which old identity
survives. Do not identify outputs related only by a permutation.
This tests an assumption underlying the apparent 95.17%
split fraction and the interpretation of the local clock.

### First decision

1. Enumerate every connected labeled graph at sizes one
   through five. Generate all legal splits and inverses by
   direct construction. Group by resulting live identities
   and **full** link set, then compare with local predictions.
   Hold six sites out until the prediction and code are
   fixed. No random draws are needed.
2. Predict at most two instructions per output. For $n\ge3$,
   predict that the count of distinct births is $B-3T$,
   where $B$ counts complete births and $T$ counts triangles.
   For distinct deaths subtract from $C$ the number of
   degree-three children whose neighbors induce a three-site
   path. Check separately the singleton, pair and the reverse
   of the two-leaf split on a three-site path. Report the
   smallest counterexample and narrow the formula if needed.
3. Test whether each distinct change has one reverse change
   with the deleted identity restored. After forgetting all
   labels, check [detailed balance](balance.md) using the
   new total choice count divided by automorphism count.
   Verify both the singleton boundary and all cycles through
   a ceiling of six. Count outward actions as stays there.
4. Compare the birth fraction to complete sampling and
   check whether the [density bound](branch_bias.md) survives.
   Freeze any proposed general inequality before inspecting
   the held-out size. Look for an analytic proof or explicit
   obstruction. A finite search alone cannot settle it.

If successful, specify a separate replication using the
previous geometry and clock controls on fresh paired histories
before running large trials. If the local description fails,
test whether graph changes or records carry the missing
information. A new instrument cannot be assumed to identify
a parent if two choices are indistinguishable to it.

### Additional predictions before six

The earlier [20-site construction](branch_bias.md) should
break the $10/11$ bound with 255 distinct births and 30
deaths. For $n\ge3$ test
$B'+14(2n-m)\ge 6C'$ and $2B'\ge5C'$. At the pair, two
possible erasures remain but only one birth, giving negative
one-step drift. At three sites there are at least four births
per death. The only three-site possibilities are a path
and a triangle.

For the unstopped population from one site predict
$\mathbb E N_t\ge1+t/3$, sharp at two changes. Group changes
in pairs beginning at odd population. At one site the next
pair grows by two with probability $1/3$ and otherwise
returns. At three sites predict growth by two with probability
at least $4/7$ and loss by two with probability at most $2/15$.
Above three odd sites use $25/49$ and $4/49$. Try the weight
$(4/5)^{N_t}$ for a two-step decay factor of $22/25$, then
test the probability of missing $h$ by $8h$ changes against
$(3/4)^h$. Any violation under the ideal draws defeats that
bound. The expected gain would be a population result only.

## A rule stated without a parent

**A birth subdivides an undirected link and connects the new
site to a third vertex incident to either end.** Count each
possible third vertex once. Permit no third vertex as an extra
choice exactly when at least one end is a leaf. At the singleton
add the first link. An erasure does exactly the reverse. Give
each resulting labeled adjacency one vote, including the live
set. This retains the [same possible shapes](reachability.md)
and removes a choice that a single graph change need not reveal.

### Why the local counts work

A birth identifies its removed link in the old graph and its
new site by the change in live identities. Any third neighbor
is then specified. Either endpoint neighboring that third site
could be the parent. The only double representations are a
common neighbor or a pair of leaves at size two. For $n\ge3$
this gives

$$
B'=B-3T,\qquad
C'=C-P-\mathbf 1_{\text{three-site path}},
$$

where $T$ counts triangles and $P$ counts sites of degree three
whose neighbors span two links. Each triangle supplies one
double representation on each of its three links.

To verify the second formula, fix the erased identity. With
degree three, let $t$ be the number of links among its three
neighbors. Erasure adds a missing link between two of them.
At least one must touch the third. For $t=0,1,2,3$ this gives
respectively 0, 2, 1 and 0 distinct outcomes. At $t=2$ the
same missing link is recovered from both ends. At degree two
there is one outcome if a neighbor is a leaf. Only a three-site
path offers both leaf endpoints. A singleton has one birth
and no erasure. A pair has one birth and two erasures since
the survivors have different identities.

### Probability of unmarked shapes

Given two neighboring labeled states the reverse change is
unique on restoring the missing identity. For unmarked shapes
$G,H$ let $A(G,H)$ count distinct labeled outcomes in class
$H$ from a fixed representative of $G$. For each outcome one
can choose any isomorphism of that outcome to a fixed copy of
$H$. Its restriction identifies the smaller graph after the
reverse change, so this construction can be run backward.
It preserves the identity of the added or erased site. Hence

$$
A(G,H)|\operatorname{Aut}H|=A(H,G)|\operatorname{Aut}G|.
$$

With $Z'=B'+C'$, mass $Z'/|\operatorname{Aut}G|$ obeys detailed
balance. At a ceiling count attempted births above it as stays.
In an unbounded world all paths are accessible, and paths on
$n\ge3$ sites have $B'=2(n-1)$ and two automorphisms. Their
mass alone diverges. As in [the earlier proof](balance.md),
there is no normalized positive detailed-balance measure on
the unbounded component. An observer's records are outside
this proof.

See [the full enumeration](distinct_enumeration.md) for the
replication including every labeling at size six. The old
$10/11$ result applies only when both parent choices count.
