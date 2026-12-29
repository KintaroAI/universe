# U-002a.11 · Can a material circuit survive at unlimited length?

## Protocol before checks

The [length theorem](circumference.md) leaves an
unbounded circuit as the only possibility for
indefinite survival. In the [finite trials](perimeter_trials.md)
chords ended 880 of 973 lost tracks. Try to prove
almost sure extinction of each circuit even with
unlimited expansion. Continue with **exactly** the
same graph votes, track policy and stopping rule.
No new random histories are needed for the proof.

1. Construct a short recipe forcing failure at any
   three consecutive corners. Test the recipe and
   its interference conditions including remote
   changes, both parent choices and possible earlier
   death. An event of positive probability at every
   finite state is insufficient.
2. Control the rate of local changes even when an
   initially small degree is exposed to an arbitrarily
   large neighbor. Try a uniform short-time tail bound
   for the number of incident changes at one site.
   Try to break a bound that uses just the initial
   degree as an instantaneous rate estimate.
3. Show that an indefinitely growing circuit cannot
   avoid states with many triples whose own and
   neighboring degrees are moderate compared with
   perimeter. Use changes in the number of exterior
   incidences together with length. Keep the analysis
   conditional on current history. Do not assume
   independent marks, future size or turnover.
4. Combine the estimates only after testing the
   local charges and the algebra. Require exact
   comparisons on every eligible circuit through
   five sites, then withhold six and seven-site
   shapes and larger high-degree controls. Use
   separate proof checks for the counting and
   numerical inequalities (V-021). Preserve any
   failures. Scope a partial conclusion if necessary.

## Candidate proof before testing

Let the current graph have $Z$ distinct changes.
For analysis only give each one rate one. Equivalently
attach a fresh independent exponential holding time
of rate $Z$ to the current graph and follow the usual
uniform jump. This **does not change the jump law**.
The sum of reciprocal vote counts diverges almost
surely by [the clock bound](../u005/unbounded.md),
including its treatment of the singleton. Conditional
on the jump chain, the expectation of the exponential
of minus the total holding time is the product of
$Z/(Z+1)$ over jumps, hence zero. No finite exposure
contains infinitely many jumps. This auxiliary
parameter has no claim to be physical time.

### A recipe using three sites

![Four stages of the local change. Replacing p by w, inserting b and erasing it into p leaves an extra link between a and p.](chord.png)

Take consecutive members $a,p,x$ of a live rim.

1. Subdivide $px$ with a new $w$, sharing $a$. The
   slide puts $w$ in place of $p$. Now $p$ is
   outside touching $a,w$.
2. Subdivide $wx$ with $b$, sharing $p$. Insert $b$
   between $w$ and $x$.
3. Erase $b$ into $p$ and restore $px$. The site $p$
   touches $w$ and not $x$ just before this erasure.
   Replacing $b$ by $p$ leaves $pa$ as a chord
   across $w$. The track ends.

These actions are single distinct votes. If no other
change removes or changes the neighbor list of any
of the named sites while present, they work despite
unrelated changes. A named rim member cannot be
removed from the rim without a change there. Nor can
the outside $p$ reenter it without a neighbor change.
Other moves can end the track earlier, which also
counts as success of the extinction argument.

The rate of disturbance of even one degree-three site
can be arbitrarily large at the start. A high-degree
neighbor offers many subdivisions with that site as
shared neighbor. Freezing its initial rate throughout
the recipe would not be justified.

### A uniform bound on changes around one site

Fix an integer $M\ge1024$. Start a counter at one
site of degree at most $M/64$. Count each change to
its neighbor list while it survives, including
substitutions. Stop at its erasure, at $M$ changes
(an alarm) or at exposure $1/(1024M)$, whichever
comes first. An erasure of the site itself ends
the counter without an increment. Claim a uniform
upper bound for its alarm probability

$$
\frac{\rho_M}{1-\rho_M},\qquad
\rho_M=4M\exp(-5M/128).
$$

A monitored site has degree below $2M$ before its
last counted event. Classify its increments according
to the graph **before** the vote. Call a neighbor
hot if its degree is at least $2M$.

- $A$ counts growth by being the shared site on a
  split by a hot neighbor. In an ambiguous split
  choose one such neighbor if possible, breaking
  ties deterministically.
- $B$ counts replacement of a hot neighbor by a child
  through subdividing the link to that neighbor.
- $C$ counts everything else, including erasures
  affecting the list.

At a hot neighbor of degree $d$, at most $d-1$ votes
can give the first outcome through it and at least
$d-1$ give the second on that link. Thus the rate of
$A$ is at most that of $B$. At a cold neighbor fewer
than $2M$ votes share the monitored site through
that neighbor and at most $4M$ subdivide the link.
At most two erasures per neighbor can affect the
list. The rate of $C$ is at most $16M^2$.

#### Controlling many counters at once

Prespecify a rule starting at most $p$ distinct
counters. They may be activated on the basis of
the past. Additional counters here start at birth,
after the birth event, and all use the original
deadline. Sum their cumulative scores

$$
X=\sum (A-2B+4C).
$$

A vote affects at most four previously active
counters. Add zero entries to four. By convexity
the multiplicative change of $\exp(X/16)$ is
at most the average of the four individual changes
with exponent $1/4$. In the sum over votes, hot
events have nonpositive contribution, since

$$
(\exp(1/4)-1)+(\exp(-1/2)-1)<0.
$$

The cold contribution per counter is at most
$16M^2(\exp(1)-1)/4\le8M^2$. The bounds follow
also from the exponential series, using
$\exp(1/4)<4/3$, $\exp(1/2)>3/2$ and $\exp(1)<3$.
The instantaneous expected increase of the
exponential score is at most $8M^2p$ times itself.
Integrate this inequality with the process stopped
at a finite jump count. There are then only finitely
many states from the fixed start. Pass to the limit
using nonexplosion and nonnegativity. At the deadline

$$
\mathbb E\exp(X/16)\le \exp(Mp/128).
$$

No independence between sites has been used.

#### Why a remote cause cannot evade the bound

If the first site alarms, include it in a collection.
At each included site trace every counted $B$ event
back to the start of that adjacency during monitoring.
An initial neighbor costs one of at most $M/64$
places. A restored neighbor from an erasure costs a
$C$ at the site. Otherwise the neighbor entered as a
newborn on a counted split. A newborn has degree at
most three, so must itself have alarmed since birth
before becoming hot. Include it and continue, keeping
each child only once. The collection is finite by
nonexplosion. An adjacency removed and later restored
is charged anew to the restoration.

Suppose the collection has $p$ sites. Each new child
can be charged on at most three birth links in total.
Each monitored site has exactly $M$ increments. Hence

$$
\sum B\le pM/64+3p+\sum C,\qquad
X=pM-3\sum B+3\sum C\ge3pM/4.
$$

To use the expectation estimate, specify a rooted
ordered discovery tree for the collection. Each edge
names the index from 1 to $M$ of the parent's counted
change at which to start a monitor on the new child.
Select one incoming discovery edge for each site
other than the root. All edges point toward younger
sites and the collection is reachable from the root.
The resulting tree can be followed online. Ignore
a planned birth that fails or duplicates a monitor.
There are at most $4^p M^{p-1}$ specifications, by
encoding the ordered tree with balanced parentheses
and then its indices. No graph identities have to be
guessed. For any fixed specification the chance of
$X\ge3pM/4$ is at most $\exp(-5pM/128)$ by the
exponential estimate. Summing over specifications
and $p\ge1$ gives the claimed geometric bound.

### Finding opportunities even on a growing rim

Let $E$ count links between the rim and its exterior.
Write $r_w$ for an outside site's contacts with the
rim, $d_w$ for its degree and $R=\sum_w r_w d_w$.
Use $k$ for length, $b=1/100$, $z=k^b$ and $u=1/z$.
Call a snapshot regular when

$$
E\le kz,\qquad R\le kz^3.
$$

The powers here only serve a proof. They give very
large, impractical thresholds. We need visits to
regular states at arbitrarily large length on any
positive-probability event of indefinite survival.

From the [vote census](circumference.md#one-change)
$E\le F\le2E$ and $S\le k$. We also have two bounds
on $E$ over current votes.

- Summed decreases in $E$ over **surviving** changes
  are at most $8E+4k$. A slide dropping a site can
  lose at most its outside links. Each rim member
  offers two slides, costing at most $2E$ in total.
  Insertions add a link. Other births cannot lower
  the count. An outside erasure affecting the count
  removes at most three such links, with at most two
  votes per outside contact site, hence at most $6E$
  altogether. On a shortening the erased site loses
  one. On replacement the new member could touch
  only two members before, or a chord would follow.
  These rim erasures cost at most two per vote and
  at most $4k$ in all.
- At least $(R-E)/2$ distinct births increase $E$
  by one at fixed length. For each contact at $w$
  take any of its other $d_w-1$ links and subdivide
  it with that rim contact as the shared site. The
  link is off the rim. A second endpoint can give
  at most a second representation of the same vote.

Use the bounded nonnegative potential

$$
U=10000u+V,\qquad V=u\max(0,1-E/(2kz))
$$

and value zero at loss. Consider its change summed
over votes. For the first term, the mean value
theorem bounds the drop in $u$ in an extension by
at least $bu/(4k)$ and the rise in a shortening by
at most $4bu/k$. The sum for $10000u$ is at most
$(u/k)(-25E+400k)$.

For $V$ change $E$ first at fixed length. Any
decrease costs at most $u/(2kz)$ per unit. If
$E\le kz$, each counted increase by one earns the
full corresponding decrease of $V$. Varying length
by one at the resulting exterior count costs at
most $4u/k$. Indeed on the positive branch the
absolute derivative at length $t$ is at most
$(1+3b)t^{-1-b}$, valid as a Lipschitz bound
also where the other branch takes over, with
$k-1\le t\le k+1$. Only $F+S\le2E+k$ votes can
incur this cost. Dropping negative changes at death,
the total for $U$ is bounded above by

$$
\frac{u}{k}\left[-13E+406k-
\mathbf 1_{E\le kz}\frac{R-E}{4z}\right].
$$

For $z\ge100$ outside the regular set this is at
most $-1$. When $E>kz$ use $-13+406/z$. Otherwise
use $(406-(z^2-1)/4)/z$. Thus starting outside
the regular set at such a length, stop on a regular
state, smaller length with $z<100$, or death. The
expected sum of $1/Z$ up to stopping is at most the
starting potential. This follows by summing the
one-step conditional drift through each finite
horizon. [Divergent exposure](../u005/unbounded.md)
gives almost sure stopping. Apply after each finite
starting history. On indefinite survival the
[length theorem](circumference.md#returning-to-a-smaller-size)
gives $k\to\infty$. Therefore, outside a null event,
regular states occur at arbitrarily large lengths.

### Parallel opportunities

At a regular snapshot set $M=\lceil z^4\rceil$.
For large $k$ all but a vanishing fraction of rim
sites have degree at most $M/64$ and **all** their
neighbors also have degree at most $M/64$. Indeed
the sum of rim degrees is $2k+E$. Count each large
rim degree and its two adjacent rim sites. Count
contacts with large outside neighbors using $R$.
At most

$$
64[3(2k+E)+R]/M=o(k)
$$

sites can fail. Partition the rim into disjoint
consecutive triples, dropping up to two sites.
At least $k/4$ triples remain with every member
passing, for sufficiently large $k$.

Try the recipe on each remaining triple in an
exposure window of length $s=M^{-3}$. This is
within the alarm horizon. Give each trial a
separate independent rate-one Poisson clock.
At a ring of its clock execute its next prescribed
vote while that trial is valid. Disable the trial
on any other change affecting one of its named
sites, including erasure of the site. The remaining
legal votes have ordinary unit rates. Disabled
clocks produce no real change. The prescribed votes
of different active trials are distinct and do not
affect one another's named sites. The named sites
include newborns in a recipe once they appear.
Stop on any death of the circuit. Until then every
legal vote still has exactly rate one. This coupling
therefore preserves the original jump probabilities.

Consider alarms at the initial named sites and all
their initial neighbors, and also at both new sites
as they are added in each valid trial. Start these
last counters on birth. There are at most $k(M+3)$
counters. The single-site estimate applies at these
adapted starts in the **unconditioned** process.
The probability of any alarm is bounded by

$$
k(M+3)\rho_M/(1-\rho_M)=o(1).
$$

Before an alarm, while a trial is valid its named
sites have degree below $2M$. Their current neighbors
are among the monitored sites, since any other change
of adjacency disables that trial. All such neighbors
also have degree below $2M$. An erased neighbor would
change a named site's adjacency and disable the trial
at once. Thus at each of at most five named sites,
the rate of disturbing changes is bounded by $16M^2$
plus two votes to erase the site itself.

The probability no trial clock rings three times is
at most $\exp(-k\exp(-s)s^3/24)$, tending to zero
since $k/M^9\to\infty$. Condition **only** on the
trial clock schedules. If possible choose the first
clock scheduled to ring three times. Until death,
disabling, alarm or completion, disturbance of this
trial by residual votes has rate at most $100M^2$.
The residual proposal randomness is independent of
the schedules, and the bound holds for every state
up to this stop. Thus the conditional probability of
such disturbance before the stop is at most $100/M$.
If another trial kills the circuit earlier we have
already succeeded. The alarm bound above is used
after averaging over schedules. It need not hold
conditional on a fortunate schedule.

Adding the three failure bounds gives a bound
tending to zero on survival through even this short
window, uniformly over regular starts of large length.
Stop at the first regular state of length at least
$K$. Indefinite survival entails such a visit almost
surely for each $K$. Conditional on its finite history,
the same window argument applies. Let $K$ grow.
The proposed conclusion is **zero probability of
indefinite survival**. There are countably many finite
starts, so a countable union would give the same
conclusion for every such material circuit.

## Controls through five

[Exact controls](check_extinction.py) generate distinct
changes and try every compatible carrier. The hot/cold
test sweeps every nontrivial threshold above the current
site degree and one higher. On five sites it gave 7,200
queries, including 3,380 with positive hot gain rates and
900 with equal positive rates. The 222 eligible circuits
gave 4,140 vote checks and 1,800 oriented recipes. Also
tested interleaving a single unrelated change at each
stage. There were 360 allowed interleavings leaving a
live circuit. The protected triples all remained usable.

[Lean](../../verification/Universe/Alarm.lean) checks
the finite rational bounds on the exponential gain
given bounds on the exponentials, the cost of a
collection, the combination of the exterior charges
and both regions of adverse drift. For the rate
combination clear the positive denominator $4z$.
Freeze before six, all seven-site shapes, remote
hubs of degree up to 80 and the two fans.

## Reserved tests and an error in a fixture

The reserved six-site census passed 356,874 local
comparisons, including 181,770 with positive hot
growth votes and 47,880 with equal positive rates.
It also passed all exterior charges on 652,140
distinct changes from 21,120 eligible circuits. All
173,520 oriented three-vote recipes worked. At seven
the corresponding counts over 853 representatives
were 14,881 local checks, 75,697 changes and 12,722
recipes. These large censuses test the three-step
sequence itself. Interleaving one unrelated change
is checked separately through five and on fixtures.

The first reserved hub **failed an extra assertion**
that a positive rate tie would occur. Attach a star
to one rim site of a hexagon. The latter has degree
three, with two rim neighbors and the star center
of degree $d$. The center alone supplies $d-1$
growth votes there. The link to the center can be
subdivided in $d+1$ ways. Each leaf has the additional
fallback option. These comparisons are strict. The
first run stopped at degree eight and its concurrent
six-site run was interrupted. Retain this failure
and require strictness on the original family. Add
a fixture connecting the hub also to the two adjacent
rim sites, where the choices overlap.

Fresh complete replays passed. For the initial hub
degrees 8, 32 and 80 the plain construction never
tied, while the augmented version had 7, 31 and 79
positive ties across sites and thresholds. The plain
graphs retained 2,136, 35,832 and 227,640 permitted
single interleavings. The two fans on sixteen rim
sites passed 14,268. **High rates alone at a
low-degree site are possible.** The probability
bound controls repeated changes by charging the
disappearance of the dangerous links.

The checks support the graph counts. The exponential
estimate, regular visits and coupling above give the
extinction conclusion by argument. In particular,
independence of the residual votes *after conditioning
on success or on no alarm* is never assumed. The
trial schedule is exposed on its own. Alarms are
bounded separately under the full original law.

### Reproduction

Python 3.12.3 standard library for the graph checks,
optional matplotlib 3.11.2 for the diagram. Protocol
`e2d1913`, checks `8e7bf86` with the fixture adjustment
above. NAS `experiments/U-002a.11/validation/`.
Run from `experiments/u002`.

~~~sh
python3 check_extinction.py 6
python3 check_extinction.py held
python3 plot_chord.py chord.png
~~~

## Additional question on lifetime

Almost sure failure can coexist with an infinite
expected wait. Before evaluating constants, try to
show a **uniform finite mean** in calibrated
one-channel ticks, even starting from an arbitrary
large graph. Use $K=10^{300}$ for a deliberately
loose threshold and try an upper bound of $12K$.
Aim for a geometric tail in blocks of $24K$ ticks.
This will not give a practical lifetime prediction.
It would distinguish a uniform bound from finite
expectation for each isolated start.

Use the first-exit and return arguments jointly.
Reach $2K$ or stop, then look for a regular state
above $K$ before returning to $K$. At a regular
state require the short recipe to kill with probability
at least half. Renew if necessary. Check all
constants with rational inequalities before
accepting the stronger result.

### Checking the constants

The bound works. Its scale is useless for deciding
how many updates to simulate. Its purpose is to
exclude a divergent mean uniformly over all starts.

For $k\ge K$ one has $z\ge1000$ and $M\ge10^{12}$.
The bad fraction in a regular state is at most

$$
64(6/z^4+3/z^3+1/z)\le1/14 .
$$

This leaves at least $k/4$ good triples after
rounding. The alarm estimate applies since
$M^{-3}\le1/(1024M)$. From $\exp(t)\ge t$
applied at $t=5M/(128\cdot64)$,

$$
\exp(-5M/128)\le (2000/M)^{64}\le M^{-32}.
$$

Thus $\rho_M\le4M^{-31}\le1/2$. With at most
$k(M+3)\le2M^{26}$ monitors, the alarm term is at
most $16M^{-5}$. The magnitude of the negative
exponent in the clock failure probability is at
least $k/(72M^9)\ge z^{64}/(72\cdot2^9)>10$.
Even bounding that exponential by the reciprocal
of this magnitude, the sum with the alarm and
disturbance terms is below one half.

### Repeated opportunities

From any finite eligible state use the following
attempt with all estimates conditional on its start.

1. If below $2K$, run until reaching $2K$ or loss.
   The expected exposure is at most $(5/4)2K$ by
   the [first-exit calculation](circumference.md#first-exit).
   If already at or above that length, skip this step.
2. From there stop on loss, a regular state or
   reaching $K$. The irregular drift gives expected
   exposure at most the initial $U\le10001$.
   Count hitting $K$ as needing another attempt.
   Its probability is at most $f_{2K}/f_K\le ((K+3)/(2K-1))^5<1/2$
   by the [return result](circumference.md#returning-to-a-smaller-size).
3. If regular before dropping to $K$, allow one
   short recipe window, of duration below one.
   The chance of needing another attempt given
   this history is at most half.

Loss finishes the experiment at any stage. Future
jumps at a restart in the middle of a holding time
have the same law by exponential memorylessness.
Each attempt costs at most $3K$ in conditional mean
and the chance of needing the next is at most $3/4$.
Summing the geometric series gives expected total
exposure at most $12K$. This sum does not assume
a finite lifetime at the outset.

For each graph jump up to and including death, the
conditional expected holding time and the conditional
expected hit of any preselected unit channel are both
$1/Z$. The stopping index depends on graph changes.
By summing over finite prefixes and taking increasing
limits, expected **calibrated ticks** through loss
are also at most $12K$. From any history where the
track is live this same uniform bound applies again.
Markov's inequality, renewed at each block of $24K$
hits, gives for every integer $j\ge1$

$$
\Pr(N_{\rm loss}\ge j\cdot24K)\le 2^{-j}.
$$

This bounds survival **together with** many ticks.
It does not bound the number of global updates until
loss. [Lean checks](../../verification/Universe/Lifetime.lean)
the scalar estimates given the displayed component
bounds.
