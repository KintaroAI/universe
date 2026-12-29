# U-002a.14 · If we can reselect the circuit at every step

## Protocol before enumeration

Replace the [family](family_size.md) by a single
arbitrary nonzero binary assignment on any finite
connected graph. Transport it passively using the
same rule. Stop on its loss. Keep uniform distinct
moves including erasures. Allow all new choices
of detecting circuits on every snapshot. Write

- $g$ for the minimum length of any closed odd walk.
- $m$ for the number of unoriented simple odd
  circuits of length $g$.
- $U$ for all sites on any simple odd circuit of
  length **at most one longer**, and $h=|U|$.

Predict $U$ consists exactly of sites with shortest
odd return at most $g+1$. We expect an analogue of
unbounded peak size even without a chosen history.
Either some readings require arbitrarily long
walks at **every** site, or there are times with
arbitrarily many sites within one link of optimal
cost. Ask whether one link of slack can be removed.

### A price for changing multiplicity

Stop on loss or $h>M$ for any $M\ge4$. Before
exit, $4\le g\le M$ and $1\le m\le N=M!$.
For $c=M+2$, $R=(c+1)N^c$, try the score

$$
P=R^{g-4}(N/m)^c
$$

with a factor of $1/2$ if the entire graph is
a single minimum circuit, and exit value
$R^{M-3}$. Before relying on the absolute
scale, test the gain divided by the current
score. An erasure costs at most one in these
units. Predict that only erasures with removed
site in $U$ or the sole outsider of a minimum
circuit can hurt. There should be at most
$2(M+1)$ such erasure votes, including cases
of a shift to the bare graph.

For each birth let $d$ be the number of previous
minima that do not retain their length. Count
$d=m$ on a strict increase in $g$. Predict gain
at least $cd/m$ and $\sum d\ge2m$ away from
the bare cycle. Hence mean relative gain at
least $2/Z$ on $Z$ votes. Check the resulting
finite expectation and try to tighten the rate.
Record which conclusions would fail if $g$
alone were used as a score.

### Controls and holdouts

- Recompute simple circuits, all transported
  signs and all root lengths directly. Count
  votes on connected labeled graphs through
  five, then hold back six-site shapes and
  seven-site shapes. Check the claims on every
  nonzero sign class, including erasures with
  two parent choices. Use exact comparisons with
  $M=h$ and $M=n+1$ where $n$ is the current
  graph size. Test a subset of the scores if
  needed after checking the one-step conditions.
- Try one marked link with one short return
  path and many paths a link longer. Predict
  arbitrarily many erasures can create new
  minima without touching a current minimum.
  Test whether $m$ and $g$ alone then suffice
  for a uniform drift towards more expensive
  detection. Keep the earlier [equal-path
  construction](fan_repair.md) as control.
  Try to refute it using internally disjoint
  paths of lengths 3 and 4, with ears on the
  longer ones. Hold out counts 3, 8 and 32.
- Check key finite inequalities in Lean (V-024).
  If the bound holds, test which side of the
  length or multiplicity alternative accounts
  for observations in fresh worlds. Reserve the
  population, seed ranges, geometric comparisons
  and thresholds before numerical runs.

A growing number of possible reading sites is a
different observable from the size of the
smallest reading circuit. None of these static
tests provides an actual signal in flight.

## Two changes before tests

The path example as first proposed supplies many
possible new witnesses but also many births extending
the only old one. Add a second fixture. Number the
marked link $01$, complete it to a square on
$0,1,2,3$, and add paths $0,c,x_i,d,1$, with
a separate ear on each $cx_i$. With at least
three such paths predict just four extension
votes on the old square and one erasure per
$x_i$ replacing the two internal links by $cd$.
That erasure doubles the count of minima. Check
the version without shared $c,d$ too. Increasing
multiplicity should then have arbitrarily many
votes against a fixed number favoring longer
length in the shared version.

We also expect no erasure exception at the sole
outsider. A bare result means the previous graph
was obtained by a birth on a bare cycle. Such a
birth is a slide and puts the child on a minimum
circuit. Thus charge to $U$ in every case. Try
$c=M+1$ alongside the first price. Keep the base
$R=(c+1)N^c$ for each respective version.

## First controls

The first checker expected a shared neighbor in
every split and stopped on a leaf elsewhere in a
five-site graph. Such a split cannot cut a circuit
link. Added that condition and reran. At four and
five sites 195 sign classes passed 3,384 changes
and 780 price tests using both exponents at both
size limits. There were 300 losses. For the reserved
paths without shared junctions predict $4r$
extension votes (four for the shared version) and
at least $r$ erasures adding a second shortest
cycle. Some may come from additional degree-three
corners. Keep all six- and seven-site shapes.

## Proof allowing erasures

A shortest odd walk is a simple circuit. Otherwise
cut at a repetition. At least one of the smaller
closed walks is odd. Each cut costs at least two
links on the discarded side. The same argument
forces simplicity at length $g+1$. Consequently
the test for $U$ using all root return lengths
is exact. Each minimum has neither a chord nor
a common hub. Representing its vertices in a
canonical order and padding by the other sites
gives at most $M!$ such circuits on $U$.

### Relative gains

By the [birth projection](fan_repair.md#growth-alone),
each new minimum at unchanged length lifts back
to a different old one. Every old minimum has
a continuation at unchanged length precisely
when untouched or slid. Thus if $d<m$, then
$g$ stays unchanged and the new count is $m-d$.
The relative score gain for a nonbare state is

$$
(m/(m-d))^c-1\ge c\,d/m .
$$

Indeed the fraction in parentheses is at least
$1+d/m$. Expand its power or induct on the
exponent. When $d=m$, $g$ increases. A birth on
a nonbare graph never makes a bare graph. A
nonbare graph has more sites than $g$ and each
old circuit has a lift of length at most $g+1$.
Even allowing $N$ new minima the gain is then
at least $R/N^c-1=c$. Exiting on excessive
support gives at least this much gain from
**any** pre-exit state.

In a nonbare graph each minimum has at least
two insertion votes, using an outside neighbor
at either of the two adjacent links. Sum the
losses of minima over birth votes, counting each
minimum once for each of its insertions. This
gives $\sum d\ge2m$, even when multiple minima
are hit at once. The total relative gain from
births is at least $2c$.

Suppose now an erasure lowers $g$ or adds a
new minimum at unchanged length. A new simple
odd walk of length at most $g$ has to use the
one restored link. Replacing that link by its
two-link preimage through the erased site gives
a simple odd circuit with length at most $g+1$.
Hence the erased site is in $U$. If the new
graph is a bare cycle, an inverse birth on it
is a slide putting the erased site on a previous
minimum. This accounts for every possible loss
of score, including the half factor. Erasing
the assignment itself ends the experiment and
earns the upper score. There are at most $2h$
votes removing a site in $U$.

Use $c=M+1$. In nonbare states the sum of the
relative gains is at least $2c-2h\ge2$. A bare
start has $2g$ slides, each at least doubling
the score. Since $P\ge1/2$, the mean **absolute**
gain is at least $1/Z$ in both cases. This
also proves the original choice $c=M+2$.

### What must eventually change?

Truncate at a finite number of changes. Sum the
expected absolute gains and compare with the
mean ticks of a continuously nominated single
vote. As in the [family proof](family_size.md),
monotone convergence gives

$$
\mathbb E[\text{ticks through loss or }h>M]
\le R^{M-3}-P_{\rm start}.
$$

The [clock cannot freeze](../u005/unbounded.md),
so loss or exit occurs almost surely. Apply this
for all integer $M$ above the initial $h$.
**On any indefinite survival except for a null
set, $h$ has unbounded peaks.** This permits
arbitrary reselection and the full rule including
erasures. Either the minimum length itself is
unbounded, or bounded length requires arbitrarily
many places with a nearly optimal reading.
The conclusion concerns simultaneous sites even
if different circuits share most of them.

One can eliminate the arbitrary cap from a
conservative rate. At $M\ge4$ use $N\le M^M$,
$c=M+1$ and $c+1\le M^2$. Then
$R^{M-3}\le M^{2M^3}$. The chance of still
surviving and never having exceeded $M$ by
$M^{3M^3}$ ticks is at most $M^{-M^3}$. The
sum of the probabilities beyond any starting
index goes to zero. Thus almost surely every
sufficiently large $M$ has already been exceeded
by its stated deadline on indefinite survival.
The constants do not estimate actual crossing
times.

[Lean](../../verification/Universe/Reselect.lean)
checks the multiplicity ratio, arbitrary integer
power, gain on a length jump, combining relative
gains and the score floor. The graph census and
probability argument are written. The earlier
[finite expectation check](../../verification/Universe/Footprint.lean)
can use twice the new score to match its gain
normalization.

## Reserved outcomes

The [checker](check_reselect.py) at `adcce2c`
simultaneously evaluated the two exponents with
$M=h$ and $M=n+1$. It used explicit simple
circuits and two-copy searches from every site
for each assignment and parent. No failed
comparison in the reserved tests.

| Shapes | Signs | Votes | Parent cases | Complete scores | Losses |
| --- | ---: | ---: | ---: | ---: | ---: |
| 112 at six | 89 | 2,743 | 3,073 | 356 | 130 |
| 853 at seven | 1,116 | 51,002 | 59,396 | 4,464 | 1,700 |

For three, eight and 32 disjoint long paths,
the observed extension and extra-minimum counts
were $4r$ and $2r$. In the shared construction
they were four and $r$. At $r=32$ all four
lengthening moves led to **33** equally short
length-five circuits. All 32 increases in
multiplicity at unchanged length gave exactly
two shortest circuits. The sites removed by the
latter erasures and their neighbors were outside
the original square.

Indeed the only outside incidences on the
square are $0c$ and $1d$. These give the four
insertions. The $x_i$ have two distinct inverses
each, restoring $cd$ or the link between $d$
and the ear. Only $cd$ supplies a second
length-four route. All other vertices lack
an inverse. Thus for a score $f(g,m)$ with
$f(4,2)<f(4,1)$ and a finite upper bound at
length five, the sum of changes is at most

$$
4\big(\sup_m f(5,m)-f(4,1)\big)
+ r\big(f(4,2)-f(4,1)\big).
$$

It is negative for sufficiently many paths.
This rules out this kind of uniform positive
drift using only the exact minima. It does
**not** prove the extra link of slack necessary
for the eventual peak statement.

### Reproduction

Python 3.12.3, exact rational arithmetic.
NAS `experiments/U-002a.14/validation/`.
Shapes took 27.26 s and paths 10.76 s.
Run from `experiments/u002`.

~~~sh
python3 check_reselect.py small
python3 check_reselect.py held
python3 check_reselect.py paths
~~~

### Extension to any surviving old response

Before a separate check, predict the same proof
works with a vector of binary tests. A circuit
counts once if **any** surviving assignment from
a fixed original list reads odd. At erasures
drop any inconsistent assignments. A walk with
a nonzero response always lifts to one with a
nonzero response, even if the list has shrunk.
The growth, erasure and bare tests above then
still apply. This covers the entire space of
assignments present when recording began, without
selecting a particular sign or daughter. Check
all such full lists through six-site shapes.
Include losses of some coordinates and a case
with an odd reading possible at one extra link
but no shortest circuit at the same center.

For the full list, one change can remove many
coordinates, but cannot add any. Use the same
minimum and count each qualifying circuit once.
A shorter detected walk lifts to one that read
in some old coordinate. So the same erasure
charge holds. A slide on a bare result gives a
previous minimum because a surviving coordinate
reads on the cycle and its slide. A bare old
cycle has only one independent measurement.
Births preserve the entire list injectively, so
the relative gain proof is unchanged. The same
argument works for a preselected sublist.

[Direct comparison](check_ball.py) passed all
3,024 changes through five labeled sites and
1,263 more among 43 nonempty initial pools
on six-site shapes. Among the 1,521 compatible
parent checks at six, 20 lost some but not all
nonzero assignments. The shared square and
length-five case passed. See [commands and
readable balls](ball.md#reserved-results).
This applies to arbitrary readings of old
information. It makes no claim about adding
new assignments at later times.
