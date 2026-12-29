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
