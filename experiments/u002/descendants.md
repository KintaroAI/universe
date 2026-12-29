# U-002a.05 · Can any descendant of a triangle last?

## Protocol before enumeration

The [one-track turnover bound](inverse_turnover.md) selects
one history for a triangle. Remove the chosen parent and
give a family every opportunity to continue. Under
[distinct changes](../u001/distinct_moves.md) with no ceiling,
start at any triangle on $n\ge4$ connected sites. Keep a
triangle if all its corners and edges survive. On loss of
one edge in a split, take **both** possible daughters if
the third corner was shared. Otherwise the track ends.
If a corner is erased, consider every compatible inverse
parent as its replacement, requiring three separate sites
forming a triangle. Keep multiplicity when histories rejoin.
Do not jump to a neighboring triangle while the original
is intact. Stop all tracks at the first visit to three sites.

Call a triangle special if exactly one outside site touches
it and that site touches at least two corners. Give it weight
11 and every other triangle weight 10. Sum these weights
to obtain $M$ for a family of $m$ tracks. Let $Z'$ count
all next adjacency changes.

1. Predict $Z'\mathbb E[\Delta M\mid H]\le-6m$ on every
   history $H$ before stopping. Check whether equality is
   possible. Require also $M_{\rm next}\le21m$ for every
   outcome. Compare with the unweighted count where the
   upper drift may be zero. Test the counts of losses and
   weight changes separately.
2. Deduce a bound on survival to $j$ [one-channel
   ticks](../u005/distinct_contact.md) and on reaching $g$
   successive generations along any line of descent. Predict
   upper bounds $1.1(7/9)^j$ and $1.1(21/23)^g$ respectively
   before stopping. Count generations on internal split
   success. For the unstopped experiment add $(2/5)^{n-3}$
   for possible boundary visits. No independent clock or
   independent daughter assumption. Check the finite
   probability argument in Lean as V-012.
3. Check directly against all distinct outcomes and all
   triangles on every connected labeled input of four and
   five sites. Reserve all six-site inputs and larger
   pendant, diamond, clique and highly overlapping examples
   until the argument and code are frozen. One violation
   rejects the corresponding claim. No random seeds.

A family that never changes while no observations occur
may still live forever. Bounds on joint events with a
clock do not bound survival conditional on its reading.
The next experiment should measure actual frequencies
and compare to one preselected track.

## Local drift before stopping

For one triangle let $h_i$ count sites outside the triangle
linked to exactly $i$ of its corners, $1\le i\le3$. At least
one such site is needed by connectedness. Set $h=\sum h_i$.

**Three births give two daughters each.** Each inner link can
be transferred with the third corner as the shared site. The
two possible parents give one graph change. Either can give
its role to the child. In each daughter, the dropped endpoint
is now an outside site adjacent to the child and the third
corner. A daughter is special only if every previous outside
contact was on the dropped endpoint. This restricts the gain
to one extra unit per successful birth and at most two units
over all three. Neither daughter of a special triangle can
be special.

**Some changes have no continuation.** Each external site
touching just one corner offers a wrong third choice on two
inner links. Touching more corners offers it on all three.
Thus $F=2h_1+3(h_2+h_3)$ births lose the triangle. A corner
of degree two has no leaf neighbor. A degree-three corner has
just one outside neighbor. If this neighbor touches neither
other corner, both allowed erasures merge two roles. If it
touches one, the one distinct erasure restores the missing
link. One compatible survivor outside the triangle can take
the role. If it touches both, no inverse is possible.
Higher degrees cannot be erased. Write $R$ for twice the
number of corners in the first degree-three case. A merger
elsewhere leaves all three corners and their links intact.

Hence $Z'\mathbb E[\Delta m]=3-F-R$ for one track.
The unweighted drift vanishes precisely on special triangles.
When $F=2$ the only outside link gives $R=2$. When $F=3$
one site touches two or three corners and $R=0$. Otherwise
$F\ge4$.

**Changes in weight.** A special triangle has weighted drift
at most $3(20-11)-3(11)=-6$ in these same units. Starting
at weight 10, first charge $10(3-F-R)$ and then add one for
each special output, including daughters. The following
upper bounds count all sources of extra weight.

- A birth leaving the triangle intact cannot decrease $h$.
  Transferring a link to the outside replaces that neighbor
  by the child or adds a second one. The only way to become
  special is from $F=2$ by transferring the sole outgoing
  link and sharing one of the two other corners. At most
  two gains. A merger in this case cannot make another
  corner acquire an outside neighbor. Both degree-two
  corners have only triangle links. With the at most two
  daughter gains, the drift is at most $-10+4=-6$.
- For $F=4$ the two outside sites each touch just one corner.
  If the corners coincide, no erasure can make the triangle
  special, for the same reason. If distinct, no daughter is
  special and erasing either incident corner loses the
  triangle. Any remaining gain must erase one of the two
  outside sites, each with at most two distinct erasures.
  Again at most four gains.
- For $F\ge5$ the initial charge is at most $-20$. A merger
  preserving the triangle can decrease $h$ by at most one.
  Only erasing an outside contact or replacing a corner by
  its sole outside neighbor can remove one. With $h\ge3$
  this leaves too many. With $h=2$ at most four erasures
  of outside sites and three erasures of corners can
  qualify. Together with the two possible daughter gains
  this still gives drift at most $-11$.

The bounds hold even if raw continuations at three sites
are allowed for this single change. Killing all tracks at
that boundary only decreases the result. A pendant triangle
attains $-6$. The largest next mass from one track is 21.
Add across the family by linearity, including on shared
changes to overlapping triangles.

## From a single change to a lifetime

Write $X$ for the running reading in one-channel units.
Choose any watch in advance of a step, possibly depending
on the history. A binary tick has probability at most
$1/Z'$. Since on every outcome $M'\le21m$,

$$
\mathbb E[(9/7)^{\Delta X}M'\mid H]
\le M-6m/Z'+(2/7)21m/Z'=M .
$$

The chord between 0 and 1 gives the same inequality for
a fractional increment in that interval with the same
upper bound on its conditional mean. No independence
from the family is assumed. For generations, weight each
term of $M$ additionally by $(23/21)^g$ for its own depth
$g$. Only the three successful births advance that term.
The extra cost before normalization is at most
$(2/21)\,3\cdot21=6$ per unit of the previous depth factor.
The sum again cannot increase in conditional expectation.

Stop at first success or a finite cutoff. An initial value
at most 11 buys probability at most $11/[10(9/7)^j]$ of
a live family with reading at least $j$, or $11/[10(23/21)^g]$
of ever reaching depth $g$, respectively. The same argument
with plain mass gives $1.1/s$ for reaching $s$ simultaneous
tracks. Let the cutoff increase. Finally $(2/5)^{N-3}$ has
nonpositive conditional drift down to the boundary by
[L-046](../../verification/distinct.md). Its value there
is one. Add the starting value to any upper bound when
allowing boundary visits. Cap probabilities at one.

## Controls and verification

[Direct output enumeration](check_descendants.py) established
each count below. The held-out program and argument were
frozen at `ff5fa7d`. Changes count input and triangle pairs
times their vote totals. The drift column uses vote units.
Sharp counts were unchanged when continuations to three
sites were discarded.

| Sites | Graphs | Triangles | Changes | Two daughters | Losses | Special | Maximum drift | Sharp |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 38 | 28 | 312 | 84 | 96 | 16 | −6 | 12 |
| 5 | 728 | 1,120 | 23,060 | 3,360 | 6,240 | 80 | −6 | 60 |
| 6 | 26,704 | 74,200 | 2,514,420 | 222,600 | 558,720 | 960 | −6 | 720 |

On the larger pendant, diamond with a tail, ten-clique and
22-page book the maxima were −6, −18, −180 and −600. The
maximum next mass of 21 was attained at each size through six.

[V-012 in Lean](../../verification/Universe/Descendants.lean)
checks the arithmetic reduction from the local census
inequalities, the two rational budget adjustments, finite
stopped experiments with a specified payout and the boundary
drift. Deriving the census from links, assigning the family
mass at each history, fractional interpolation, unions and
infinite limits are written arguments. A stopped experiment
can be represented by nested binary mixtures, each internal
budget the mean over its alternatives.

~~~sh
python3 experiments/u002/check_descendants.py 6
.venv/bin/python tools/verify.py
~~~

Python 3 standard library and the [project Lean environment](../../verification/README.md).
NAS `experiments/U-002a.05/`. The [next question](../u005/unbounded.md)
is whether continuing clocks can fail to tick.
