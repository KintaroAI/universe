# U-005a.25 · How many transmissions must a return cost?

## Independent protocol before checks

Use [the two relays](loop_read.md) and a single
[surviving binary assignment](loop_bit.md). Ask about
every legal finite history, including leaf fallback,
either survivor in an ambiguous merger, and a record
handed to the survivor on erasure. Start at one site
$h$ of the launch graph. Define $L_h$ by the [shortest
odd walk from that site](return_length.md).

- Predict a bound using one actual route from the
  launch to a return of opposite parity to the carried
  record. Let $B$ count its nonwaiting birth transmissions
  and $D$ all erasures up to that return. Expect
  $L_h\le B+2D$ for the selected relay. For broadcast
  predict $L_h\le 2B+2D+X$ where $X\le D$ counts
  two-link sends between surviving participants in
  an erasure. Test whether $X$ can be omitted.
- Seek equality and failures on cycles, on a square
  approached by a path, and with the source moving.
  Try to break both a lower bound growing with $L_h$
  on transmissions alone and any deterministic speed in
  ticks of a nominated contact.
- Enumerate connected labeled smaller graphs through
  five sites, all nontrivial consistent labels up to
  vertex flips, and all split instructions in both
  time directions. Compare every message transition
  and every location of the carried reference. Hold
  out size six in nondecreasing degree order, including
  every shape, plus longer explicit histories. A
  violation of any local bound blocks the corresponding
  claim. Exact CPU counts, no random draws or fitting.

## Bound for a moving home

Follow the record that waits at $h$ and moves only when
its site is erased, going to the chosen survivor. Count its
parity too. This path is always among the messages. A
successful return supplies another path from the same
launch, ending at the current record **with the opposite
parity**. Fix any such witness. Count its transmissions,
never the total copies sent by the population. A site
change at birth counts once, including a move to the
child. Keep the erasure budget separate, even when a
message waits. Each step uses at most one transmission
on the chosen path.

For an erasure, let $w$ be removed into $v$, restoring
$vx$. The optional shared neighbor is $y$. Count one
in $X$ if the witness broadcasts between $x$ and one
of $v,y$ in either direction. These use two old links
through $w$. Allow the count even if a shorter equivalent
transfer exists. A handoff from $w$ does not count in $X$.

$$
\begin{aligned}
L_h &\le B+2D &&\text{selected},\\
L_h &\le 2B+2D+X\le 2B+3D &&\text{broadcast}.
\end{aligned}
$$

For example, a successful selected return before any
erasure requires at least $L_h$ transmissions on the
witness. A broadcast may need only half that many.
If erasures abound the bounds can say little about an
individual reading.

### Proof

In the graph of sites paired with parity, follow the
distance $d$ from the witness to the **opposite copy**
of the carried record. It starts at $L_h$ and ends at
zero. A vertex flip just interchanges the names of two
copies. Assume throughout that all triangle equations
hold and the sign survives. For a nonzero loop sum the
paired graph is connected, because walking to that
loop and back gives access to either parity everywhere.

On a birth collapse the child back onto its parent,
matching parity along their link. Every new link maps
to an old link or a point with the right parity, by the
[transport rule](../u002/holes.md#birth-and-erasure).
Project the new shortest path. For a wait this alone
connects the old endpoints. For a transmission prepend
at most one old link on the selected relay or two in
a broadcast through the parent. Thus $d$ drops by at
most the stated birth cost.

On erasure the new paired graph is the old one with
**two edges contracted**, the two lifts of $wv$. The
restored link has the sum along $v,w,x$. The old triangle
equation ensures duplicate links agree. A simple shortest
path in the new graph visits each contracted vertex
at most once. Lifting a visit costs at most one extra
link to join the required preimages. This includes the
start and finish, even when the reference moves. A wait
or a selected handoff therefore saves at most two links.

For an active broadcast, view the participants as a
star about $w$. Use the lift matching this particular
message. Its center and $v$ collapse to a vertex $c$.
Take a shortest path from the new message output to
the new target.

- If the path avoids $c$, at most the other contracted
  vertex costs extra. Prepend the old transmission
  through the star, costing at most one link except
  for a send counted in $X$, when two suffice.
- If it visits $c$, discard the prefix ending there.
  From the old input go directly to the needed preimage
  at $c$. This costs at most one link from $v,w,y$,
  using the triangle, and at most two from $x$.
  In the latter case a nonwaiting output from $x$
  already counts in $X$. Lifting the suffix costs at
  most one further link.

Sum the bounds on the decreases of $d$. To tighten an
individual history one can also measure the decrease
if the witness merely waits or follows the contraction.
Add to it the post-event distance from this passive
endpoint to the actual output, at most two. By the
triangle inequality the smaller of this charge and the
erasure bound still suffices. A remote erasure that
leaves the passive distance unchanged costs zero for
a waiting witness.

## Sharp examples and failed alternatives

All examples use a single one on a cycle edge, with
optional vertex flips. Each specified finite sequence
has positive probability under distinct changes with
the prescribed choices of survivor.

1. On an $n$-cycle, $n\ge4$, subdivide successive links,
   passing the message to the other old endpoint each
   time. This takes $n$ selected births. Broadcast can
   cover two consecutive links by splitting at their
   common site, transferring one neighbor and sharing
   the other. A final single link handles odd $n$.
   Both lower bounds are attained.
2. Let $h$ be the leaf on a stem of $k+1$ links to a
   square. The initial length is $2k+6$. Erase the
   nearest $k$ intermediate sites in succession into
   $h$ by inverse leaf moves. The witness waits at $h$.
   Six selected births or three broadcast births suffice
   for the remaining six links. For selected, first
   subdivide the leaf link from the square corner, sharing
   the last corner on the intended circuit. Return by
   that last corner through the new child to $h$. This
   attains the coefficient two on waiting erasures.
3. **Omitting $X$ fails.** Take a pentagon with a stem
   $h,w,x$ where $x$ is on the pentagon. Initially
   $L_h=9$. Erase $w$ into $h$ and broadcast from $h$
   to $x$. Traverse the five cycle links and the restored
   $xh$ in three double broadcasts. Charging two for
   every event would give only eight. The same three-link
   decrease can repeat using ordinary erasures. On a
   stem $a_0,w_1,a_1,\ldots,w_m,a_m$ to a square, attach
   a separate third site to $a_{i-1},w_i$ for every $i$.
   Erase $w_i$ into $a_{i-1}$ in order, sending to $a_i$.
   For even $m$, the $m+4$ remaining links take $(m+4)/2$
   broadcast births. The budget equals $4m+4=L_h$.
4. **Counting only transmissions or only local erasures
   fails.** Start with a three-link tail to a square.
   Subdivide its last link repeatedly, keeping the
   square end fixed and sharing the preceding site.
   Each new child's distance from home is one plus the
   smaller distance of the two preceding sites. After
   $2k$ subdivisions the odd length is $10+2k$. Launch
   now, wait while all these births are undone in reverse,
   then traverse the short tail and square in ten selected
   births or five broadcast births as in the program.
   None of the erasures involves the home or witness.
5. **No deterministic timing law follows.** Attach
   an extra leaf at the launch site of the first cycle.
   Nominate the leaf's blank subdivision as a
   [one-vote clock](distinct_contact.md). That subdivision
   followed by its inverse can repeat arbitrarily many
   times without reaching either cycle neighbor. Or
   transmit round the whole cycle before the first tick.
   No assertion about typical waiting times follows.

## Exact checks

[The script](check_return_bound.py) fixes a spanning
tree to zero. Every other consistent labeling is covered
up to flips. A split with these labels also represents
the reverse erasure whenever the sign survives, since
the child can be flipped so its parent link is zero.
Trying every instruction includes both carrier choices.
For each possible transfer or wait the script compares
distances over every target site and parity. Simultaneous
parity reversal accounts for the other starting bit.

Through five sites on the smaller side, 766 graphs
gave 195 nontrivial assignments, 3,324 labeled split
instructions and 1,015,416 endpoint comparisons across
both directions. All bounds held. The six-site larger
side already exhibited the three-link drop. Histories
with $k=1,2,3$ passed including an erased launch site
with nonzero handoff parity. The held-out histories use
$k=4,5,8,12$ and the larger census uses six sites on
the smaller side.

From the repository root use Python 3.12.3 with the
standard library. All arithmetic is integral.

~~~sh
python3 experiments/u005/check_return_bound.py 5
python3 experiments/u005/check_return_bound.py 6
~~~

## Reserved results

The proof and program were frozen at `f4a5782`. The
six-site inputs supplied 787 degree-ordered labeled
graphs, 953 nontrivial assignments, 29,416 split
instructions and **11,457,420** additional endpoint
comparisons. Degree ties can include more than one
labeling of a shape. There were 696 two-link erasure
transitions with an attainable decrease of three for
at least one choice of target. Every inequality passed,
including the passive-endpoint comparison. The four
longer history groups passed. The largest repeated
example attains $L_h=100$ using 24 ordinary erasures
and 14 broadcast births. The remote example starts
at $L_h=34$ and needs only five broadcast births after
24 erasures away from the waiting witness.

On one CPU worker the development replay took .90 s.
The full command with argument 6, including the smaller
checks, took 10.226 s elapsed, 10.208 s user CPU and
.005 s system CPU. The saved transcript is at NAS
`experiments/U-005a.25/bound/check6.txt`.
