# U-002c.03b · Carry the words and remove real vertices

[Crossing law](crossings.md) · [Allowed moves](../u001/distinct_moves.md) · [Count ledger](../u003/emission.md)

## Protocol before tests

Ask about **realizability** with the older elementary moves.
Keep the meaning of a site as a graph vertex. Require
each birth and erasure to be a distinct legal adjacency
change from U-001g.14. Do not require uniform random
choice among those moves. The effect of that restriction
must be reported. Prepare the candidate through its adjacency.
Do not supply a vertex label to decide a direction.

1. Encode the axial alphabet, including zero in the second
   word, by pendant trees on an oriented circuit. Try to
   pass a message to the next location using one legal
   birth and one legal erasure, with no net change of core
   inventory. Check that the two directed roles and the
   outgoing link are detectable by bounded neighborhoods.
   Check how many extra vertices this costs.
2. For each whole turn compare yields to the independent
   [local stepping calculation](crossings.py), including
   a stationary example with protected phase, a translating
   word, orthogonal steps, opposite and parallel
   encounters. Use small shapes first. Freeze a longer
   nonplanar shape and a relabeling before the full test.
   Preserve graph connectivity, local legality, absence
   of a net core source, unchanged site meanings under
   permutations and recovery after integer turns.
3. To consume ordinary space, prepare an ordinary branch
   per outlet and pass an existing excitation out by the
   same legal transfer. Require one net loss at a terminal
   collision with a neighboring ordinary site, and a
   reusable outlet. Compare a control without that
   collision. Verify every adjacency after the proposed
   changes by an independent forward and inverse test.
   Include depletion of a finite supply as a failed control.
   Count flight and return events distinct from the core
   clock. Serial execution cannot establish a speed in
   the ambient medium.
4. Try removing the common clock for the word transport.
   Compare circulation under any allowed local delivery
   order with synchronous advances. Separate the number
   of completed visits from the elapsed number of proposals.
   Check how much timing and geometry remain external.
   A bare undecorated circuit and a generic failure to
   choose the intended move are controls for dependence
   on preparation and imposed dynamics.
5. If successful test whether the aggregate supply can
   drive the [earlier exterior calculation](../u004/waves.md).
   That test must identify any separately imposed space,
   collision law, translation from vertices to field units
   and probe response.

## Construction to test

Use an oriented circuit with $N$ stations and two links
of guidance between successive stations. In positive
order the repeated subsequence of vertices is $S,H,D$.
$D$ has one leaf, $H$ none. Station $S$ carries a fixed
pendant star whose 2 to 7 leaves code the six possible
first steps in order $x,y,z,-x,-y,-z$. A second star with
8 to 14 leaves codes a zero or one of the six directed
second steps, in that order. It moves backward on the ring.
A star here includes a distinct root adjacent to the
carrier. There is at most one moving word star at a
carrier. At a station, send the moving star toward $D$
in the previous triple. From $D$ send to $H$, then from
$H$ to the station. The root and its leaves persist.
Detect station, leaf, guide and direction by adjacency.

Before leaving a station a moving word star encounters
the local first step. Compute the integer yield
$1-a\cdot b$. Put one ordinary path with $d$ vertices
outward at each station, initially $d\ge3$, and a reusable
15-leaf star at the station. For **each** unit of yield
transfer this existing star out along the path to its
penultimate vertex. On beginning the return trip erase
the just vacated penultimate vertex into the terminal
leaf, then bring the star home. At $d=2$ stop issuing
pulses to avoid consuming a guide or a station. Repeat
a control omitting the erasure.

Every transfer uses a [slide](../u001/reachability.md).
To move root $x$ from $v$ to adjacent $y$, remove
$vx$, add a temporary site adjacent to $v,x,y$ and
then contract the temporary site into $y$. The intermediate
state can also be obtained from the new graph by a
birth across $yx$ sharing $v$. The terminal erasure is
the inverse of a subdivision incident to a leaf. At each
stage compare both neighboring graph sizes by a separate
forward generator. One slide alone cannot consume anything.

The direction of the outward excursion, the return
state and the choice to repeat the excursion are procedural
in this trial. The transport of the two words uses only
local recognition on the prepared graph. A synchronous
round first runs all due pulses then moves all word stars
three hops. Also test an order with no simultaneous
rounds using one hop at a time into a vacant carrier.
An instantaneous graph is unlabelled. Permanent identifiers
in the code allow stricter comparisons of returned edges
and measurement of visits.

### Tests fixed before execution

- Test the stationary four-sided loop first. Use ordered
  first steps $(x,y,-x,-y)$ and no spatial displacement
  of the second path. Run two turns with 19 ordinary
  sites per station. Check exact counts and reset with
  and without terminal mergers. Find a legal history
  from a **single vertex** for its initial graph.
- Reserve the translating example of U-002c.03 and
  $(x,y,z,-x,-y,-z)$ against $(0,-y,x,0,y,-x)$ for two
  turns with $4N+3$ sites per path. Check a fixed
  relabeling by reversing every initial identifier.
  Repeat with no terminal consumption. Include a
  three-site ordinary supply on every station of the
  stationary example. Expect only the first round to
  complete before depletion.
- Check all reachable **word occupancy** states at
  $N=2,3,4$ in the asynchronous variant. Use indefinite
  supply for the arrival counts only. Check 5,000 legal
  word hops under two different ordering rules for the
  nonplanar example. Verify worst-case count bounds
  without using statistical independence. Require all
  core changes and pulse moves in the synchronous run,
  and all word hops in the asynchronous run, to pass the
  independent local inverse test. No random sampling.
- Bound the chance that uniform choice of a distinct
  change from this graph even starts a designated action.
  A broken tag or an ambiguous choice must be recorded.
  Test whether this mechanism has reduced the cost
  of the prepared geometry or supplies just an encoding.

## Outcomes

[Graph implementation](crossing_graph.py) · [Reference operation](../u001/check_rewrites.py)

~~~sh
.venv/bin/python experiments/u002/crossing_graph.py prepare
.venv/bin/python experiments/u002/crossing_graph.py simple
.venv/bin/python experiments/u002/crossing_graph.py reserve
~~~

The earlier [constructive path](../u001/reachability.md)
reached the entire first 212-vertex graph from one site
in 6,513 legal changes, peaking at 216 sites. All changes
passed a separate replay. The target, temporary growth
and order are deliberately selected. This is an existence
check with no claim about typical growth.

In the prepared encoding a station with code sizes $a_*,b_*$
uses $22+a_*+b_*$ vertices including its two guides, guide
leaf and pulse star, plus the $d$ supply vertices. The
expression counts the station, guides and leaf (4),
the two roots and their leaves ($2+a_*+b_*$) and the
pulse star (16). This encoding spends many vertices on
bookkeeping. It assigns the **same** physical energy to
stations of different encoded vertex counts.

For two turns in each case the table counts every selected
birth and erasure, including transfers out and back.

| Preparation | Initial sites | Terminal mergers on | Births | Erasures | Net loss |
| --- | ---: | --- | ---: | ---: | ---: |
| Square | 212 | no | 1,248 | 1,248 | 0 |
| Square | 212 | yes | 1,024 | 1,056 | 32 |
| Drifting | 215 | no | 1,536 | 1,536 | 0 |
| Drifting | 215 | yes | 1,128 | 1,168 | 40 |
| Nonplanar | 381 | no | 3,960 | 3,960 | 0 |
| Nonplanar | 381 | yes | 3,168 | 3,240 | 72 |

The actual counts matched every predicted encounter for
both vertex numberings. Excluding the ordinary paths, the
core recovered the identical edge set at each turn. Every
temporary change passed the forward check. The pulse travels
a shorter supply path after each loss, reducing the transfer
work. With only three ordinary sites per outlet, exactly
four pulses completed and the second round blocked as
expected. When $d=2$ the program keeps the last ordinary
link unused.

### What survives a change of schedule?

With unlimited visits, permit the moving stars to hop
individually forward whenever the next carrier is free.
There are $N$ stars on $3N$ carriers. Some occupied site
must be followed by a vacancy, so there is always a move.
Stars cannot pass one another. The number of hops of two
stars differs by at most $2N$, since the number of vacancies
between the pair in fixed cyclic order stays in $[0,2N]$.
This holds for any order of permitted hops without a
fairness hypothesis excluding a star.

Let $M$ count word hops only, $Y$ the sum of yields over
all $N^2$ encounters, $C_M$ the cumulative number of
marks due. After a star has made $3N$ hops it has visited
each station once. Over any partial circuit its yield
differs by at most $2N$ from the fraction of that star's
own full-circuit yield. To bound the aggregate more
tightly, split $M$ by the real number $M/(3N^2)$ of
mean circuits. For each star the difference between
its actual visits and the linearly prorated mean at a
given station can exceed one if it leads the other stars.
Use the common start at stations and count all stations
of a star together. The following bound also covers
arbitrary starts,

$$
\left|C_M-\frac{M}{3N^2}Y\right|\le
 2N^2+\frac{2N}{3N}(2N^2)=\frac{10}3N^2 .
$$

The first term bounds incomplete individual turns. The
second bounds unequal hops relative to the mean, since
the full-circuit yield per star is at most $2N$. For
the nonplanar case each star has the same full-turn
yield $N$ by closure of the first word alone. The second
term then cancels, leaving $2N^2$ as tested in the code.
Neither bound assigns a duration to a hop.

The occupancy searches reached all 15, 84 and 495
configurations at $N=2,3,4$ with 24, 189 and 1,440
directed hops. Choosing the smallest or largest eligible
identifier on the nonplanar case gave 1,670 marks due
after 5,000 hops, against the asymptotic prediction
1,666.67. The largest hop spread was 10 in both runs.
The asynchronous test counted demand without executing
outward pulses or placing the motions on a common spatial
slice.

### Why preparation matters

An undecorated cycle cannot distinguish a direction by
a deterministic adjacency rule that respects reflection
at a vertex. Removing a moving root leaves one fewer
message. The transport has no mechanism to replace it.
Even for the prepared graph, uniform sampling among the
earlier distinct changes is implausible as a dispatcher.
Initially at most $N$ distinct births start a prescribed
hop or pulse. Each idle 15-leaf star alone admits
$15\times14$ distinct other births by subdividing one
leaf link and sharing another leaf. Different choices
give different adjacencies. The chance of a designated
first change is at most $1/211$. This bound concerns the
exact schedule. It need not apply to other mechanisms of
circulation.

**Decision.** A wrapped arrangement can direct real net
losses with the originally allowed graph operations. The
example stores the words as structure and imposes a
dispatcher. Paths from a singleton exist, formation and
repair remain open. Test how its [recorded terminal
collisions](../u004/ring_field.md) drive a field after
choosing geometry and elapsed time explicitly.
