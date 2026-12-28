# U-003a.01 · Can local event rates create a net sink?

## Prediction before enumeration

The [physics question](../../README.md#the-central-test) is whether a
persistent formation consumes space. The [pattern tests](../u002/support.md)
have yet to identify such a body. We can still test a necessary
mechanism in the current vertex-count model. A decreasing ball count
can mean that sites moved outside the ball as measured in hops.
It need not mean that the process locally destroyed more sites than
it created.

### Counting convention

Count sites, with no identification of this count with physical
volume. Mark a center that follows contractions and stays at its
parent through splits. For a region $A$ chosen **before** an event,
give every old vertex its membership indicator $b_i$. A new child
inherits its parent's indicator. A merged vertex inherits the mean
of the two indicators. Every other vertex keeps its own. This
symmetric convention assigns half a merger to each old endpoint
and is independent of how the program names the merged site.

The signed source $S$ is $b_v$ for a split at $v$, and
$-(b_v+b_x)/2$ for contraction of edge $vx$. Positive source means
net creation. At the next measurement, let $A'$ be the new region
and $\tilde b_j$ the inherited indicator of each new site. Count

$$
F_\text{in}=\sum_{j\in A'}(1-\tilde b_j),\qquad
F_\text{out}=\sum_{j\notin A'}\tilde b_j.
$$

These are changes in region membership. We predict exact balance
$|A'|-|A|=S+F_\text{in}-F_\text{out}$. For a fixed-radius hop ball
we further predict zero inflow on a split and zero outflow on a
merger. Differences between nested balls give a shell balance.

### Rate prediction

If the same link distribution $\pi_e$ is used for either event type
and split orientation is uniform, we predict

$$
\mathbb E[S\mid\mathrm{past}]=(2p-1)
\sum_{vx}\pi_{vx}\frac{b_v+b_x}{2}.
$$

This would rule out **negative expected net creation** for any
prospectively selected region when $p>1/2$, including with the
[redundancy weight](../u002/feedback.md). It would leave open
lower-than-background creation, temporary losses and effects on
distance. Selecting only successful survivors after the fact
would condition on the outcome and would not be a valid test.

### Falsification

Enumerate every connected labeled graph with 2–5 vertices, all
centers and radii from zero through the initial eccentricity. Test
every transfer-and-share split, including both orientations and
all second choices, and every uniform contraction. Compute the
conditional source on each ball under uniform and redundancy-weighted
link draws with exact fractions. Check each event type separately.
Preserve the first failure and look for an explicit example in
which the ball shrinks during a split. Do not pass from this test
to a mass or acceleration claim.

## Result and proof

**A local slowdown shared by splits and mergers cannot make a net
sink in expectation under this accounting.** It can reduce the
production of sites relative to other regions. This distinction matters
if a proposed mechanism needs actual consumption.

Each split copies one membership, so the total inherited membership
is $|A|+b_v$. Each merge replaces two memberships by their average,
for a total of $|A|-(b_v+b_x)/2$. In either case the difference between
the actual new membership and the inherited membership is positive
only inside $A'$ and negative only outside. Summing gives exactly
the two flux terms with their stated signs. A shell between radii
$r$ and $s$ obeys the difference of the two ball balances, with
net membership transport across each surface.

For a hop ball, projecting a new path through the child back onto
the parent can only shorten it or leave its length fixed. Every site
found inside after a split must therefore have inherited an inside
membership. Conversely, a contraction maps every old inside site to
a site still inside. The merged site can carry partial membership,
but no positive membership can appear outside after the contraction.
These arguments also apply when the event touches the center.

To prove the rate formula, condition on the edge. Uniform orientation
gives conditional mean split source $(b_v+b_x)/2$. The merge source
is its negative. Averaging over events and edges gives the prediction.
The conclusion holds even if the edge weights change at each step,
provided they are chosen from the pre-event graph and are the same
for the two types. For regions with nonzero exposure the sign is
strictly positive at both 80% and 95%.

If the endpoint weights **differ** between event types, write
$u_s$ and $u_m$ for the two expected membership fractions at a split
and merger. The new source has mean $p u_s-(1-p)u_m$. At 95% a
negative result needs $u_m>19u_s$. This is a necessary and sufficient
condition for a negative conditional expectation in this convention.
It is not evidence that local site loss causes acceleration.

### A ball can shrink during a local birth

Start with a star on four sites. Mark one leaf as the center of a
radius-two ball. All four sites are inside. Split that leaf, transferring
its sole connection to the new child. The old hub moves to distance
two and both other leaves to distance three. The ball now has three
sites while the graph has five. The accounting gives **one local
birth, two departures, net change −1**. Contracting the inserted
link reverses the example. No site has crossed a physical surface
in an external space.

[Exact enumeration](check_balance.py) checked 12,162 balls in all
771 graphs, including 220,876 split cases and 66,566 merger cases.
In 1,504 split cases a ball shrank with a positive local source.
In 1,744 merger cases a ball grew with a negative local source.
These are counts of enumerated choices, not probabilities. Both
samplers matched the source formula exactly.

Run `python3 experiments/u003/check_balance.py` from the repository
root on Python 3.12.3, CPU standard library. NAS output is
`experiments/U-003a.01/enumeration.txt`. The result does not require
a persistent material pattern. Interpreting a formation as a physical
sink would require one, an observer clock, and a justified connection
between counting and physical volume.
