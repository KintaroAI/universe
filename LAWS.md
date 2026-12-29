# Laws, evidence and limits

[Objective](README.md) · [Research plan](RESEARCH_PLAN.md) · [Research log](RESEARCH_LOG.md)

**So far we have proved properties of graph models. No physical law has
yet been recovered from the microscopic rules.** A proof about a graph
can rule out a mechanism even while the relation to physical space is open.

See the [verification index](verification/EVIDENCE.md) for the status
and assumptions of every law. [V-001](verification/pilot.md) checks
specific statements of L-001, L-018 and L-019 in Lean. Follow
each formal entry to see which steps are checked and which
are written arguments. The fitted observations have their own section.

## Exact results in the model

Let $N$ count vertices, $m$ count links, $d$ be the shortest-path distance
between two marked vertices and $p$ be the probability of a split in a
successful event. Links have unit length. Markers stay with the original
vertex on a split and follow the surviving vertex on a merge. Two markers
can coincide. These assumptions matter.

| ID | Statement | Domain and evidence |
| --- | --- | --- |
| L-001 | $\mathbb E[\Delta N]=2p-1$. | One split adds one vertex and one contraction removes one. Both events must be available. This is per event, with no physical clock. [Derivation](docs/derivations.md#does-producing-more-space-make-two-points-recede) |
| L-002 | Leaf attachment gives $\mathbb E[\Delta d]=-(1-p)d/m$. Uniform link insertion gives $(2p-1)d/m$. | Conditional on the current tree and marker pair. Both use uniform link contraction. [Path argument and pilot](experiments/u001/README.md#why-the-sign-changes) |
| L-003 | For insertion and contraction, the expected final distance divided by starting distance equals $m_f/m_i$ given the event sequence. | A tree, distinct initial markers, a fixed feasible schedule and uniform link choice at each event. Multiply the successive factors $(m\pm1)/m$. [Test](experiments/u001/README.md#results) |
| L-004 | A split adds $s$ independent cycles. A merge removes $k$. | Connected simple graphs with the [specified rewrites](experiments/u001/rewrites.md#protocol). Here $s$ counts shared neighbors and $k$ counts common neighbors of the two merging vertices. [Proof](experiments/u001/rewrites.md#proof-for-arbitrary-sizes) |
| L-005 | A split changes old distances by 0 or +1 hop. A merge changes them by 0 or −1. A split increases at least one old distance exactly when it transfers at least one neighbor exclusively to the new child. | Same rewrites as L-004. The existence claim considers **all** vertices just before the event. A sparse set of surviving observers may miss the change. [Proof and enumeration](experiments/u001/rewrites.md#result) |

## L-006 · Expected distance change with loops

For the four [uniform edge rules](experiments/u001/dynamics.md) on any
connected simple graph with distinct markers,
$m\,\mathbb E[\Delta d]=pS-(1-p)M$. Here $M$ counts all links used by
at least one shortest path. Only links used by **every** shortest path
can contribute to $S$. Each contributes one for transfer, zero for leaf
or share, and the probability that sharing fails to restore the distance
for the combined rule. Thus $0\le S\le d\le M$.

On a path the combined rule has $S=1$. The threshold for positive
initial drift rises with separation as $d/(d+1)$. Even a graph growing
rapidly in vertex count can contract at long distances. This is a
conditional one-event result. [Proof and exhaustive check](experiments/u001/drift.md)

## L-008 · Degree reinforcement from uniform edge choices

Under transfer with sharing, conditional on a split with uniform oriented
edge selection, an existing site's degree increases by one with probability
equal to its number of non-leaf neighbors divided by $2m$. Otherwise
it stays fixed. A merge depends also on neighbor degrees and triangles.
See the [general identities and proof](experiments/u001/degree.md).

In a finite connected simple graph with minimum degree two and **only
splits**, the expected degree of a fixed original site grows proportionally
to $t^{1/4}$ for large event counts $t$. The limiting expected fraction
of vertices of each fixed degree $k\ge3$ is
$1440/[k(k+1)(k+2)(k+3)(k+4)]$. The result concerns graph connectivity.
It does not imply a law of mass or the same exponent under mergers.

## L-009 · How long can an identified triangle last?

For a marked triangle with corner degrees $k_i$, fixed markers lose
the triangle at the next event with probability $3/m$. If a splitting
parent can be replaced by its child to preserve the triangle, the
probability falls to $(3-p\sum_i 1/(k_i-1))/m$. Both use uniform
oriented edge selection, transfer with sharing, and uniform edge
contraction. [Proof and enumeration](experiments/u002/triangles.md)
show why a tracking convention can create the appearance of greater
stability. This is a conditional one-event hazard.

## L-010 · Local sources and membership changes

At a split, count a birth at its parent. Attribute half a merger to
each old endpoint. For any region chosen before the event,
$\mathbb E[S]=(2p-1)u$, where $u$ is the expected fraction of the
selected edge's endpoints inside. This assumes uniform split orientation
and the same edge sampler for both event types. Thus at $p>1/2$, no
such region is a net sink in conditional expectation, even with a
common local slowdown. If the samplers differ, the mean becomes
$p u_s-(1-p)u_m$.

A ball's population change equals its signed source plus entries minus
departures measured by inherited membership. It can shrink during a
local birth. [Proof, example and enumeration](experiments/u003/balance.md)
distinguish site count from physical volume or gravitational attraction.

## L-011 · Local contact and split clocks

In a graph with $m>0$ links under uniform edge transfer with or
without sharing and uniform contraction, a preselected contact
disappears with probability $1/m$ per event. A site of degree $k$
is the splitting parent with probability $pk/(2m)$. A clock that
renews its watched contact can have equal expected rates across
sites where raw split counts differ sharply. [Proof and measurements](experiments/u005/contact.md)
also show substantial noise at the scale of an individual observer.

## L-013 · First-tick expansion on trees

On the insertion and contraction tree, mark a pair at distance $d_0>0$
and watch $k$ distinct contacts outside its path. For $\alpha=2p-1\ge0$
the conditional mean distance change per mean contact tick is exactly
$\alpha d$. At the first disappearance among the $k$ contacts,
$\mathbb E[D]=k d_0/(k-\alpha)$ when $k>\alpha$. The positive integer
moment of order $r$ exists exactly when $k>r\alpha$. At 95% splitting
a single clock gives ten times the initial distance in expectation
and infinite variance. At pure splitting the mean diverges. This is
a [tree theorem](experiments/u005/first_tick.md), with no assertion
about those moments in graphs with loops.

## L-014 · Instantaneous expansion per mean contact tick

Sum L-006 over old pairs, keeping later coincidences, and divide
by L-011 and their total distance $D>0$. For the uniform transfer
and sharing rule, the ratio of conditional expected increments is

$$
\frac{\mathbb E[\Delta D\mid G]}{D\,\mathbb E[\Delta C\mid G]}
= h(G,p)=\frac{p\sum S-(1-p)\sum M}{D}.
$$

This is a ratio of means. The [finite approximation](experiments/u005/forecast.md#growth-from-shortest-paths)
$\exp(h\Delta C)$ assumes slow change of the graph statistics.
It passed a mean error test over single intervals at 80% and 95%
but missed the direction in 39 of 128 initial confirmation intervals
at 80%. Even at 95% a fitted constant gave smaller individual errors.
Changing [how clocks are pooled](experiments/u005/forecast.md#one-observer-versus-many)
also changed the observed growth. After a [probability switch](experiments/u005/switch.md#how-a-direction-failed)
the initial rate could predict even the wrong mean direction at
two ticks. The finite response slope missed one precision target.

## L-015 · Eventual delivery on an evolving tree

Add a passive bit copied across the chosen edge and to any new child.
For uniform subdivision and contraction starting on a finite tree,
adjacent targets eventually receive the message with probability one.
Beyond one hop they do so almost surely exactly for $p\le1/2$. For
$p>1/2$ there is a positive chance they never receive it. At four
hops and 95% splitting, the [exact probability of eventual delivery](experiments/u005/signal.md#eventual-delivery)
is 0.11801. At pure splitting from $d\ge1$ it is
$1-e^{-1}\sum_{j=0}^{d-2}1/j!$. Memory and copying are additional
assumptions. The result concerns message reach, with no physical
light speed inferred.

## L-016 · Delivery on graphs with multiple paths

For the same relay and either transfer rule, let $d$ be the
minimum distance to the target from any carrier. Count all
shortest routes from the set. Their $B$ distinct first edges
give a one-step advance on a split. Use the union size $M$ and
the L-006 weight $S_i$ on common links excluding first edges.
Then $m\Pr(+1)=p S_i$ and $m\Pr(-1)=p B+(1-p)M$. Relative to
the tree there are fewer or equal ways to retreat and at least
as many ways to advance in these units.

The [resulting lower bound](experiments/u005/relay.md#distance-law-and-delivery-bound)
on eventual delivery is L-015 at the same $d$. For $p\le1/2$
delivery is therefore certain. At 95% a shared neighbor let
36.95% of four-hop messages arrive from the initial binary tree
within three units of exposure, versus 11.80% **ever** under
transfer alone. Whether delivery is certain at 95% with sharing
remains open.

## L-017 · Moving a contact clock cannot change its mean rate

Any two observers who choose one contact before each uniform
link draw have the same expected count at any common stop of
finite expected exposure. Each must count a tick exactly on
selection of that link. They may relocate based on past events.
When the two links and a return channel are always distinct and
sampling continues, readings at first return have joint probability
$\binom{i+j}{i}3^{-(i+j+1)}$ under the tested updates. The
[proof and moving exchange](experiments/u005/race.md) include
an example where conditioning on realized motion produces an
apparent difference. This clock cannot supply a systematic
rate shift in the comparison as specified.

## L-018 · Which contractions undo a split?

For transfer with sharing on three or more sites, a child can be
absorbed into a neighbor and recreated exactly if it has a single
exclusive neighbor and either one common neighbor or a leaf as
the survivor with no common neighbors. At two sites the boundary
action permits either orientation. [Proof and exhaustive check](experiments/u001/inverse.md).
Even a graph grown by splits from one site can [get stuck after
a different valid reduction](experiments/u001/reduction.md).
The smallest example has five vertices.

## L-019 · Unbiased proposals with a biased acceptance rate

On a connected simple graph with at least three sites, at most
two thirds of oriented proposals to undo a split satisfy L-018.
A triangular prism attains the bound. With one uniform oriented
edge per attempt, a fair coin and no redraw of invalid proposals,
the expected gain is **at least one sixth of a site per attempt**.
The [bound and small-size exceptions](experiments/u001/bias.md)
depend on the scheduler. No distance or dimension conclusion follows.

## L-020 · Population from one site under fair proposals

**Derived and machine checked.** Start on one site. Allow it to
split and count each empty or rejected merger as one attempt.
With the [L-019 rule](experiments/u001/bias.md) and ideal fair
draws, the unstopped population satisfies
$\mathbb E[N_t]\ge 1+t/6$. For a target $h$ the probability of
ending below it after $8h$ attempts is at most $(118/119)^h$.
At $h=65{,}536$ it is at most $10^{-240}$. Missing the target
implies ending below it. With unrestricted fair contractions,
arrival instead has probability at most $8/(h-1)$ for $h>1$.
[Proof and scope](verification/population.md). Counts alone
imply no motion of old markers.

## L-021 · Shortest paths and contact loss with rejected mergers

**Derived.** For a fixed pair on the fair inverse graph let $U$
contain all links used by at least one shortest route, $C$ the
links used by every such route, $a_e$ half the number of legal
orientations for contracting $e$, and $A_X=\sum_{e\in X}a_e$.
Using the split part $S$ of [the path calculation](experiments/u001/drift.md),

$$
2m\,\mathbb E[\Delta d]=(S-A_C)-A_{U\setminus C},\quad
S-A_C\ge 0,\qquad
2m\,\Pr(\text{contact }e\text{ expires})=1+a_e.
$$

Negative drift requires an eligible contraction on an optional
shortest-route link. The [derivation and exhaustive checks](experiments/u001/inverse_drift.md)
include a reachable 127-site state where the expected sum over
8,001 distances falls as the expected population rises. A clock
that records contact loss can tick twice as fast as another at
the same center. L-017 still applies to counting all selections,
including rejected ones. All formulas are per attempt for $m>0$.

## L-023 · A local production floor and contact-rate ceiling

**Derived with machine-checked bounds.** On at least three sites
under fair inverse proposals, let $J_v$ credit births to parent
$v$ and charge half each incident contraction. Let $T_v$ detect
loss of a **fresh uniform** incident contact. At degree $k>0$,

$$
\mathbb E[J_v]\ge k/(12m),\qquad
\mathbb E[T_v]+\tfrac{2}{k}\mathbb E[J_v]=1/m,\qquad
\mathbb E[T_v]\le 5/(6m).
$$

Every prospectively selected region has nonnegative expected
source. The [proof](experiments/u003/local.md) is sharp on a
prism and fails at the pair boundary. An individual preselected
contact can be faster than this fresh-neighbor average.

## L-024 · A local transfer clock

On the fair inverse graph a selected watch can distinguish
coalescence from two surviving sites losing contact. Counting
only the latter gives conditional rate $1/(2m)$ for every
predictable watch. Two such clocks have equal expected readings
at any common bounded stop while contacts are available. Among
fixed additive scores of the two kinds of loss, independence of
the choice of contact requires zero weight for coalescence.
[Derivation and simultaneous tests](experiments/u005/transfer_clock.md).
Individual readings are noisy.

## L-026 · A delivery bound and a zero-reading echo

On a fair inverse graph let $d>0$ be the nearest carrier
distance. With first-link count $B$ and internal split weight
$S_i$ from [the relay](experiments/u005/relay.md), the rates of
increasing and decreasing $d$ are $S_i/(2m)$ and $(B+A_U)/(2m)$.
The [proof and construction](experiments/u005/fair_echo.md#two-analytic-results)
give eventual receipt probability at least
$1-e^{-1}\sum_{j=0}^{d-2}1/j!$. A distinct echo from arbitrary
initial distance can return before the sender's first transfer
tick. This single-contact clock cannot provide a strict hop
limit per tick. Causal event counts are different.

## L-027 · A closed walk that cannot balance

In the original fair inverse rule, a reachable four-step cycle
through graphs of four to six sites has probability $1/6144$
and its reverse $5/36864$. Their ratio of $6/5$ precludes
positive detailed-balance weights on the unmarked singleton
component. [Two enumerations](experiments/u001/balance.md#a-six-site-obstruction)
supply the probabilities. Lean checks the contradiction given
those probabilities.

## L-028 · Growth under two ways of pairing moves

On at least three sites, requiring a proposed reverse to
match the choice of shared neighbor gives expected gain at
least $1/4$ per proposal. Sampling uniformly among all
complete legal choices gives at least $1/3$ per move. Both
bounds are sharp on a path of three. Without a population
ceiling these minima also bound mean cumulative gain from
one site after multiplication by the number of steps.
[Derivation and formal scope](experiments/u001/balance.md#growth-without-a-preferred-direction-on-a-move).

## L-029 · Reversible weights for unmarked shapes

The matched-neighbor and uniform legal samplers balance all
transitions with weights $\max(1,2m)/|\operatorname{Aut}G|$
and $Z/|\operatorname{Aut}G|$ respectively, where $Z$ counts
complete legal moves. The [move bijection](experiments/u001/balance.md#why-the-two-alternatives-balance)
counts the different ways of labeling a shape. Both measures
normalize at finite ceilings with outward choices held as
self transitions. Their masses diverge on the unbounded
singleton component. They describe shapes without observers.

## L-030 · A source bound in units of observable events

For any site on at least four sites the number of legal
directions that remove it is at most its degree minus one.
With births credited to their parents and losses charged in
full to the removed site, all three inverse samplers give
$\mathbb E[J_v^{\rm id}]\ge\mathbb E[X]/2$. Here $X$ counts
a transfer of a nominated contact. For uniform legal moves
it must also match a nominated sharing choice. The three-site
path center has zero mean source. [Proof and checks](experiments/u003/lineage.md).

## L-031 · Expected transfer ticks to a population threshold

For the [three instruments](experiments/u003/lineage.md)
let $u_1=0$, $u_2=u_3=1$ and $3u_n-2u_{n-1}=2/n$ above three.
Then $F(n)=\sum_{i<n}u_i$ bounds mean ticks to first reach
$h>n$ by $F(h)-F(n)$. The upper bound per quadrupling tends
to $2\log4$. It constrains a mean at population crossings.
Individual waits and marker distances remain unconstrained.

## L-033 · A split floor from mean degree

For ordinary [complete legal choices](experiments/u001/branch_bias.md)
on $n\ge3$ sites with $m$ links, $B$ splits and $C$ directed
inverses satisfy $B+28(2n-m)\ge10C$. Uniform legal choices
therefore split with probability at least $10/11$ at mean
degree four or above. A 20-site example attains the bound.
The numerical fraction near 95.17% needs more information.

## L-035 · A ceiling on triangle replacement

On $n\ge4$ sites under uniform legal moves, each corner
of a [switching triangle](experiments/u002/inverse_turnover.md)
switches at the rate of one branch clock. Loss occurs at least
twice that fast. The chance all three roles switch before loss
or a return to three sites is at most $1/10$. Allowing returns
adds at most $2^{3-n}$. Full turnover also requires the old
IDs to leave the triangle.

## L-036 · All finite connected shapes communicate

Under [the reversible move relation](experiments/u001/reachability.md)
every connected simple graph on $n\ge3$ sites has a path
from one site using at most $n+4$ simultaneous sites. A
two-step slide can relocate one end of any link along an
adjacent link if the destination link is absent. Temporary
growth also allows changing the link count. The path need
not be likely. An exactly conserved function of the present
unmarked shape alone must be constant on this state space.

## L-037 · Sharpness of the four spare sites

A complete graph on $n\ge3$ sites cannot be reached from
one site at a ceiling of $n+3$. To reduce the deficit
$2s-m$ sufficiently, a reverse fallback must remove a
two-link tail. [Such a tail](experiments/u001/reachability.md#why-four-spare-sites-are-necessary)
cannot first appear at the necessary density and peak size.
Together with L-036 this fixes the least peak for complete
targets at $n+4$.

## L-038 · Conserved count with mandatory sharing

[Under ordinary moves](experiments/u005/charge.md) the exact
component label is $D=2n-m$. Every invariant of present
unmarked shape is a function of it. The local signed count
$4-k_v$ sums to $2D$. A split sends one unit from the
shared neighbor to the child and its inverse sends it back.
A fallback or singleton split introduces two units.

## L-039 · Uniqueness of an additive charge

Among symmetric degree-dependent link sums plus triangle
and bridge counts, [the only conserved direction](experiments/u005/charge.md#why-this-local-expression)
for ordinary moves is proportional to $\sum_v(4-k_v)$.
This includes all site sums depending only on degree.
Restoring the leaf fallback removes that last direction.
This is a signed count in the model.

## L-041 · Optimal capacity of a static link field

For a [neutral graph](experiments/u005/flux.md) with charge
$4-k$, the minimum maximum absolute link flux equals the
largest absolute enclosed charge per boundary link over all
nontrivial cuts. Unit capacity is equivalent to orienting
exactly two links out of each site. Every ordinary split
preserves that possibility. A single inverse can raise the
required capacity from one to three. No finite bound covers
all shapes, even without leaves.

## L-042 · A field with predictive content

[Under the orientation rule](experiments/u005/orientation.md)
an ordinary split extends the arrows uniquely when unchanged
links keep their orientation. A legal inverse also requires
an arrow from the site to be removed to the shared neighbor.
Two reachable assignments on the same seven-site shape admit
four and one inverses respectively. Next split probabilities
differ even though all underlying degrees and links agree.

## L-043 · Mutual paths on a frozen directed graph

When every site has two outgoing arrows, [a split](experiments/u005/arrow_paths.md)
preserves strong connectivity by routing through the new site.
From the regular five-site seed, two splits and a legal
inverse suffice to create an unreachable site. Peak size
seven is necessary. In two mixed cohorts about 1.3% of pairs
at a million sites lacked a path in at least one direction.
This is a statement about fixed snapshots.

## L-044 · Waiting for the first incoming arrow

A [site with no incoming arrow](experiments/u005/arrow_wait.md)
cannot be removed until it gains one. Conditional on a
neighbor of degree $k$ splitting under uniform directed
moves, the chance of first entry is $1/k$. The probability
of reaching exposure $a$ while still waiting is at most
$\exp(-a)$. A first arrow alone cannot ensure a reply.

## L-045 · An undirected change with one or two names

After grouping [identical labeled outcomes](experiments/u001/distinct_moves.md),
an ordinary birth subdivides a link and attaches the new site
to one additional neighbor of either end. For $n\ge3$, if
$T$ counts triangles and $P$ counts degree-three sites whose
neighbors span a two-link path, then $B'=B-3T$ and
$C'=C-P-\mathbf1_{\text{three-site path}}$. Every such
change has exactly one reverse when the removed identity
is restored. On unmarked shapes the detailed-balance mass
is $(B'+C')/|\operatorname{Aut}G|$. The singleton and pair
have $(B',C')=(1,0)$ and $(1,2)$ respectively.

## L-046 · Sharp birth bounds for distinct changes

For [distinct sampling](verification/distinct.md) on a
connected graph of at least three sites,
$2B'\ge5C'$. The triangular prism attains the resulting
$5/7$ birth probability. If $C'>0$, the stronger inequality
$74B'+1072(2n-m)\ge453C'$ holds. At mean degree at least
four the birth probability is therefore at least $453/527$,
including when $C'=0$. A connected graph with 138 sites
attains equality. The earlier $10/11$ bound fails already
on a ten-site graph at mean degree four.

## L-047 · Population growth through a shrinking pair

On the pair distinct moves have negative expected gain.
Nevertheless, [from one site](verification/two_steps.md)
the unstopped mean after $t$ changes is at least $1+t/3$.
Equality holds at two changes. In the ideal random process
the probability of missing $h$ through $8h$ changes is at most
$(3/4)^h$. The proof uses the odd counts at even times.

## L-049 · A clock can count a particular outcome

Nominating one possible third neighbor of a watched
link, including the blank option, gives one observable
transfer with conditional probability $1/Z'$ on any
nonsingleton. $Z'$ counts distinct changes. Crediting
each visible transfer by the inverse number of possible
outcomes on the link has the same mean and no larger
second moment. No single positive-rate transfer score
works on all contacts under both sampling rules. A
[second nomination](experiments/u005/distinct_contact.md)
also permits a compatible route for one record if its
carrier disappears.

## L-050 · Site production needs no parent tie rule

At three or more sites, degree $k$ and incident triangle
count $T$ give $k\max(1,k-1)-2T$ distinct births with
that site as the only possible parent. This is at least
twice its erasure count. Splitting ambiguous credit equally
also gives a surplus of at least one before normalization.
A [harmonic bound](experiments/u005/distinct_contact.md#upper-bound-to-a-size-crossing)
on mean one-channel ticks per population quadrupling
approaches $\log 4$.

## L-051 · An observer can distinguish the sampling rules

At a center with three neighbors and only one link among
them, watch for a replacement at either end of that link.
Require a departing neighbor of degree at least four.
When its replacement joins exactly one of the other neighbors,
the common choice wins with probability $2/3$ under complete
moves and $1/2$ under distinct changes. This holds even for
the first qualifying response under [prospective
censoring](experiments/u005/local_odds.md). The detector
requires neither a parent label nor elapsed time.

## L-052 · A bound for every descendant of a triangle

Under distinct changes follow [both daughters and all
compatible erasures](experiments/u002/descendants.md)
of one triangle. Stop on visiting three sites. The chance
of a live family at $j$ one-channel ticks is at most
$1.1(7/9)^j$. Reaching generation $g$ has probability at
most $1.1(21/23)^g$. For an unstopped family add at most
$(2/5)^{n-3}$ from initial size $n\ge4$. Each bound covers
the joint event of reaching the threshold and being alive
there. The weight reduction and finite probability budget
are checked in Lean given the local counts.

## L-053 · Continually renewed clocks tick without end

With either complete or distinct sampling and any fixed
finite start, the [weighted degree estimate](experiments/u005/unbounded.md)
gives $\mathbb E Z_t=O((t+1)\log(t+2))$ for total votes
$Z_t$ after $t$ changes. A watch with conditional credit
$1/Z_t$ above one site and bounded increments in $[0,1]$
ticks without bound almost surely. This includes fractional
credit. Lean checks the harmonic and finite waiting
inequalities. Passage to infinite observation is a written
argument.

## L-054 · Agreement of calibrated watches at long times

For either of the two rules in L-053, any two specified
watches with the same stated conditional calibration satisfy
$X_t/Y_t\to1$ almost surely. Their motions, renewals and
ticks can be dependent. This [relative agreement](experiments/u005/unbounded.md#do-two-observers-eventually-agree)
uses comparison at common changes. It leaves open the
absolute error, communication and physical meaning of time.

## L-055 · Every triangle family ends

With distinct changes each triangle [eventually loses
all its descendants](experiments/u005/unbounded.md#consequence-for-a-family-of-triangles)
almost surely, including both possible daughters and every
compatible carrier of an erased corner. Visits to three
sites are allowed. This excludes permanent persistence
by that substitution rule, with no bound here on mean
lifetime in changes. It does not exclude other structures.

## L-056 · A local choice conserves a count of faces

Requiring all common neighbors of a subdivided edge to be
its designated third site, in both directions, is exactly
conservation of $J=T-m+n-1$ for triangle count $T$.
[Graphs with no induced long cycles or four-cliques](experiments/u002/face_rule.md)
stay in that class. The singleton and a bare triangle
both have $J=0$ yet cannot reach each other. Some inputs
outside this class, including a four-clique, are stuck.

## L-057 · High populations without a uniform positive drift

With the restriction in L-056, every active start below
$h$ reaches $h$ in at most $h^2-V(n)$ changes in expectation,
where $V(1)=3$ and $V(n)=n^2$ otherwise. At least three
sites give nonnegative expected net production per site
with symmetric credit. In the [closed class](experiments/u002/face_rule.md#a-closed-class)
the population escapes every fixed size almost surely.
Open fans have arbitrarily small positive count drift.
The finite budget and drift inequalities are checked in
Lean given the census bounds.

## L-058 · Survival can be guaranteed while replacement is impossible

[Triangulated polygons and wheels](experiments/u002/face_rule.md#two-protected-controls)
preserve at least one descendant per marked face under
the local restriction. A wheel keeps its original hub
in every triangle forever. Its rim executes a symmetric
walk above length four with forced reflection there.

## L-061 · Quadratic growth in a local clock on a prepared strip

The [triangle preparation](experiments/u002/strip.md)
stays a chain of triangular faces described by a binary
word. Count a nominated boundary subdivision as one tick.
Starting at a bare triangle, at first reading $j$ the
expected population lies between $3+j+j^2/5$ and
$3+4j+j^2$. This allows arbitrary prospective choices of
the link. Lean checks the budgets on finite experiments.
Closure, interpretation of votes and the integrable
passage to a tick time are written arguments.

## L-062 · Protected edges and disjoint watches

In the closed class in L-056 every site above one has
an [available outcome](experiments/u005/face_clock.md)
giving a single vote. Continual renewal gives unbounded
readings and relative agreement almost surely. Any two
binary watches with equal conditional rates, disjoint
ticks and guaranteed eventual hits give a negative
binomial reading on the second at the first's tick $j$.
Its mean is $j$ and variance $2j$. Coincident watches
violate the variance prediction.

## L-063 · Linear mean diameter in boundary ticks

The [two end sites](experiments/u001/strip_geometry.md)
realize the strip diameter. From a bare triangle the
expected diameter at tick $j$ is between $1+j/5$ and
$3+2j$ hops. Doubling the observed reading from 64 to 128
roughly doubled mean diameter and quadrupled mean size
in both cohorts. Uniform pairs were closer. This does
not determine the dimension of a metric ball.

## L-064 · Disturbance can outlive local repair

In the protected model, the [binary cycle rank after
filling triangles](experiments/u002/scar.md) is invariant.
On the closed class from one it is zero. External
subdivision of an edge in $c$ triangles without sharing
raises it by $c$. The old records can still form a
triangle elsewhere. A four-change example from a
damaged triangle does so with seven sites at peak.

## L-066 · Transport of binary sums on closed walks

For [sums of bits modulo two](experiments/u002/holes.md)
that vanish on triangles, old assignments up to equality
on all closed walks inject under any split. An erasure
requires only testing the equations through the restored
link. Parent ties have the same action on classes.
Restricting the surviving classes to loops on new sites
measures their detectable rank without any original site.

## L-068 · Shortest detection length limits future loss

If the shortest walk detecting any surviving old distinction
has length $L$, at least $L-3$ erasures are required before
the first further rank loss, including that loss. This
follows by [lifting a four-link test](experiments/u002/loop_scale.md).
In two cohorts of 128 worlds a multiplier near 1.486
predicted the length needed to see half the rank in the
last measured quadrupling within the 10% screen.

## L-069 · Old neighboring sites can remain permanently close

In a [prepared strip](experiments/u001/strip_core.md),
a consecutive hub interval with $l,r$ other runs to its
sides has probability at most $(3/5)^l+(3/5)^r$ of ever
reaching either end. Almost surely arbitrarily long
permanent chains arise. Their old distances are bounded
by the number of steps along the chain. Lean checks the
end weights and finite hitting budget.

## L-070 · Local degree can fluctuate on the scale of its mean

For an internal run initially of length one, keep its
interior vote counts in an auxiliary process. At boundary
tick $j$ the length has [mean $1+j$ and variance $j^2+3j$](experiments/u001/strip_core.md#a-local-distribution-without-an-extra-physical-time).
Event probabilities in the strip can differ by at most
the exposure bound before a buffer is lost. The hub
degree is the run length plus three.

## L-071 · A bound on crossing aged gaps in a growing strip

With one independent unit wait per vote, a gap between
hubs on the same side can contain intermediate sites.
A single signal entering after a delay has to cross
the enlarged gap. The chance of crossing $g$ successive
gaps by auxiliary time $u$ is at most
$(1+u)(5/6)^g$ in the permanent-hub comparison.
[Checked inequalities](verification/Universe/Relay.lean)
support the [written proof](experiments/u005/strip_relay.md).
Only apply the bound jointly with no exposure to an end.

## L-072 · Permanent neighbors can fail to communicate

Prepare a sender with at least 240 runs to either side
and a receiver at the very next hub. With probability
above 99.9% they stay adjacent forever without receipt
under the selected-edge relay. With broadcast to every
participant, continued protection and silence jointly
have probability at most $3^{-j}$ by $j$ separate ticks.
The [two instruments](experiments/u005/strip_relay.md)
change no votes. Neither follows from adjacency alone.

## L-076 · The shortest observable loop depends on the source

In a signed graph let $d_v$ be distance from the source
and $p_v$ the parity of a shortest path to $v$. The
minimum odd return length equals the least $d_u+1+d_v$
over links $uv$ where the sum $p_u+a_{uv}+p_v$ is odd.
An empty minimum gives infinity. [The proof](verification/Universe/Return.lean)
checks every finite threshold. [A square with a tail](experiments/u005/return_length.md)
shows why limiting the search to simple cycles through
the source can fail.

## L-077 · A causal cost bound with moving sites

On a returning path with parity opposite the carried
record let $B$ count transmissions at births, $D$ all
erasures up to receipt and $X$ the specified two-link
broadcasts during erasure. For selected links
$L_h\le B+2D$. For broadcast $L_h\le 2B+2D+X$.
[Sharp examples](experiments/u005/return_bound.md)
include long initial walks made short by erasures
far from the observer. No deterministic speed in
a nominated clock follows.

## L-079 · A shortest odd return can be counted from its middle

In a fixed graph with a nonzero sign class, split
at the middle site or middle link. Both halves follow
ordinary shortest paths. Pair their parity counts
at the first depth with an odd closed walk. Removing
matching first and last links gives an exact recurrence
for counts. The sites minimizing return length form
the union of the shortest odd simple cycles. Distance
to this set gives an upper bound that can be strict.
[Derivation and controls](experiments/u005/observer_map.md#middle-of-a-shortest-return).

## L-081 · Recognition at one site

A sign supported on links at one site is even on
triangles exactly when constant within each connected
part of its neighborhood. Such a sign can have a
nonzero closed sum exactly when two different parts
connect after removing the site. [Lean](verification/Universe/Parts.lean)
checks validity, the vertex potential and existence
of a distinguishing pair. [Interpretation](experiments/u002/parts.md#one-site).

## L-082 · Density needed to escape every part test

Splitting each site into its neighborhood parts
retains exactly the unfilled dimension missed by all
the tests together. Any positive missed dimension
requires a subgraph with at least twice as many
links as sites. From one this is impossible under
splits with sharing and up to two legal erasures.
[Rank and density proof](experiments/u002/parts.md#what-pooling-misses).

## L-084 · Perimeter charges and a price for return

For the [tracked circuit](experiments/u002/circumference.md)
the finite arithmetic of the proposed vote bounds
implies at least four fifths of a unit of gain summed
over votes before exit. Given the run and loss
inequalities, the proposed decreasing price has
nonpositive drift. Lean checks those implications,
the price recurrence, finite spending and the
comparison of two prices. The move counts, their
scope and limiting arguments remain separate.

## L-085 · A surviving individual perimeter leaves every bounded interval

Follow one chordless circuit without a common hub by
the specified insertions, triangle replacements and
contractions. Under uniform distinct changes, almost
surely the track ends or its length tends to infinity.
The chance of returning from $k$ links to four before
loss is bounded by a function of order $k^{-5}$.
From 16 links it is at most 1.104%. The
[return bound](experiments/u002/circumference.md#consequences)
is optimal among universal nonnegative decreasing
supermartingale prices using only length and zero at
loss. Perimeter does not bound diameter from below
when outside shortcuts exist.

## L-087 · Charges for changes near large degrees

The [local change calculation](experiments/u002/extinction.md)
has two finite parts. The rates of the hot events
bound the gain in exponential score. A closed
collection of alarmed sites costs at least three
quarters of its total number of changes. Outside
the specified region the exterior-incidence
inequalities imply negative drift. Lean verifies
the rational estimates given the local counts and
scalar bounds.

## L-088 · Short-exposure stability near arbitrarily high degrees

Give each distinct change rate one as an auxiliary
embedding of the graph chain. For $M\ge1024$ integer
and a site initially of degree at most $M/64$, let
$\rho=4M\exp(-5M/128)$. The probability of $M$
neighbor-list changes while it survives within
exposure $1/(1024M)$ is at most $\rho/(1-\rho)$.
This is uniform in the surrounding graph, even
though the instantaneous rate is unbounded.
[Counter proof](experiments/u002/extinction.md#a-uniform-bound-on-changes-around-one-site).

## L-089 · Each material circuit eventually fails

From every finite eligible start, the specified
individual rim ends almost surely, **even at
unbounded permitted length**. Three consecutive
corners can force a chord. Alarm bounds and a
second drift estimate ensure enough opportunities.
[Argument and controls](experiments/u002/extinction.md).
This concerns one rule for following material links.
A different representative of an old loop can survive
the failure.

## L-090 · Uniform lifetime in nominated ticks

For any starting circuit the expected ticks of
a renewed one-channel watch through its loss are
bounded uniformly over initial graphs. With
$K=10^{300}$ an explicit bound is $12K$, with tail
at most $2^{-j}$ at $24jK$ hits. This deliberately
loose result concerns finiteness. [Derivation and
constants](experiments/u002/extinction.md#repeated-opportunities).

## L-091 · Finite constants for uniform trial renewal

Lean checks the [rational bounds](verification/Universe/Lifetime.lean)
for packing good triples, the probability budget,
the return ratio, conditional repetition and
the cost of a finite number of attempts given the
stated inequalities. This audits the scalar part of
the lifetime argument.

## L-092 · A fan of shortcuts preserves the total response of an old loop

After erasure the chords of one tracked rim share
a site. Divide there and discard triangles and
pieces filled by a hub. The total closed sum across
all retained pieces agrees modulo two with the old
response on **every** consistently transported sign.
Total excess, length minus two per piece, cannot grow
in an erasure. Seven sites already permit a change
where neither of two daughters alone works for all
old assignments. [Construction and checks](experiments/u002/fan_repair.md).

## L-093 · In pure growth every old distinction requires longer walks

With uniform distinct births only, the minimum odd
length tends to infinity almost surely for any
initial nonzero assignment, even allowing fresh
choices of circuit. At equal length new minima
inject into old ones, and the number at that length
has strictly negative drift once the graph is larger.
[Proof](experiments/u002/fan_repair.md#growth-alone).

## L-094 · Minimum length alone cannot price return under erasures

Several shortest branches can share a marked link.
At every length from five up there is a state with
positive chance of shortening and no chance of
lengthening or losing that sign on the next vote.
No strictly decreasing function of this minimum
alone gives a universal supermartingale.
[Single-link example](experiments/u002/fan_repair.md#corrected-minimum-forecast).

## L-095 · Incidence counts to an expected exit time

The [Lean development](verification/Universe/Footprint.lean)
combines charges at sites in a union of circuits
and its boundary. Given the input counts, erasures
in range number at most twice the births that
insert somewhere. It verifies the base-three
score and a finite stopped expectation bound.

## L-096 · Shortcut repairs cannot permanently confine membership

For a nonempty moving family on at most $K$ distinct
sites, the expected nominated ticks to loss or use
of more than $K$ sites are below $3^{K-3}$. This
allows discarding any affected daughters at erasure,
including choosing one that retains a single known
sign. Every indefinite survivor reaches unbounded
peaks of simultaneous membership almost surely.
The liminf of peak size divided by $\log_3 j$ at
tick $j$ is at least one. [Proof and scope](experiments/u002/family_size.md).

## L-098 · A price for losing some of many equally short circuits

[Lean](verification/Universe/Reselect.lean)
checks the relative gain from reducing the count
of shortest witnesses, including the case of
a length increase. It combines the summed gains
and possible loss count into the score bound.

## L-099 · Arbitrary reselection still requires growth in length or reach

Consider any transported nonzero sign. Let
$g$ be the minimum detecting length and $h$ the
number of sites on detecting circuits of length
at most $g+1$. Even with erasures, on indefinite
survival $h$ almost surely reaches unbounded
peaks. The expected nominated ticks to loss or
$h>M$ are finite from every start. Either $g$
is unbounded or arbitrarily many sites are within
one link of optimal cost at once. [Proof and
counterexamples](experiments/u002/reselect.md).

## L-100 · Reading inside a ball and using only marked endpoints

A ball around $x$ of radius $r$ contains an odd
closed walk exactly if there is an odd return to
$x$ of length at most $2r+1$. Every odd return
splits at a marked edge into two even walks from
its endpoints to the observer. The converse holds
with the same total length, so searches from
the marked endpoints suffice. [Lean proof](verification/Universe/Ball.lean).

## L-101 · The smallest region revealing any old distinction

Let $g$ be the shortest walk reading odd on
any of a fixed list of transported assignments,
including all surviving old assignments. Minimum
possible ball radius and minimum possible diameter
of any reading set both equal $\lfloor g/2\rfloor$.
Shortest circuits preserve all polygon distances.
L-099 also holds with this pooled measurement.
Almost surely on indefinite survival, if a reading
always exists somewhere within a fixed radius,
then arbitrarily many sites can read simultaneously
with one extra layer. This is static access.
[Argument and tests](experiments/u002/ball.md).

## L-102 · An admitted repair has more votes and can have lower probability

After lengthening an uncovered marked link on
a square, sharing a third site off every shortest
circuit adds at least one distinct first-step
repair. Every repairing inverse in the external
subdivision remains a repair. Yet in a seven-site
example, before injury, the normalized probabilities
go from $6/39$ to $7/47$. The sign cannot fail
before the first return to four. [Proof and
examples](experiments/u002/stretch.md).

## L-105 · A bound for changing the set of shortest readings

[Lean](verification/Universe/Weights.lean) checks
the insertion weight, relative gain, charge for
changed lists, final finite budget inequality
and balance of short index steps in the strip.

## L-106 · Rate changes that cannot sustain compact turnover

If each birth weighs at least the reciprocal
degree of each possible parent, with bounded
weights on slides and erasures, bounded $h$ on
indefinite survival forces the list of shortest
reading circuits to stop changing almost surely.
With unit birth weights, or the stated reciprocal
upper bound, $h$ itself has unbounded peaks
on survival even with arbitrary suppression
of erasures. [Proof and weight tests](experiments/u002/weights.md).

## L-107 · A prepared square with repeated replacement of every corner

In [a growing strip](experiments/u002/weights.md#a-compact-moving-square-when-some-births-are-forbidden)
a degree and triangle test chooses a unique slide.
The shortest reading remains one square, all
four sites change every four moves, and exactly
eight sites are within one link of optimum length.
A leaf at the active end stalls the rule. The
preparation and the prohibition of competing
changes are essential qualifications.

## L-108 · An advancing square only needs a local starting configuration

A degree-three tip with one triangle and a
suitable common neighbor has an admitted birth
that recreates the required roles. Following
the specified successors replaces all four
corners in four changes while preserving the
closed response. A competing choice can disable
another tuple on just five sites. [Local proof](experiments/u002/continuation.md).

## Replicated observations in finite graphs

**L-007 · Dependence on initial separation.** At $2^{20}$ sites under
transfer with sharing, a fitted mean distance $a d+b$ predicts held-out
bins better than a single proportion. In [two seed geometries and two
probabilities](experiments/u001/offset.md#confirmation-results), the
largest relative error on a confirmation bin mean was 5.93%. Each
initial graph and split probability needs its own two coefficients.
Only the first-step version has a derivation. At 95%, a common late
multiplier of 1.29 predicted the change in bin means from $2^{18}$ to
$2^{20}$ within 5%. This uses population as a size coordinate.

At 80% the [large-scale trial](experiments/u001/scale.md#results)
reversed the small-scale expansion result. At 95% growth survived.
Neither yielded a common three-dimensional interval in the tested range.

**L-012 · Late expansion versus an ensemble of contact clocks.**
Under the single-site 95% reference, the fitted forecast
$R\simeq\exp(0.332783\,C)$ passed the [predefined two-tick test](experiments/u005/contact.md#distance-prediction)
with $C$ averaged over 256 timekeepers. The coefficient comes from
earlier measurements. It is specific to this graph rule, clock,
starting procedure and interval. The 80% model contracts over the
same clock interval. The [diffusion check](experiments/u001/diffusion.md#results-on-generated-graphs)
found no sustained range near dimension three.

**L-022 · Expansion under fair inverse proposals.** The late
distance multiplier of about 1.32 per population quadrupling,
estimated at 65,536, [predicted the last step at a million](experiments/u001/fair_scale.md#results)
within 0.05 including three standard errors in both fresh cohorts.
About 82.5% of accepted events were splits. These means apply to
the stated finite crossings from one site and the original 127
markers. Initial separation matters and no radius met all the
criteria for dimension three. L-021 rules out universal positive
drift even at the marker count. [Matched replays](experiments/u001/locations.md#results)
gave very different distances when the count stayed identical
at every step and accepted mergers were placed uniformly.

**L-025 · A short expansion forecast on the transfer clock.**
At the tested half-tick readings through two ticks, the
[forecast](experiments/u005/transfer_clock.md#two-tick-expansion)
$D/D_0\simeq\exp(G_0\bar K)$ passed the 5% ensemble error test
in both cohorts. Use 256 uniform timekeepers placed at 16,384
sites and the initial ratio $G_0=\sum(S-A_U)/D_0$. Replacing
$G_0$ by the earlier measured 0.32 also passed. This uses
records across the graph and a finite observation window.

**L-032 · Predicting old distances from a single graph.**
In two [three-quadrupling tests](experiments/u005/branch_clock.md)
the matched sampler passed both mean clock and distance
screens from 16,384 to 1,048,576 sites. Uniform legal moves
passed the distance test with reciprocal branch credit or
a population forecast. The discrete clock test failed.
The original inverse missed the longest distance test.

**L-034 · Local rates and memory of preparation.**
At 1,048,576 sites [five 127-site preparations](experiments/u001/starts.md)
had mean next-split probabilities within .0005 of .9517.
The realized split fraction missed this tolerance for the
star. Current path-start separations averaged six times those
of the star. All five missed a common 1.486 late multiplier.

**L-040 · Removing the leaf boundary at fixed preparation.**
With [small supplied starts](experiments/u001/ordinary.md),
requiring sharing preserved both the .9517 split and 1.486
late distance tests in two cohorts. The old distance ratio
from a three-site path agreed with full moves within the
5% criterion. All neutral graphs acquired leaves by the final
crossing. A singleton cannot grow under the restricted rule.

**L-048 · Expansion survives removing a parent choice.**
With [one vote per changed adjacency](experiments/u001/distinct_growth.md),
old distances among surviving pairs grew by 12.82 and 12.84
from 127 sites to 1,048,576. Both cohorts of 64 histories
passed the late factor near 1.486, including with optional
mark inheritance. Complete sampling passed the cumulative
.9517 split forecast. Distinct sampling missed it twice
at .95082. The separate 5% comparison of current distances
missed in one cohort. No tested scale qualified for dimension
three.

**L-059 · Switching on protection enables turnover.**
In [two cohorts of 512 worlds](experiments/u002/family_trials.md)
the fraction of families ever fully replaced by 65,536 sites
was .63% and .60% without the restriction. Imposing it at
1,024 sites gave 38.67% and 38.57%. The copies took different
numbers of changes to reach the same population. The switch
itself requires an externally chosen moment.

**L-060 · From the start, turnover fails the threshold.**
Under the [same restriction throughout](experiments/u002/prepared.md)
at least 99.7% of measured families survived in each
singleton cohort through 65,536 sites. Only 5.79% and
5.48% achieved full turnover. A bare triangle guaranteed
survival and gave under .4% turnover. The original cost
cap failed. Both enlarged cohorts completed.

**L-065 · The missing third link changes recovery.**
[Two matched cohorts](experiments/u002/repair.md) each
gave over 70% sampled recovery at 512 sites for an admitted
subdivision under protection. Omitting the third link
gave one recovery in 4,096 and zero in confirmation.
The admitted advantage persisted by actual ticks.

**L-067 · Old distinctions move to longer walks.**
From 63 to 16,128 sites [about 98%](experiments/u002/holes.md)
of the old rank remained. About 94% was detectable by
closed walks restricted to new sites. Under half a percent
was visible within eight links even including all old sites.

**L-073 · The route to a measurement matters.** In
[one-site starts](experiments/u005/loop_read.md)
over 98% of rank survived in both cohorts. By 256
times placement size the selected relay returned
comparisons of 6–7% of initial rank to one source,
broadcast 55–59%. This is the rank across admissible
assignments, with unlimited passive memory.

**L-074 · A late single-bit return can be rare.** In
[unrestricted histories](experiments/u005/loop_bit.md)
a diagnostic sign introduced on a new four-cycle
survived in 973/1,024 confirmation worlds. The early
broadcast returned the difference in 969. A fresh probe
at size multiple 64 read it by 256 in four worlds.
Each experiment supplies one passive sign per link.

**L-075 · Fresh and old signs at the same source.**
[Simultaneous probes](experiments/u005/same_record.md)
on the same changes read a fresh local sign 670 times
and an older one four times in 1,395 eligible confirmation
worlds with both signs intact. A shortage of local contact
alone cannot explain the gap.

**L-078 · Multiplicity matters at fixed return length.**
In [equal-length comparisons](experiments/u005/paired_returns.md)
on different binary assignments, after fourfold growth
before launch the assignment with more shortest walks
won by 7.72 and 8.68 percentage points over the next
quadrupling. Equivalence within five points between
fresh and old labels was inconclusive there. The
equal-count subsets met that margin. At delay 64 the
paired subset represented only about 4% of starts.

**L-080 · A surviving signal can miss every site.**
In two groups of 512 from one at 256-fold growth,
485 and 493 signs survived. Only four and one worlds,
respectively, produced a broadcast receipt at **any**
site among all simultaneous fresh launches before
the next quadrupling. The mean number of sites on
minimum cycles rose while their share fell. About
6% of sites attained the distance bound. [Outcomes
and rejected forecasts](experiments/u005/observer_map.md#results).

**L-083 · Short intrinsic circuits are plentiful.**
In 1,024 histories from one at 16,384 sites about
58.5% of sites could recognize a square from its two
neighbors, and 92.4% could recognize a circuit within
eight links. Across four sizes the part tests spanned
all unfilled dimensions in every observed graph.
[Graph-only census](experiments/u002/part_trials.md#results).
No time or survival criterion enters this count.

**L-086 · Perimeter and spatial extent can grow at different rates.**
The 1.486 multiplier passed the last diameter test
and underpredicted length under the paired 10%
criterion. Of 973 track losses, 880 involved a chord.
Just over half of starts survived to 1,024 times
placement size, inconclusive at the registered
margin. [Outcomes](experiments/u002/perimeter_trials.md#results).

**L-097 · Shortcut repair prolongs measured circuit life.**
Starting at an observed square and expanding 1,024
times, full repair increased survival over stopping
at the first chord by 42.24 ± .77 and 42.33 ± .77
percentage points. Over 99% of nonzero original
responses were still available from a single
longest piece. Four of 7,803 needed a combination.
The mean family occupied about 70 distinct sites.
[Paired comparison](experiments/u002/fan_trials.md#results).

**L-103 · New sites can retain old information while small balls lose access.**
After 1,024-fold expansion a reading entirely on
new sites existed in 3,809 of 3,848 worlds with
a surviving sign. Only ten allowed any reading
within four links of any center. The old-distance
multiplier passed the size forecast for minimum
radius and near-optimal site count in the last
quadrupling. [Paired exclusions](experiments/u002/ball_trials.md#results).

**L-104 · A faster return to a square can accompany more loss of its old sign.**
In two matched injury groups the extra shared
link added 4.76 ± .16 and 4.50 ± .16 percentage
points of first returns to four by age four.
The five-point target was missed. Old sign
survival at age 64 fell .22 ± .03 and .18 ± .03
points. No advantage in final access on new
sites passed. [Paired test](experiments/u002/stretch_trials.md#results).

## L-109 · An outward emission can have zero net cost

If $I$ counts net arrivals, $B$ births and $D$ mergers in a
region, $\Delta(O+E+K)=I+B-D$. With the core and excitation
counts restored and no net transfer, ordinary space decreases
exactly when $D>B$. A cycle with one merger can then consume
space only with no split. For fixed total inventory $I=D-B$.
[Ledger and controls](experiments/u003/emission.md).

## L-110 · Finite arithmetic for tracer tests

[V-028](verification/Universe/Radial.lean) checks the bound
on successive drops in squared speed given two sampled speed
inequalities, the extremum comparison given the reduced
work inequalities, and two calibration bounds.

## L-111 · A finite interval can rule out ordinary radial advection

For $u=q/r^2$ and $0\le rq'\le q$, the ratio of the
largest to the smallest $-r^2u u'$ over a factor $H$ in
radius is at least $\max(1,2H/3)$. At $H=4$ this forces
at least $5/11$ worst relative error against an inverse
square even with a free outer speed. Independent emitters
scale acceleration as the square of their number.
[Proof, saturating example and tests](experiments/u004/advection.md).

## L-112 · Two sinks expose a failure of steady advection

In the region outside two cores, the velocity field has a
zero with nonnegative Jacobian determinant. At that point
steady consumption implies nonpositive velocity divergence.
The gradient of the acceleration of a carried probe must
differ from the Newtonian tide by at least half its operator
norm. An exact two-center match would require local production
at the balance point. [Proof, limitations and controls](experiments/u004/pair_review.md).

## L-113 · A local update reproduces the current from rest

Given an initial gradient current, evolve the scalar memory at
each site from its own shortage. Its weighted gradient equals the
updated current after any finite input sequence. A mismatch
is multiplied by the retention factor on every step.
[Equations and Lean scope](experiments/u003/current.md#discrete-control-and-reduction).

## L-114 · A steady current need not mean a persistent shortage

With $j_t=c_s^2\nabla d-\gamma j$ and zero initial
conditions the current is $\nabla P$ where
$P_{tt}+\gamma P_t=c_s^2(\Delta P+s)$. In the stationary
solution fixed to zero at infinity, $d=\gamma P/c_s^2$.
With zero damping even an empty local shortage signal can
accompany nonzero ongoing flow. A closed domain with continuing
net consumption cannot sustain steady density.
[Derivation, work and controls](experiments/u003/current.md).

## L-115 · An additive scalar and current response fixes a force shape

Adding a hollow shell at a point increases $P$ without
changing $j$. Isotropy and response additivity then force
$A(P,j)=\kappa j$. For net reference volume loss $Q$ per
time this gives $\ddot r=-\kappa Q/(4\pi r^2)$ on a radial
trajectory exterior to a compact spherical cloud. A relative
velocity term $-\kappa v$ would instead drain angular
momentum for positive $\kappa$.
[Proof and pair checks](experiments/u004/response.md).

## L-116 · The current can reverse on switch-off

For $t_r=t-r/c_s$ the normalized inward flow through
a sphere is $Q(t_r)+(r/c_s)Q'(t_r)$. A falling source
can produce a transient outward flow even with nonnegative
consumption. [Pulse and conservation checks](experiments/u004/response.md#the-start-of-a-signal-is-measurable-separately).

## L-117 · A finite set of emission directions can remove the fourth moment bias

The first single-radius distribution matching the first
four angular moments combines six axial and 24 other
directions at radius three. The axial fraction is $13/40$.
Matching instead the spatial moments of a current on axes
and face diagonals gives link weights $1/3$ and $1/6$.
[Derivation and independent comparisons](experiments/u003/cloud.md).

## L-118 · Potential difference from visit balance

For the fixed linear network with grounded boundary, the
scalar potential is unique. If the difference between the
terminal and initial source equals the weighted Laplacian of
a function vanishing on the boundary, the initial potential
minus the terminal potential equals that function.
[Proof and scope](experiments/u003/stopped.md).

## L-119 · Shared weights hide a stopped walk from exterior probes

The potential from launch minus that from terminal loss at
site $i$ equals expected departures divided by total incident
conductance. All sites from which a mark never departs have
identical potentials for the two sources. Conversely an interior
terminal distribution of the same total weight is realizable
exactly when the potential difference is nonnegative everywhere.
[Proof and counterexamples](experiments/u003/stopped.md).

## L-120 · The lattice correction has a measurable sign

At 64 and 128 lattice spacings the relative current errors
agree with leading terms $7/(4r^2)$ and $-3/(2r^4)$
for the axial and face-extended stencils respectively.
[Fourier checks](experiments/u004/lattice.md).

## L-121 · The matched first moment is radial by construction

For $p_n=A^n\delta_0$ on a translation-invariant lattice,
$(n+1)M p_n(x)=-x p_{n+1}(x)$ where $M$ weights the same
steps by displacement. Cross components vanish for a finite
polynomial in $A$ acting on the point. Anisotropic examples
have unequal strengths at equal radii.
[Identity and controls](experiments/u004/radial_direction.md).

## L-122 · A one-link radial meter is fixed up to scale on two cubic stencils

For the two specified cubic stencils, requiring radial
point response through the fourth input power leaves a
one-dimensional null space of meter weights. The matched
meter spans it. Interpolating between sites need not
preserve radial direction. [Exact rank and interpolation](experiments/u004/radial_direction.md#tests).

## L-123 · A single calibration predicts separated sources on a local grid

With one calibration the 19-point [local simulation](experiments/u004/waves.md#results)
predicted 311 exterior vectors within 0.00660% and the
two-source gradient within 0.00187%. Current reversed on
turn-off at all measured sites. The 7-point stencil missed
the prescribed accuracy.

## L-124 · Pair balance fixes the ratio of passive and active coefficients

A shared positive response gives pair balance precisely
for common loss per inertia. More generally the passive,
active and pair contrasts obey $h(4-pa)=4(p-a)$.
[Derivation and formal scope](experiments/u004/composition.md#what-has-to-agree).

## L-125 · Two constituent weights fail two material contrasts

Proportional response to fixed nonnegative proton and
neutron weights cannot keep both tested differential
accelerations below $10^{-3}$, even with the specified
$10^{-4}$ changes in specific counts. Equal counts at
different masses also preclude exact proportionality.
[Composition tests](experiments/u004/composition.md).

## L-126 · Work and momentum fix a common response at the loss

A single coupling gives $\kappa_i=\rho Q_i/M_i$ for
the profile-averaged current. The conserved energy includes
the interaction and field momentum is
$-(\rho/c_s^2)\int P_t\nabla P$. In a static field the
net interaction plus field energy is $-\rho\int sP/2$.
[Account and controls](experiments/u004/exchange.md).

## L-127 · A speed cap makes simple capture too dissipative

Matching the near-Earth field by capturing and re-ejecting
a slow stream would require $\kappa\ge g/c$ and at least
64% specific angular momentum loss in a year of central
motion. [Satellite comparison](experiments/u004/exchange.md#physical-comparison-with-direct-absorption).

## L-128 · Six arrival directions exclude an extended cloud with a pure delay

The six-axis mean square arrival error from a common delay
$a$ is $\mathbb E(T-a)^2+\mathbb E|X|^2/(3c_s^2)$.
Only a fixed-time point at the proposed origin can give zero.
[Arrival calculation](experiments/u003/arrival.md).

## L-129 · The first moment of departures splits opposite pulse widths

For fixed hop time $\ell$, opposite arrival variances
differ by $-4\ell n\cdot\mathbb E\sum_{j<N}X_j/c_s$.
An asymmetric stopping rule can reveal itself in width
despite equal mean delays. [Exact cases](experiments/u003/arrival.md#when-the-shape-becomes-visible).

## L-130 · The wave from one move can be replaced by a local wait

For $z_i=c_s^2\tau^2 a_i$ with $a_i$ total weight, use a
hop delay $D_i$ and wait $W_i=D_i+\Delta_t^2D_i/z_i$,
with the unscaled centered second difference. The waiting
field exceeds the moving field only at departure, by
$D_i/a_i$. [One-move proof](experiments/u003/filter.md).

## L-131 · A common pulse can reproduce every exterior step of a stopped cloud

A positive wait can be constructed for a hop delay spanning
$L$ slots iff $2\cos(\pi/(L+1))\ge 2-z$. For $N$ attempts
with common wait $W$, a point with profile $W^{*N}$
has the same exterior at every step.
[Proof and histories](experiments/u003/filter.md#after-a-decision-to-stop).

## L-132 · Propagation delay need not produce an angular lag

For $c_s=1$, $B=1-v^2$, $R^2=x^2+B b^2$, the steady
translating field is $Q\exp[-\gamma(vx+|v|R)/(2B)]/(4\pi R)$
relative to the current center. Undamped motion has no
linear aberration. [Retarded checks](experiments/u004/moving.md).

## L-133 · The mark's flight time can create an independent angular lag

For relative endpoint $Z$, the side ratio
$j_x/j_y=-\mathbb E Z_x/[(1-v^2)b]+O(b^{-2})$.
A centered walk from the past launch site has
$\mathbb E Z_x=-v\mathbb E T$. Retained velocity removes
that term. [Comparison](experiments/u004/moving.md#the-collision-center).

## L-134 · Two distinct moving-source lags survive the local simulation

In two tests the angular offset of the old-launch walk
decreased with distance, while that of the damped line
grew. Velocity retention reduced the first. The fast
smooth line missed the field error threshold behind the
source. [All cases](experiments/u004/motion_grid.md#results).

## L-135 · The frozen measured current predicts slow flights and returns

One calibration predicted half-fall times, periods and
turning radii on two 19-point grids within 0.004%.
Trilinear interpolation amplified the largest relative
angular momentum error 286-fold on A.
[Free trajectories](experiments/u006/grid_orbits.md#results).

## L-136 · Sampling a moving deposit excites a predictable trailing frequency

The first trailing copy of the translating profile
predicted both spectral peaks within 0.0023 radians per
site. A broader profile suppressed the relative error
more than 200-fold. [Fresh runs](experiments/u004/alias.md#results).

## L-137 · Vanishing on both branches forces a zero at unit phases

For $D Z^2-C Z+D=0$, polynomial coefficients, $D(1,1)\ne0$
and a root at $(1,1,1)$, vanishing on both distinct
branches over a product of infinite sets forces the
polynomial to vanish at $(1,1,1)$.
[Formal argument](experiments/u004/radiation.md).

## L-138 · A translating compact periodic loss drives at least linear wave energy

A compact pattern with nonzero cycle loss translated by
$p$ cells per $N$ steps, $0<2|p|<N$, drives
$\mathcal E_{mN}\ge c_*m$ for large $m$ on both grids.
A static constant source has bounded wave energy in three
dimensions. [Derivation and controls](experiments/u004/radiation.md).

## L-139 · Equal parity moments force at least one cell of spread

If mass and second moment split equally by parity, the
longitudinal second moment is at least one. Each odd site
lies at least one cell away.
[Parity proof](experiments/u004/guided.md#why-a-full-cell-of-spread-is-necessary).

## L-140 · Rare long trips can keep mean wave energy bounded

Exact fractional sampling needs at least one cell of
longitudinal RMS width at the integer phase. A translated
positive profile attains it and has bounded mean-field
energy at the stated speeds. Transient homogeneous
finite-state filters with rational transfer functions
still excite the grid. [Construction](experiments/u004/guided.md).

## L-141 · Independent whole losses spoil the quiet mean

For independent marks under the proposed schedule the
expected energy exceeds that of the mean field by at least
0.0331 per completed integer-phase launch. The unit depends
on the wave equation and impulse. [Variance calculation](experiments/u004/guided.md#the-cost-of-integer-events).

## L-142 · A bounded region cannot avoid the wake with an irregular clock

With $Q_n$ cumulative loss through $n$ steps,
$\mathcal E_n\ge C Q_n^2/n$ for $C>0$ depending only on
the fixed extent, speed and stencil. No cycle or independent
sampling is required. [Comoving frequency proof](experiments/u004/tube.md).

## L-143 · Constant unit changes fix the two field coefficients

Matching the local action requires $K_s=AB$ and
$K_t A=B^3$. An unchanged static factor gives $AB=1$,
$K_t=B^4$. Both unchanged force $A=B=1$.
[Finite implications](experiments/u005/shell_units.md).

## L-144 · The static linear branch gives reciprocal exponential factors

The weak release law fixes $A'(0)=-1$. Under the offset
and static-action hypotheses $A=e^{-U},B=e^U$ with
$K_t=e^{4U}$. The moving relativistic completion with
$c_s=c$ matches a known scalar theory.
[Derivation and prior work](experiments/u005/shell_units.md).

## L-145 · Closed ray routes select a velocity factor after balancing arms

Balancing moving echoes with reciprocal transverse
standards gives longitudinal contraction $1/\Gamma$.
The velocity-odd delay cancels on any closed polygon.
Assigning fixed action per cycle gives
$(E/A)^2=m^2c^4+c^2|\mathbf p|^2/B^2$.
[Event and kinetic tests](experiments/u005/echo_motion.md).

## L-146 · Finite field clocks

A small field cavity with fixed measured length $L$ approaches
$A$ times its flat frequency. The first correction relative to
a point is $L^2 B^{-2}[-U_{xx}/24+(U_{xx}-U_x^2)/(2m^2\pi^2)]$
for mode $m$. At radius 20 and length 1, the leading expression
predicted the six [mode corrections](experiments/u005/cavity.md)
within 0.094%. The fundamental and the ray correction had
opposite signs in both directions. With fixed coordinate
length the uniform rate scales as $A^2$.

## L-147 · The active rate of moving matter

The source is $J=-\partial_U H=H(1+g\beta^2)$ at local
speed $\beta c$. Energy gained by the field balances matter
work. With $Q=qJ/c^2$, a fixed loss per proper clock works
at all speeds only at $g=-1$. At $g=1$ [radiation as
matter](experiments/u004/local_budget.md) carries twice
its energy in source units.

## L-148 · Inventory slopes and signs

If $2f'=\sigma f$ and $2(\tau-\sigma)f+2f'=\tau f$
then $(\tau-\sigma)f=0$. At nonzero $f$ the exponential
family requires $g=-1$. For $v,w\ge0$ the cost
$(2+b)v-bw$ is always nonnegative exactly on $[-2,0]$.
At $v=w$ it is $2v$. See [V-038](verification/Universe/Ledger.lean).

## L-149 · Cost of a field-dependent speed

In the smooth [single-scalar account](experiments/u004/local_budget.md),
a nonzero static flux with no vacuum loss requires
constant $K_t/K_s$. The conserved field energy has zero
static flux. At $g=1$, keeping the original current gives
$d=e^{4U}U_t/\kappa$ and an extra **positive**
$2e^{4U}U_t^2/\kappa$ in the consumption rate beyond
$qJ_m/c^2$. At zero field and equal gradient and time
contributions this costs $2q\mathcal E_f/c^2$.

## L-150 · Finite length and strength identities

Given $rE=ar^2+b,\ b=az^2$, one has
$r(E-2az)=a(r-z)^2$. Positive $a,r$ give the lower bound.
The stipulated momentum and energy identities yield
$J=E+v$ with $v$ the supplied virial derivative.
[V-039](verification/Universe/Loop.lean) also checks finite
sums of integrated strengths.

## L-151 · One radial period per circuit

[Pure winding](experiments/u002/loop_action.md) gives
$W=ar+b/r$, $a=2\pi\mathcal T$, $b=\pi K n^2$ and
$r_0=\sqrt{b/a}$. The radius is stable within the circular
ansatz. Shape is free at fixed length. At local energy $E$,
one induced null signal makes a lap in every radial period
$\pi E/(ac)$. The instantaneous active strength is
$H(1-s\cos(2acT/E))$ with $s=\sqrt{1-4ab/E^2}$.
It averages to $H$ and gives a count per cycle proportional
to $E^2$ with the assumed conversion.

## L-152 · Normal stability of a breathing line

For [angle mode](experiments/u002/loop_shape.md) $m$,
remove a phase to get $X''+m^2[1-(1-\chi^2)d^2]X/4=0$,
where $d=b/(a r^2)$ and $\chi=2nl/(n^2+l^2)$.
Pure spatial winding gives an unstable second mode at
$s=1/5$ and a bounded second mode at $s=1/10$ by rational
enclosure. For null current $|\chi|=1$, every nonzero
normal mode returns exactly after one cycle.

## L-153 · Encounter sums and relative yields

[V-040](verification/Universe/Crossings.lean) factors
the sum of $u_i v_j-f_i g_j$ over all pairs into the
difference of products of sums. Opposite summed
directions contribute positively to the total. The
two stated constraints force parallel yield zero
and opposed yield two.

## L-154 · Emission from two circulating words

The [two-path solution](experiments/u002/crossings.md)
gives source density $\mathcal T(1-a\cdot b)$.
After one circuit the average strength is $E(1+|V|^2)$.
In $c=1$ units, $M\ge4\pi|n|\sqrt{\mathcal T K}$.
Minimum-energy preparations at fixed winding have
a constant second direction with its signed phase step,
so period and energy increase by the same Lorentz factor.
A nearest-neighbor shift reproduces the integrated yields
on polygonal cells.

## L-155 · Transport and consumption on an unlabelled cycle

[Legal transfers and terminal mergers](experiments/u002/crossing_graph.md)
gave cyclic word registers with exactly one net ordinary
loss per dispatched mark. The core returned to identical
edges after each turn. A path of 6,513 changes from one
site produced the square preparation. Under any permitted
asynchronous exclusion order, the mean requested yield
per word hop tends to $Y/(3N^2)$ for total crossing
yield $Y$. Uniform sampling has probability at most
$1/211$ of starting a designated change from that preparation.

## L-156 · Exterior from graph erasures

[Terminal vertex losses](experiments/u004/ring_field.md)
generated 280 mean current readings. Beyond radius 16,
both shapes agreed with the earlier inverse-square
calibration within 0.88%. Two of eight harmonic predictions
failed. Alternating the endpoints by one cell can make
the 7-point field energy grow while leaving the mean
nearly unchanged.

## L-157 · Late signal of the terminal stream

An [eight-component recurrence](experiments/u004/ring_tail.md)
computes fixed-offset responses without a growing spatial
box. At 6,144 steps both earlier failed meter ratios fell
below 0.00014 under the fixed drives. The final doubling
multiplied energy by 1.000003 and 1.000001 for those drives,
1.998 and 2.016 for alternating addresses.

## L-158 · Divisibility of an axial remainder

[V-041](verification/Universe/Divisor.lean) verifies
that zero remainder modulo $z^2+6z+1$ forces both the sum
of coefficients and their first moment to be multiples
of eight. The list $(1,6,1)$ attains the positive minimum.

## L-159 · A sharp coherent shift cost

Bounded energy for the [coherent shift](experiments/u004/quiet_fold.md)
requires a multiple of eight equal marks per active update.
Two at the center and one per axial neighbor attain eight.
At fixed total volume they preserve the mean exterior
potential off the initial source. This does not remove
the obstruction to steady translation.

## L-160 · Magnetic moment of the single phase current

For a [stationary line](experiments/u002/moments.md)
with current-to-density ratio $-kc$, $g_m=1+k^2$
at any shape with nonzero spin. Single-sign subluminal
carriers require $g_m\le2$. The moving family $D=sC$
has $g_m=2/(1-s^2)$. Matching the proton magnetic
moment with a circle missed its charge radius by
10.48%. An extra shape parameter fits both.

## L-161 · Electromagnetic obstruction for the moving line

Under the stated [one-sign assumptions](experiments/u002/loop_light.md),
zero far-zone power forces the second generating path
to be constant, even for multiply covered first paths.
The stationary magnetic factor is then two. The first
four harmonics of the two-parameter proton fit radiate
0.117% of the assigned energy per period at leading order.

## L-162 · Coincident currents and the positive planar source

[Five covers](experiments/u002/opposite_streams.md)
give an electrically stationary signed current that can
fit the magnetic factor and charge radius. The positive
scalar source still changes. A nonstationary thin planar
source cannot have all outgoing scalar harmonics zero
since transverse wave numbers fill a disk. For this fit
the first scalar harmonic alone would cost 4.28 W/kg
at the initial rate if powers add.

## L-163 · Finite clock and capacity budgets

The [finite implications](verification/Universe/Site.lean)
of $P=N\tau$ and the stipulated count give
$mP(\kappa\tau)=4\pi GM/c^3$ in the chosen units.
Storing mass as ordinary sites is subject to the
separate station and capacity inequalities. A cut with
$mN+2E\le6N$ and $E\ge N>0$ requires $m\le4$.

## L-164 · Microscopic conversion required by one length scale

For the [single-scale word hypothesis](experiments/u004/site_scale.md),
$\kappa\tau=8\pi G\mathcal T/(m c^4)$ depends on the
line tension and multiplicity. A trial proton circle
of radius 0.84075 fm gives $2.95\times10^{-39}$ at $m=1$.
Counting the wave normalization as stored ordinary
mass would require $3.38\times10^{38}$ sites per station.
The required energy cannot be credited to a few
ordinary vertices on that interpretation.

## L-165 · Weak degeneracy and higher-order static departures

For the [static exterior](experiments/u006/exterior.md)
$\gamma=g,\ \beta=(g+3)/4$. The reciprocal case
reproduces the leading clock, bending, delay and
pericenter coefficients. At fixed impact its excess
bending over Schwarzschild starts at $\pi x^2/4$,
$x=\mu/(bc^2)$. At fixed frequency the excess
rotations per radial period start at $X^2$, with
$X=(\mu\Omega/c^3)^{2/3}$. Both signs persist on
their shared outer branches.

## L-166 · Numerical light and delay tests

[Two ray solvers](experiments/u007/rays.md) recovered
the predicted ordering through $r_g/b=0.18$. At twice
the nominal solar radius as asymptotic impact, reciprocal
bending exceeds Schwarzschild by 0.182 microarcseconds.
The first-order time delay was within 0.003% in both
return geometries.

## L-167 · Radial and orbital periods

[Two integrations](experiments/u006/apsides.md)
support the static frequency ordering. At $X=0.10$
the reciprocal and Schwarzschild models predict
1.62121 and 1.58114 rotations per radial period
for nearly circular motion. At Mercury's scale both
give about 42.98 arcseconds per century of central
advance.

## L-168 · Virial implication for the active strength

[V-043](verification/Universe/Binding.lean)
checks that $Y=m+gP-(g-1)f$ implies
$Y-(m+f)=g(P-f)$ and, at $P=f$, $Y=m+f$.
For a relaxed shell of nonzero surface potential
$w$ the same equations give $(2-w)P=mw$.

## L-169 · Static strength includes gravitational binding

For a [stationary isolated body](experiments/u004/binding.md)
the integrated matter pressure trace $P$ equals the
scalar gradient energy $f$. The mass inferred from
the exterior is $(m+f)/c^2$ with matter energy $m$.
A weak elastic shell includes the usual negative
first correction $-GM_0^2/(2R_0)$ to the energy.
A nonnegative local matter yield needs a separate
stress inequality.

## L-170 · Strict inequality for weighted inertia

[V-044](verification/Universe/Inertia.lean)
checks $\sum_i n_i d_i\ge\sum_i d_i$ when $n_i\ge1$
and $d_i\ge0$. Equality requires $n_i=1$ whenever
$d_i>0$. Here $n_i$ already represents a squared
index.

## L-171 · Slow inertia of an isolated elastic body

[Translation](experiments/u004/inertia.md)
gives inertial energy in direction $e$ of
$I_e=\int n^2(\mathcal E+\sigma_{ee})d^3x$.
The corresponding unweighted integral is total
energy $Y$. For weak ordinary bodies $I_e-Y$ starts
at $4(1+g)$ times the magnitude of the gravitational
binding energy. The reciprocal model fails the
lunar comparison by orders of magnitude.

## L-172 · Preferred motion and the missing rotation term

[Moving sources](experiments/u004/moving_metric.md)
give $\alpha_1=-4(1+g)$, $\alpha_2=c^2/c_s^2-1$
and zero remaining parameters beyond the static
$\beta,\gamma$. The Nordtvedt coefficient is
$4(1+g)+2\alpha_2/3$. A stationary rotation gives
zero spin dragging. No positive scalar speed
restores agreement for the reciprocal case.

## L-173 · Leading scalar binary power

[Binary radiation](experiments/u004/binary.md)
gives $P_s=P_{\rm GR}/6+G(g+1/3)^2\dot B^2/c^5$
at leading order, with $B=Gm_1m_2/r$ and $P_{\rm GR}$
the quadrupole reference. Circular power is one
sixth in all three scalar branches. The reciprocal
ratio of averages is 0.16772 at eccentricity 0.088.

## L-174 · Polarization and equal-arm response

[Tides](experiments/u007/polarization.md)
have transverse and longitudinal factors $g$ and
$g+c^2/c_s^2$. For equal arms the long-wavelength
differential signal is proportional to
$\mathbf n^tD\mathbf n$ for detector tensor $D$.
There is only one network direction at a fixed sky
and speed.

## L-175 · GW170817 differential response check

In the [GW170817 fixed-sky test](experiments/u007/event.md),
normalized residuals outside the scalar line were
5.42 and 6.20 in separate bands, above all controls.
The primary band missed the threshold of 6. The
two tensor-plane residuals were 0.43 and 0.33.
This run did not meet its joint decision criterion.

## L-176 · Power remaining after polarization projection

[Windowed power](experiments/u007/track.md)
found GW170817 even after dropping the flagged
Livingston seconds. On the full track the scalar
residual power was below 13 of 115 controls. Wrong
delay inputs could reverse the decision.

## L-177 · Conditional correlation in the detector network

[Full-track projection](experiments/u007/correlation.md)
left a scalar residual correlation of 9.65 against
control maximum 5.21. The tensor value was 2.18
against 3.96. All 64 gain corners kept the scalar
excess. The early time cut missed the criterion.

## L-178 · Weak current coefficient and sign implications

[V-045](verification/Universe/Shift.lean)
checks $\alpha_1=2a-8$, $\alpha_2=s+a-b-1$,
the equivalent weak binding match, and uniqueness
$a=b=4,s=1$ with a common strength and zero preferred
coefficients. A nonnegative mode cost with the
given stationarity sign forces $a\le0$.

## L-179 · The current response required by motion

At shared speed a [shift of four times the
current potential](experiments/u004/current_response.md)
restores the spin response and cancels the anomalous
weak inertia, even for nonspherical bodies. An
unconstrained stable wave with the same static
coupling has the wrong sign. A literal instantaneous
shift permits an acausal tide.

## L-180 · Uniqueness from the tidal coefficients

[V-046](verification/Universe/Tide.lean)
checks that the five tidal conditions select
$(s,2s,s,-s^2,2s^2)$ for $s>0$. At $s=1$,
pressure and exchange conditions with transversality
alone suffice.

## L-181 · A single retarded response for the full stress

At common speed the [joint stress response](experiments/u004/stress_response.md)
is $\bar h_{\mu\nu}=4\mathcal R[T_{\mu\nu}]$,
the linearized Einstein response in Lorenz gauge.
This gives the energy-plus-stress count as the lapse
source, ruler slope one, current coefficient four
and two transverse shear modes.

## L-182 · Radiative work contraction on the cone

[V-047](verification/Universe/WaveWork.lean)
checks $2C=(S_{xx}-S_{yy})^2+4S_{xy}^2\ge0$ for
conserved real amplitudes. Unconserved components
can make the form negative.

## L-183 · Calibrated work and flux of the shear field

[Matter work](experiments/u004/stress_energy.md)
and outgoing wave flux give the same leading
$G\langle\dddot Q:\dddot Q\rangle/(5c^5)$.
Using only kinetic stresses of circular point
masses would give a quarter of the power. Direct
work and flux agreed for four finite-size sources.

## L-184 · Ten timelike measurements of a symmetric form

[V-048](verification/Universe/Cloud.lean)
checks equality of symmetric forms from ten readings.
A common value $k$ of the normalized emission form
forces rest energy density $-k/2$.

## L-185 · The volume meaning of an inflow ledger

[Including the shift](experiments/u003/focusing.md)
gives $\dot d-\nabla\cdot j=c^2 R^{(1)}_{00}/\kappa$.
For freely released balls, imposing
$-V''/V=4\pi G(2T_{uu}+T)/c^2$ in every frame is
the known small-ball form of Einstein's equation.
A single count per proper spacetime volume cannot
in general supply those readings.

## L-186 · Volume readings in specified spacetimes

[Free cloud extrapolation](experiments/u003/clouds.md)
recovered four volume accelerations to within
$6\times10^{-12}$. Finite intervals mistook the
fourth-order volume change of vacuum shear for loss.

## L-187 · Observer readings and stress of a crossing

For [future crossing vectors](experiments/u002/observer_marks.md)
$p,q$, $Y(u)=2(p\cdot u)(q\cdot u)+p\cdot q\ge0$.
The symmetric product gives conserved stress over
polygonal cells. Zero yield can coexist with tension.

## L-188 · Positive deposition with exact discrete conservation

[Directional grid weights](experiments/u004/diamond.md)
preserve the centered divergence of the full source.
The minimum positive integer weight is 32 for the
regular axial rule, 2048 with all repeated pairs.
Four exact histories passed.

## Mechanisms ruled out under stated assumptions

- **Expansion is fixed by the event counts.** The [paired replay](experiments/u001/locations.md)
  preserves the entire count history but changes the mean old distance ratio from 3.522 to 1.162.
- **An inverse move ensures detailed balance.** The original fair sampler has a [cycle ratio of 6/5](experiments/u001/balance.md).
- **The full graph can carry a nonconstant exact invariant of its current unmarked shape.**
  [Temporary growth connects all shapes](experiments/u001/reachability.md).
  Requiring sharing changes this conclusion.
- **A locally conserved count guarantees a bounded static field.**
  [Neutral graphs without leaves](experiments/u005/flux.md) can require arbitrarily large link capacity.
- **A single transfer clock always detects a round trip.** A [reply from any initial distance](experiments/u005/fair_echo.md)
  can arrive before the first tick.

- **Growth alone guarantees expansion.** A leaf-only split preserves all
  old distances. Adding contractions can shorten them. See L-002.
- **Creating loops is enough.** Sharing a neighbor while retaining every
  old link can add a cycle without increasing any old distance. See L-004
  and L-005.
- **A steady constant-volume spherical sink alone generates inverse-square
  acceleration.** A comoving tracer in three Euclidean dimensions instead
  has $a_r\propto-r^{-5}$. This is a [conditional continuum calculation](docs/derivations.md#two-different-meanings-of-constant-flow).
  It leaves open other flow laws and how formations move.

## What still needs explaining

The table tracks what follows directly from the graph. The
[inverse study](docs/fifth-iteration.md) separately supplies geometry,
a prepared source and probe laws to identify further requirements.

| Target | What we have | Evidence still needed |
| --- | --- | --- |
| Three-dimensional expansion | Expansion survives without a fitted split coin. [Both dimension tests](experiments/u001/inverse_diffusion.md) failed. | A widening range of three-dimensional scaling, directional checks and common fractional growth across separations. |
| Matter, inertia and gravity | [Triangle protection](experiments/u002/inverse_support.md) failed. The [local ledger](experiments/u003/lineage.md) gives positive mean sources for the three inverse samplers above three sites. | Persistent formations, direct probes, separate flux and inertia measurements, and blind predictions across masses. |
| Time dilation | [Ensemble clocks](experiments/u005/branch_clock.md) have useful forecasts. [Single-sender echo rulers](experiments/u005/size_echo.md) failed. | Different internal clocks must give consistent ratios with a separately measured propagation speed. |
| Mass and energy | [A signed count](experiments/u005/charge.md) is conserved in a restricted model. A [photon comparison](docs/derivations.md#a-direction-distribution-can-carry-invariant-mass) assumes relativistic kinematics. | Find persistent moving structures and independently predict the energy and momentum exchanged in collisions. |
| Other interactions and new phenomena | Open questions in the [plan](RESEARCH_PLAN.md). | Distinct, falsifiable predictions and independent tests. |

## Recording a new relation

Give a relation a stable ID, its formula or operational statement, domain,
assumptions, any known counterexamples or limiting cases, and links to
the relevant runs. Use **candidate** for an unexplained observation,
**replicated** for an independent test of a frozen prediction, and
**derived in the model** for a mathematical argument. Record any
**physical comparison** separately with observations, uncertainty and
competing explanations. These are different kinds of evidence. If a
claim fails, keep its ID and link the correction or narrower domain.
Update [the verification register](verification/README.md#add-or-revise-a-claim)
with its assumptions, dependencies and the exact scope of its proof.
