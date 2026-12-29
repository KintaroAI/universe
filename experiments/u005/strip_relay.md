# U-005a.21 · Can adjacent sites fail to communicate forever?

## Protocol before proof and histories

A [permanent pair of consecutive hubs](../u001/strip_core.md)
can be linked by an edge that is never itself subdivided.
Test communication with the earlier [selected-edge
relay](relay.hpp). Copy a bit on the transferred edge
to both ends and the child. On erasure copy from the
erased site and the sampled survivor to that survivor.
An ambiguous survivor is chosen fairly. Do not copy
across the third link. Compare one change to that
instrument, broadcasting among **all** sites participating
in the same graph change. Include the shared third site
and, at an erasure, all neighbors of the erased site.
Neither instrument changes a graph vote.

1. In a strip with several internal runs check whether
   a bit confined to one side can ever reach the opposite
   side without going around an end. Derive the length
   dynamics of the gap along the perimeter between two
   hubs on the **same** side with one intervening hub.
   If only the first is informed, predict $z-1$ votes
   increasing a remaining distance of $z$ and between
   $z$ and $z+1/2$ votes decreasing it. Track the
   movement of the last carrier on erasure. Check every
   single transition on short words, including both
   survivor choices. Hold out longer runs for a separate
   check. No jump across a stable interior front is allowed
   by the first instrument.
2. Test a stronger prediction. From two consecutive
   hubs inside a sufficiently long strip, the probability
   of **never** reaching the other under the selected-edge
   relay can be positive even with both sites permanently
   present. Try to prove this tends to one as the minimum
   number of runs on both sides grows. Use an auxiliary
   time with each vote of rate one only to analyze ordering.
   State what happens in actual tick counts. For the
   broadcast instrument predict that the probability of
   no receipt by tick $j$ while the protected interval
   remains interior is at most $3^{-j}$ when the nominated
   clock vote is separate. Compare both on identical graphs.
3. A deterministic obstruction on an infinite strip alone
   is insufficient. Use finite starting graphs. Distinguish
   a limit in preparation size from an estimate at a
   practical buffer length. Set trial parameters after
   checking the local cases. No claim of a physical speed
   or of a finite limiting speed from this example.

## A finite pair with a chance of permanent silence

Prepare a [strip](../u002/strip.md) with a source hub
having at least 240 other runs on each side in the order
of faces. Make the next hub on the right the receiver.
The two sites share a link. The source alone has the bit.
With probability **greater than 99.9%**, the sites stay
adjacent forever and this receiver never gets the bit
by selected-edge transmission. The probability of the
joint event tends to one as the smaller depth tends to
infinity. This is a conservative bound for deliberately
prepared starts. It gives no estimate for a shallow pair.

### Where a message can travel

Walk the perimeter of the polygon from one ear to the
other, on each of its two sides. Successive hubs lie on
opposite sides. Their common link has two incident faces.
The selected links of a split and both candidate directions
from an erased site use only perimeter links. Thus a
signal starting in the interior must reach an ear to
change sides. We will keep even the outermost carriers
away from the ears. We also keep both old hubs internal.

Between two consecutive hubs **on one side** the perimeter
passes around one hub on the other side. Call this a gap.
Its $K$ links correspond to one run of length $K$.
There are $K-1$ intermediate degree-three sites. There
is one split per link and one erasure per intermediate
site. Use independent unit exponential waits per vote
to compute order. The shortest wait picks a uniform
vote, and unaffected votes can keep their residual waits
by the exponential survival formula. The order is exactly
the model's. There is no explosion. At size $n$ the total
rate is at most $2n$. Up to any finite size cutoff the
expected stopped size at auxiliary time $t$ is at most
$n_0 e^{2t}$ by integrating this rate bound. The chance
of hitting the cutoff by $t$ tends to zero. Within a
bounded size the waiting rates are bounded too. The
auxiliary variable is absent from the graph rule and
the clock reading.

Until a boundary hub of the gap reaches an end, start
a message on the first hub with the remainder uninformed.
It fills a prefix. With $z>0$ links from the last carrier
to the other hub, the first split in the uninformed
part sends to the next site. Splits further ahead add
one link. The $z-1$ uninformed intermediate sites can
each be erased. If the last carrier is intermediate,
its erasure advances the signal to the next site with
probability one half. With the other choice the distance
is unchanged. Hence the increase rate is $z-1$ and the
decrease rate lies between $z$ and $z+1/2$. Other moves
leave $z$ unchanged. In particular the intervening hub
does not get the bit. There is no bypass through a diagonal
under this instrument.

### A bound on crossing many gaps

Take a fixed list of $g$ successive gaps already present
when an interval of analysis begins. Run independent
copies of their local votes with permanent bounding
hubs, even if an end later reaches the list. This is a
coupling. On histories where the gaps stay internal, the
moves are identical. Never condition the independent
copies on the behavior of the ends. In this auxiliary
calculation a hub receiving a bit activates the following
gap immediately. Thus the entry time $t$ of a gap depends
on earlier gaps alone. It does not depend on its own
length history. All initial lengths can be arbitrary
positive integers.

At entry the length dominates the process from one.
Indeed, $K-1$ has birth rate $K$ and death rate $K-1$,
so extra initial individuals can evolve with independent
unit birth and death rates. From one the distribution at
$t$ is geometric on positive integers, with mean $a=1+t$
and second moment $2a^2-a$. The masses
$t^{k-1}/(1+t)^k$ satisfy the forward equations by
[the derivative calculation](../u001/strip_core.md#a-local-distribution-without-an-extra-physical-time).
They sum to one. Iterating the equations in integral
form includes all paths with bounded numbers of jumps.
Nonexplosion gives uniqueness by increasing this bound.

For a crossing time $D$ after entry, possibly infinite,
the following estimate is uniform in all earlier gaps.

$$
\mathbb E\left[\frac1{a+D}\,\middle|\,t,\text{ earlier gaps}\right]
\le \frac{5}{6a}.
$$

To see this let $s$ denote time since entry, $y=a+s$,
$w=y+z$, and use $H=1/y-1/w$. It vanishes at arrival.
Write $L$ for the sum over jump rates times the change
of $H$. Until arrival the worst downward rate gives

$$
-(\partial_s+L)H
\le \frac1{y^2}-\frac1{w^2}
 +\frac{z+1/2}{w(w-1)}-\frac{z-1}{w(w+1)}
\le \frac{2}{y^2}.
$$

The last comparison reduces to
$y^2(w^2/2+(2z-1/2)w+1)\le w^2(w^2-1)$.
Use $1\le w/2$, $y(w/2+2z)\le w^2$ and $yw\le w^2-1$.
Integrate conditional changes up to arrival or a finite
horizon, first stopping also at bounded size and then
removing the size cutoff. The conditional increment per
unit time is the displayed derivative plus the sum over
one-jump changes, since multiple jumps have second-order
probability at bounded rates. $H$ is bounded by $1/y$.
Its residual tends to zero. Consequently

$$
\frac1a\,\mathbb E\frac K{a+K}
\le 2\,\mathbb E\left(\frac1a-\frac1{a+D}\right).
$$

The fraction increases in $K$. For the geometric lower
comparison its mean is at least $1/3$. Multiply the
pointwise inequality
$9a^2 K/(a+K)\ge 6aK-K(a+K)$ by $a+K$ to obtain
$K(2a-K)^2\ge0$, then use the two moments above.
This proves the estimate. By iteration, the time $T_g$
from the start to cross all $g$ gaps satisfies

$$
\Pr(T_g\le u)\le(1+u)(5/6)^g .
$$

If one crossing never finishes, set all later times
to infinity and their reciprocal contributions to zero.

### Keeping the ends out of reach

The first attempted argument gave each successive gap
the age of the entire experiment. That fails for gaps
born later at the ends. Use separate intervals and only
gaps present at the beginning of each interval.

Bound all carriers on the source side between two hubs
on that side, initially both the sender. Give both
bounds the bit for an upper comparison. Suppose at
least $M$ runs extend outward beyond each, and choose
$g$ with $2g+1<M$. Work for $32M$ auxiliary units.
Let $d$ be the number of runs outward from one bound.
Stop at that horizon or when either $d$ first reaches
$2g$. The $g$ outward gaps on each side use $2g$ runs
each, counting every other run as a gap and the next
one as its terminal hub. These are buffered until the
stop. The reference processes above apply throughout.

At either end let $F=5d-I$ where $I$ indicates a
singleton outermost run. With $r=19/20$, the relative
rate of change of $r^F$, summed over its votes, is at
most either of the following two bounds according to
the end type.

- At a singleton it is $r^5+r^{-5}+2r-4$.
- At a longer run it is at most $r^4+2/r-3$.
  A newly added run is a singleton. Only length two
  can become a singleton in a single shortening. At
  most two votes do that.

Both are below $-1/32$. Hence the stopped expected
$e^{s/32}r^F$ cannot increase, by the same integration
of one-step changes. This quantity is bounded on the
stopped interval. Its initial value is at most $r^{5M-1}$.
On a stop caused by this end it is at least $r^{10g}$.
At the horizon if $d<2M+2g$ it is also at least
$r^{10g}$ because $e r^{10}>1$. Thus the risk charged
to this end is at most $r^{5M-1-10g}$.

If neither end fails and neither virtual message crosses
its $g$ gaps, all carriers remain on the original side.
The source and its neighbor remain internal. Enlarge
the two bounds outward by those $g$ gaps. Each now
has at least $2M$ runs beyond it. Restart the comparison
with fresh waits conditional on this entire history.
During each interval the probability of any failure
is at most

$$
2\left[r^{5M-1-10g}+(1+32M)(5/6)^g\right].
$$

Start at $M=240$, $g=100$ and double both each time.
Each term at least halves. Summing gives
$4[r^{199}+7681(5/6)^{100}]<0.001$. Starting later
in this same sequence gives a vanishing bound. The
horizons cover all future orderings except a null
event. By [clock renewal](face_clock.md) readings still
advance without limit. The time used in this proof
is unnecessary to state the result.

### Broadcast changes the answer

As long as both hubs are internal, each of the two
faces along their common link has one independent
boundary subdivision vote involving both sites. A
broadcast on either sends the bit. Nominate a separate
boundary vote for each tick. Until exposure or delivery,
a race between those three votes favors the tick with
probability at most $1/3$ including the possibility
of earlier exposure or other delivery as failures of
silence. Sum over the silent waiting steps and iterate.
The **joint** probability of silence and continued
protection through tick $j$ is at most $3^{-j}$.
Conditional on permanent protection, eventual delivery
therefore has probability one. The selected-edge result
does not survive a change in what a participant observes.

### Checks frozen before longer words

[Direct construction](check_strip_relay.py) through
length seven passed on 204 adjacent internal pairs
and 35,800 choices of direction and carrier update
across all tested frontiers. [V-017](../../verification/Universe/Relay.lean)
checks the scalar end comparisons, cleared derivative
inequality, moment minorant, decay comparison and numerical
example bound. The graph coupling, conditional expectations,
integration and infinite sequence of intervals are written.
Use exact integers for the census and both carrier choices
for every ambiguous outcome. Reserve lengths 8–10.

### Matched trial after the census

The held-out 1,792 words passed on 35,200 graph votes,
4,028 adjacent pairs and 761,864 direction and frontier
choices. Proof and local checks frozen at `78fe7de`.
Now compare actual full graphs with two passive instruments.
No virtual waits enter the experiment.

- Start a triangle, make a diamond and alternate sides
  at the right ear until there are $2M+1$ singleton runs.
  Send from the middle hub to the next on the right.
  Test $M=2,16,240$. Use the left ear's smaller-ID
  neighbor to nominate one separate subdivision before
  every change. Stop on first exposure of either marked
  hub to an end, detected by adjacency to an ear.
  Read at 1, 2, 4, 8 and 16 ticks. Score all joint
  frequencies over **all** starts including stopped ones.
- Check that selected-edge receipt always follows an ear
  receipt and entails broadcast receipt. Allow the
  broadcast silence bound four binomial standard errors
  at the bound. At 16 ticks predict joint protection and
  selected-edge receipt over 10% for depth two, protection
  and selected-edge silence over 95% for 16 and over
  99% for 240. Require the joint receipt advantage of
  broadcast over selected links to exceed 95 percentage
  points in both deeper groups. Use observed fractions.
  These finite checks cannot test an infinite horizon.
- Exclude IDs 3164–3171 used for implementation and
  timing. The shallow control gave five deliveries,
  both deeper controls none. The largest start already
  took up to 283,649 changes. Increase the cap to four
  million changes per preparation for complete coverage.
  Freeze IDs 53000–54023 and 54024–55047. Share random
  keys across depths and instruments, with independent
  IDs. Use the [fast sampler](../u002/fast_face.hpp)
  and its original seed keys. Expose the common neighbor
  in its erasure record as in the slower sampler. The
  bit, its receipt and the clock do not affect the votes.

## Matched results

**Both cohorts passed.** Deep pairs stayed protected
and only the broadcast delivered by tick 16. Even at
depth 16 the selected signal often reached an ear
without getting back to the target by then. The shallow
control had many deliveries by both instruments.

All entries count joint events out of 1,024 starts in
each group. Exposed counts the first visit through the
deadline. The other columns require no exposure through
that deadline. Ear and selected refer to the selected
relay. Broadcast is receipt by the same target.

| First ID | Depth | Ticks | Exposed | Ear | Selected | Broadcast |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 53000 | 2 | 1 | 301 | 269 | 23 | 449 |
| 53000 | 2 | 16 | 454 | 567 | 529 | 570 |
| 53000 | 16 | 1 | 0 | 0 | 0 | 691 |
| 53000 | 16 | 16 | 0 | 61 | 0 | 1,024 |
| 53000 | 240 | 1 | 0 | 0 | 0 | 675 |
| 53000 | 240 | 16 | 0 | 0 | 0 | 1,024 |
| 54024 | 2 | 1 | 322 | 250 | 19 | 441 |
| 54024 | 2 | 16 | 457 | 561 | 521 | 567 |
| 54024 | 16 | 1 | 0 | 0 | 0 | 677 |
| 54024 | 16 | 16 | 0 | 58 | 0 | 1,024 |
| 54024 | 240 | 1 | 0 | 0 | 0 | 681 |
| 54024 | 240 | 16 | 0 | 0 | 0 | 1,024 |

Shallow joint receipt by the selected relay was
51.66% ± 1.56% and 50.88% ± 1.56% at tick 16. In
confirmation at depth 240 the joint broadcast silence
counts at ticks 1, 2, 4, 8 and 16 were 343, 118, 14,
0 and 0. Every joint silence count was inside the
specified tolerance. With 1,024 independent trials, a
true .3% event has chance below 5% of leaving zero hits.
Use the written bound for the long future. No finite
observation of zero deliveries proves it.

### Reproduction

[Full graph experiment](strip_relay.cpp) and
[analysis](analyze_strip_relay.py), g++-12, Python
3.12.3, code `9bab278`. Exact integer trials, float64
uncertainty. Serial and parallel timing outputs matched.
The groups took 6.87 and 7.11 seconds. Excluding the
preparations, they used 155,887,903 and 159,136,215
changes, 73,498,349 and 75,078,787 of them erasures,
with 338,062,810 and 344,842,733 redraws. NAS
`experiments/U-005a.21/`. From `experiments/u005` run

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-005a.21
mkdir -p "$w"/{bin,validation}
python3 check_strip_relay.py 10
g++-12 -std=c++17 -Wall -Wextra -O3 -fopenmp -Werror strip_relay.cpp -o "$w/bin/strip_relay"
for workers in 1 4; do
  OMP_NUM_THREADS=$workers "$w/bin/strip_relay" 3164 3172 > "$w/validation/$workers.csv"
done
cmp "$w/validation/1.csv" "$w/validation/4.csv"
for first in 53000 54024; do
  time OMP_NUM_THREADS=36 "$w/bin/strip_relay" "$first" "$((first+1024))" > "$w/$first.csv"
  python3 analyze_strip_relay.py "$w/$first.csv" "$first" 1024
done
~~~
