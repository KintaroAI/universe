# U-002a.10 · Does an individual circuit have to expand?

## Protocol before enumeration and tests

There is a steady [supply of short circuits](part_trials.md)
in snapshots of graphs grown from one. Follow one such
circuit through **every** intervening change. Can it
replace its corners while keeping a bounded perimeter?
Allow the number of corners itself to change. Remove
the external sign and use only adjacency and the
correspondence of the circuit at consecutive changes.

### A fixed rule for following the circuit

Start with any simple circuit of length $k\ge4$ with
no chord and no single outside site adjacent to the
entire circuit. These are necessary conditions for
a shortest unfilled circuit. They include some filled
ones as well. Use uniform distinct changes, no ceiling
or feedback, and these updates.

- For a birth on a circuit link, insert the child.
  If the child also links to the preceding or following
  corner, drop the bypassed corner and keep the length.
  This is the elementary slide across the new triangle.
  On all other births keep the old circuit.
- When a corner is erased, try each compatible contraction
  onto an adjacent site. Suppress consecutive duplicates
  around the circuit. Retain only a simple circuit of
  length at least four with no chord or common hub. On
  any other erasure retain the existing circuit subject
  to the same tests. Stop if there is no continuation.
- Test the prediction of a unique surviving continuation
  as an unoriented circuit. No jumping to alternative
  long routes, no deleting newly formed chords, no revival
  after failure. Count a change by the resulting graph
  even if two parents yield it.

### Predictions

Let $q$ count distinct outside sites touching the
circuit. Write $Z$ for the current number of votes.
Test every claim also from prepared graphs, including
ones rarely visited from one.

1. Count all extensions $F$ and potential shortenings
   $S$, before charging failures. Expect $F\ge S+q$,
   including equality examples. Test whether a stronger
   uniform multiplicative bias fails. Try an almost
   complete wheel with one missing spoke.
2. Let $K>k$ be an integer. Stop on loss or first
   reaching $K$. Score an active circuit by its length
   minus $1/10$ when it is the entire graph. Score exit
   by $K$. Predict a conditional mean gain at least
   $4/(5Z)$. Test the resulting expected bound for
   a continuously renewed unit clock and the almost
   sure failure of confinement.
3. An unbounded peak still allows infinitely many
   returns to small size. Try a decreasing positive
   potential $f_k$ with $f_{k-1}/f_k=1+1/(2k)$ and
   $d_k=f_k-f_{k+1}$. Score a live circuit by
   $f_k+\mathbf 1_{q\le1}d_k/20$, a dead one by zero.
   Predict nonpositive drift. In particular test
   whether **every continuously surviving track tends
   to infinite length almost surely**. Look for a
   failure without the correction. This makes no
   prediction that a track survives forever.
4. Enumerate all eligible circuits in connected labeled
   graphs up to five sites, all distinct splits and
   inverses and all compatible carriers. Freeze before
   six, all seven-site shapes, rings, nearly complete
   wheels and larger exceptional fixtures. Use exact
   integer or rational comparisons. Check drift and
   correction terms separately. Formalize the key
   inequalities in Lean (V-020). Retain counterexamples.
   No random trials until those checks pass or a revised
   scope is documented.

This is a material rule for individual perimeter links.
A lower bound on their number does not by itself bound
graph diameter, fixed-radius access using shortcuts
through other sites, or the size of a different circuit
representing the same distinction.

## Stronger prediction before the reserved tests

At four and five the direct census passed. No failure
of the uncorrected return potential was found. Working
out the almost-wheel exposed a missing cost in the
initial reasoning. An erasure can force a chord. Such
a loss is more expensive in a return bound than a
neutral step. Count these losses explicitly and try
a **sharper bound depending on length alone**.

### One change

Call the cycle the rim. Let $r_z$ count the contacts
of an outside site $z$ with the rim, and $a_z$ their
number of runs in cyclic order. Sum only over sites
touching the rim. Every run is proper since there is
no hub. For a selected rim link, sharing the preceding
or following rim corner gives two distinct replacements.
No other rim choice is possible. Each outside neighbor
of either end gives one distinct extension. That
neighbor accounts for all rim links touching one of
its runs, hence

$$
F=\sum_z(r_z+a_z).
$$

A replacement removes the parent on that run of
three rim sites. The child occupies its place. The
old parent now touches exactly two consecutive
members, and no other outside site gains a contact.
For an extension only the shared outside site gains
a contact. A birth elsewhere does not alter any rim
link and cannot make a hub. These rules give unique
valid lifts. The original graph remains connected.

A rim site cannot be erased at degree two since its
neighbors are not leaves. At degree three it has
two nonadjacent rim neighbors and one outside
neighbor $z$. Exactly one **distinct** erasure
restores the link between the rim neighbors if
$z$ touches at least one of them. If it touches both,
either parent yields the same shortened rim. Count
all such votes as $S$, including shortening a square
into a triangle, which ends the track. If $z$ touches
exactly one, a second erasure can replace the site
by $z$. The resulting rim can fail the chord or hub
test. No other degree permits a rim erasure. Off the
rim, erasures can force failure but cannot change
the length of a surviving rim. These cases also
show uniqueness when carrier choices coincide.

Each site counted by $S$ uses one outside incidence.
Thus $F-S\ge\sum_z a_z\ge q$. On a rim of length $k$
with one outside site touching $k-1$ consecutive
corners, $F=k$ and $S=k-1$. Lengthening versus
shortening alone admits no fixed factor above one.

### Leaving a bounded interval

Give the active perimeter score $k-\mathbf 1_{q=0}/10$.
Use score $K$ at loss or at length $K$. A bare rim
has $2k$ votes, all of which leave an outside contact.
The sum of gains is $2k/10\ge4/5$. Otherwise the sum
is at least $F-S$ before charging transitions to a
bare rim. To reach one, the graph must lose its sole
outside site as an outsider. Shortening keeps the
old outside count. Erasing the outside site would add
a chord. A successful replacement by that site must
start from an ear on a single link, as any further
contact would leave a chord. Only the two ends can
be replaced. Thus the cost is at most $2/10$, giving
the same lower bound.

### Return to shorter length

For $k\ge4$ define decreasing positive increments
$d_k$, and use the tail sum as a price for return.

$$
d_4=1,\qquad
\frac{d_{k-1}}{d_k}=1+\min\left(\frac12,\frac6{k-2}\right)
\quad (k\ge5),\qquad f_k=\sum_{j=k}^{\infty}d_j .
$$

These $d_k,f_k$ replace the earlier trial functions
in the stronger prediction only. In particular

$$
f_k=
\begin{cases}
3d_k+3d_{14}/5 & 4\le k\le14,\\
(k+4)d_k/5 & k\ge14 .
\end{cases}
$$

The two expressions agree at the join. Subtract
successive values to get $d_k$. For $k\ge14$ the
second expression is proportional to the reciprocal
of $(k-1)k(k+1)(k+2)(k+3)$, so tends to zero.
Charge zero after loss. Write $H$ for **additional**
fatal erasures, excluding every vote in $S$.
For $k\ge5$ an upper bound on the sum of next-price
changes, in units of $d_k$, is

$$
-(F-S)+\min(1/2,6/(k-2))S-3H .
$$

This uses $f_k/d_k\ge3$. At four there is no successful
shortening and the conclusion holds directly.

- If every outside run has at most two contacts,
  $S\le2\sum_z a_z\le2(F-S)$, enough for the bound.
- Otherwise fix one run of length at least three.
  An endpoint touched by no other outside site
  admits a replacement erasure onto the site of
  the run. This third site already touches at least
  two remaining members of the run and gains the
  next site outside it. A chord is forced, giving
  one unit of $H$. A multiply touched endpoint
  contributes at least **two** incidences unused by
  $S$, and then there are at least two outside runs.
- With two fatal endpoints, $F-S+3H\ge1+6=7$.
  With one fatal endpoint it is at least $2+2+3=7$.
  The positive term never exceeds seven since
  $S\le k$ and the two fractions cross at fourteen.
  With neither fatal, $F-S\ge2+4=6$ and $S\le k-2$.
  Again the sum is nonpositive.

An almost-wheel therefore **should not** violate the
original return bound once deaths are scored correctly.
Check the initially proposed correction too. For
$5\le k\le14$ predict equality in the new bound on a
rim with one ear. At and above fourteen add two
outside sites whose contacts run on complementary
arcs including both common endpoints, with each
arc at least four links. Predict $F=k+4$, $S=k-2$
and equality. Reserve those fixtures as well.
If both are true, check whether a decreasing
supermartingale that sees only perimeter and death
can ever give a better uniform return ratio.

## Consequences

**A continuously surviving circuit leaves every fixed
perimeter behind, almost surely.** This is stronger
than an unbounded maximum. The following two arguments
explain why both statements are needed.

### First exit

From length $k<K$ let $\tau$ stop at loss or length
$K$. Write $I$ for the indicator of a bare start.
Through any finite horizon $t$, sum the conditional
gain bound up to the earlier of $t$ and $\tau$.
The final score is at most $K$. If $N$ is a renewed
watch nominating one distinct change before each
vote, the expected number of its hits up to that
same stop is the expected sum of $1/Z$ over those
changes. Count the exiting change too. By increasing
the horizon,

$$
\mathbb E N_\tau \le \frac54(K-k+I/10).
$$

This compares quantities on the same history.
The watch may nominate a change that kills the
circuit. It need not be independent. A watch can be
continued after exit by any valid nominations. The
[unbounded clock result](../u005/unbounded.md) implies
infinitely many hits on indefinite survival within the
interval, contradicting finite expectation if that
event had positive probability. Thus exit occurs
almost surely. This proves unbounded peaks on infinite
survival by using every integer $K$.

### Returning to a smaller size

Starting at $k>L\ge4$, stop at loss or reaching $L$.
The stopped price has conditional expected gain at
most zero. At any finite horizon every hit already
costs $f_L$, and all other scores are nonnegative.
Increase the horizon. This gives

$$
\Pr(\text{reach }L\text{ before loss}\mid\text{present history})
  \le f_k/f_L .
$$

The condition is on history up to now, **not**
on survival later. No finite lifetime assumption is
needed. This holds also at the first hit of any larger
length by conditioning on its finite history. A
trajectory surviving forever and returning below a
fixed bound infinitely often must first reach arbitrarily
large $k$, then come back down. Its probability is
bounded by this ratio for every $k$, tending to zero.
Take a countable union over $L$. The argument also
covers every circuit started at any finite step since
there are finitely many then. It does not claim the
existence of an infinite survivor.

| Current length | Return to 4 at most | Return to 8 at most |
| ---: | ---: | ---: |
| 8 | 20.031% | Already there |
| 16 | 1.104% | 5.510% |
| 32 | .0396% | .1974% |
| 64 | .00133% | .00664% |

These are rounded **up**. They are bounds for the
specified material correspondence, not fitted rates.

### Optimality within a class of bounds

On a rim with one ear, lengths at least five, there
are three extensions and two shortenings. Replacing
either end by the extra site is allowed. All other
votes preserve length. On the two complementary fans,
take both arcs at least four links long. The two
outside sites have degree at least five. The two
shared endpoints have degree four. Every other rim
site gives exactly one shortening. Both sites off the
rim have one run, and the total number of contacts
is $k+2$. Thus $F=k+4$ and $S=k-2$, with no additional
loss. These preparations force equality at every
length, using the ear through fourteen and the two
fans thereafter.

Any nonnegative decreasing price $g_k$ depending
only on length, zero at loss, with nonpositive
conditional drift for **every** allowed state must
therefore satisfy, for $e_k=g_k-g_{k+1}$,

$$
S e_{k-1}\le F e_k,\qquad
e_{k-1}/d_{k-1}\le e_k/d_k .
$$

The second inequality uses the appropriate equality
preparation at each $k\ge5$. For $k>L$ choose
$c=e_k/d_k$. The part of the sum before $k$ gives
$g_L-g_k\le c(f_L-f_k)$ and the tail gives
$g_k\ge c f_k$, allowing a nonzero limit of $g$.
Cross multiplication gives $g_k/g_L\ge f_k/f_L$
whenever $g_L>0$. This proves optimality for that
class of supermartingale bounds. It does not say
the actual return probability attains the bound or
that a method using additional information cannot
improve it.

### The initial test

Both original trial functions worked but were
unnecessary. For the one without the correction,
$3/(2k)$ is below the stronger allowed excess and
the charge $2k+3$ for a loss in its increment units
exceeds three.

For completeness, adding the small correction also
works. With at least two outside contacts counted
as **distinct sites**, the uncorrected gain in these
units is at most $-2+3/2$. At most ten changes can
bring this down to one or zero outside sites. At most
two internal replacements can disconnect every
current outside contact from the rim. All contacts
would have to occur at the dropped corner. Erasing
an outside contact can remove only one, hence at most
four votes when there are two contacts. A replacement
of a corner by an outside site can remove only that
site as a contact, and can survive only when the site
touches just two consecutive corners. This adds at
most four votes. A shortening keeps every outside site
touching, so only length-preserving arrivals can add
the correction, at most $10/20$ in all.

With one outside site touching $r$ corners, at least
$r(r-1)$ spoke subdivisions leave its old contacts
at other sites and add a new outside contact, by
choosing a different spoke as the shared neighbor.
These steps lose the correction. Shortenings can
increase it by at most $3/(40k)$ each. The sum of
price gains is at most

$$
-1+63r/(40k)-r(r-1)/20<0.
$$

Check $r=1,2,3$ at $k\ge4$ directly. For $r\ge4$
use $r<k$ and $r(r-1)\ge12$. The bare rim keeps
length and correction on every vote.

## Independent checks

The [enumeration](check_circumference.py) constructs
each graph output and tries every compatible parent
by direct reversal. On the reserved six-site graphs
21,120 eligible circuit starts gave 652,140 comparisons.
There were 123,120 extensions, 30,960 potential
shortenings, 49,860 losses and 720 returns to bare
rims. Of the initial states 360 reached exact equality
in the clock guarantee and 420 in the new price test.
The 853 seven-site shapes gave 1,535 eligible starts
and 75,697 comparisons. No mismatch occurred.

All reserved tests passed including the 12-site
ring with two-step links, full and nearly complete
wheels up to 32, and the two fans at 14, 15, 32
and 70. The almost-wheel at 32 had 32 extensions,
31 shortenings and **two** fatal replacements.
Counting only the first two would have given
the wrong sign of the return drift.

[Lean](../../verification/Universe/Perimeter.lean)
checks the finite charge inequalities, adjacent
prices, the bound on a finite stopped tree and two
steps of the optimality argument. Classification of
graph votes and infinite-horizon reasoning are
written proofs. No simulation can check the infinite
limit. The [growth measurements](perimeter_trials.md)
test finite behavior.

Code `71c91d7`, Python 3.12.3 standard library,
exact integers and rational operations. NAS
`experiments/U-002a.10/validation/`. Run from
`experiments/u002`.

~~~sh
python3 check_circumference.py 6
python3 check_circumference.py held
~~~
