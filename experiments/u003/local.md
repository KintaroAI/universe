# U-003a.04 · Can reverse-only contractions produce a net sink?

## Protocol before proof and enumeration

[Selecting merger locations](../u001/locations.md) substantially
changed large-scale expansion. Keep the same [fair inverse proposals](../u001/fair.md)
and the old [symmetric source accounting](balance.md). At a split
credit the acting parent with one site. Charge half a contraction
to each endpoint, regardless of survivor. At a given site $v$
of degree $k>0$ let $\bar a_v$ be the mean, over its incident
links, of the fraction of legal directions. Let $J_v$ denote the
signed local source and $T_v$ a tick on actual loss of a uniformly
selected **fresh** incident contact.

For $N\ge3$ predict the following conditional bounds per attempt.

$$
\bar a_v \le 2/3,\quad
\mathbb E[J_v] \ge \frac{k}{12m},\quad
\frac{1}{2m}\le \mathbb E[T_v]\le \frac{5}{6m},\quad
\mathbb E[T_v]+\frac{2}{k}\mathbb E[J_v]=\frac1m .
$$

Test the sharper $\bar a_v\le1/2$ at all degrees except three.
A triangular prism should attain the general upper bound, a pair
should violate it. A selected contact may give different rates
from a fresh average. Seek a general proof and Lean verification
of the local count and rational bounds. Independently enumerate
all starts of two through six sites using actual split recovery.
Compute source and loss from the moves. One counterexample fails
the corresponding statement. This is an exact test with no
random seeds, measured cohorts or physical volume convention.
Leave the behavior of a long-lived clock to a separate test.

## A bound at every site

**Every nonempty region is a net source in conditional expectation**
on a connected graph with at least three sites, for this accounting.
The key is a local strengthening of the [global count bound](../u001/bias.md).

For each link $e$ the two directions give zero, one or two
possible mergers. Let $h$ be their total on the $k$ links incident
to $v$. Thus $\bar a_v=h/(2k)$. A legal merger removes a
degree-two site into a leaf or removes a degree-three site
through a link in exactly one triangle.

1. Both directions on the same link require both degrees to be
   three. At any other degree, each link contributes at most one,
   so $h\le k$.
2. At degree three, either direction requires exactly one common
   neighbor. Such a link corresponds to a vertex of degree one
   among the three neighbors of $v$. At most two of them have
   degree one, since their degrees sum to an even number.
   Consequently $h\le4$. On a triangular prism two links
   contribute both directions and the third contributes neither.

In particular $3h\le4k$. The proof needs only the neighborhood
and the ordinary contraction criterion. At two sites the separate
boundary rule gives $h=2$ with $k=1$, and neither bound applies.

### What a local observer could measure

Let $q=1/(4m)$, the probability of a given event type on a
given directed link before any sharing choice. The $k$ possible
parent choices at $v$ contribute $kq$ births. The $h$ valid merger
choices cost $hq/2$ sites in this ledger. Let $L_v$ be the number
of incident contacts lost, tracking both ends through mergers as in
[L-021](../u001/inverse_drift.md#clocks-and-denominators).
Each incident link has two possible transfers. A merger only loses
the contact it contracts, even if other links coincide in the
quotient. Counting all old contacts separately gives

$$
\mathbb E[J_v]=(k-h/2)q,\qquad
\mathbb E[L_v]=(2k+h)q,\qquad
\mathbb E[T_v]=\mathbb E[L_v]/k.
$$

The bounds and identity follow immediately. Averaging a site's
incident losses with fresh uniform weights is essential. The
[prism with one leaf](../u001/inverse_drift.md#clock-and-acceptance-controls)
already has individual contacts with rates from $1/(2m)$ to $1/m$.

More generally, for any vertex set $A$ chosen from the past,

$$
\mathbb E[J_A]\ \ge\ \sum_{v\in A}\frac{\deg v}{12m}.
$$

Summing over all sites recovers $1/6$. Individual attempts can
have negative source, and a changing ball can shrink by transport.
This proof rules out a persistent **negative conditional source**
under the symmetric allocation, even at a site selected by its
local pattern. A deficit relative to a faster growing neighborhood
is possible. Whether the allocation or site count measures
physical consumption is open.

### Verification

[Lean](../../verification/Universe/Local.lean) checks the incident
bound on the adjacency representation with the L-018 test, the
rational source and loss bounds, their balance, a sharp example
and the pair exception. The interpretation of the rates as event
expectations and the sum over regions are written deductions.
The formal statement covers the specified formulas. It does
not certify the C++ measurement process.

[Independent enumeration](check_local.py) tested actual split
choices, direct reverse reconstruction and post-event adjacency
at every site of every connected labeled graph through six sites.
The maximum legal fraction at a site for $N=2,3,4,5,6$ was
$1,1/2,1/2,2/3,2/3$. At six sites, 10,080 of 160,224 marked
sites attained the upper bound. These counts weight labeled
inputs equally, independently of their frequency in simulations.
No discrepancy. During proof development the first build flagged
a deprecated conditional lemma. The pinned replacement
`ite_eq_right` checked the same statement.

From the repository root with Python 3.12.3 and the
[pinned Lean installation](../../verification/README.md),
run `python3 experiments/u003/check_local.py` and
`.venv/bin/python tools/verify.py`. CPU enumeration took
10.58 s. NAS `experiments/U-003a.04/check.txt`.
