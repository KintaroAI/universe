# U-001g.17 · Do old sites separate in a growing strip?

## Protocol before testing

In a [prepared strip](strip_geometry.md) the mean diameter
grows linearly in boundary ticks. The two ears are very
special sites. Check whether the old interior recedes
at the same rate.

Use the [word reduction](../u002/strip.md). A run is a
maximal sequence of replacements on the same side.
Call the unchanged endpoint during a run its hub.

1. Predict one distinct site of degree $k+3$ per run of
   length $k$. These should be exactly the sites of degree
   at least four. The hubs of successive runs should be
   adjacent. Insertions and erasures inside a run should
   change its length without changing the hub while the
   run exists. An end run of length one can disappear.
   Check exact output identities, including the two
   outermost runs, on every input word through length six.
   Freeze the proof and program before lengths 7–10.
2. Select an interval of consecutive hubs with $l>0$
   runs strictly to the left and $r>0$ strictly to the
   right. Predict that the probability of **ever** losing
   either entire buffer is at most
   $(3/5)^l+(3/5)^r$. Use the one-end weight $(3/5)^d$
   for a buffer of $d$ runs ending in a single letter,
   and $13/15$ times that value for a longer end run.
   Charge one on first exposure. Verify the conditional
   inequalities directly on the words and check the finite
   probability argument in Lean. If this holds, seek a
   consequence for the existence of arbitrarily long chains
   of old neighboring sites despite unbounded diameter.
3. For finite comparisons mark hubs at an actual boundary
   tick. Check the old marks against current diameter
   and the same clock at later readings. Include visits
   to a buffer boundary as failures even if the marks
   survive. Freeze sample, seeds and forecast before
   inspecting trial values. No claims about the one-site
   start without separate tests.

## A permanently bounded old distance

In the [front construction](../u002/strip.md) the fixed
endpoint of a run of $k$ letters sees the $k+1$ successive
positions on the changing side. It has one further neighbor
on each side of these faces, from entry and exit or from
an ear. Thus its degree is $k+3$. A vertex can remain
fixed through only one run. Once replaced it never enters
another front in the static construction. The other sites
have degree two or three. At a change of side the two
consecutive hubs are the front endpoints, so they are
adjacent. A duplication retains the opposite hub. The
reverse erasure has the same property unless it removes
the last letter of an end run. Only an insertion at an
end can make a new hub.

For hubs with indices $i<j$, separation is between
$\lceil(j-i)/2\rceil$ and $j-i$. Use the line of hubs
with unit steps, adding a two-position jump over each
intermediate run of length one. This gives the **exact**
distance. The changing side of each run goes from the
previous hub to the next, with the corresponding one-sided
version at the ends. A single step on that side links
the two neighbors of the run directly. In a longer run
a path across its changing side costs at least two,
already available through the hub. Map its non-hubs
to its hub and the ears to the respective end hubs.
Every adjacent pair maps to equal or adjacent sites
of this line with jumps. This gives the lower comparison
to the subgraph, and inclusion gives the reverse one.
A shortest path on the line with jumps can be increasing.
At a strict local extremum the two neighbors are equal
or at most one step apart and bypass it.

### Risk at one end

Consider $d>0$ full runs between an endpoint of the
chosen interval and the end of the strip. Let
$\rho=3/5$, $u=13/15$. Until either buffer disappears,
assign this end weight $\rho^d$ if the outermost run
has length one, $u\rho^d$ otherwise. Charge one at
exposure on that side. In vote units, divide comparisons
by $\rho^d$.

- A singleton end has an opposite insertion that adds
  one run, one deletion that loses a run and two changes
  extending it to length two. Their total new weight
  is at most $\rho+1/\rho+2u=4$. This includes $d=1$.
- A longer end gets a new singleton at rate one in
  vote units. Only length two can shorten to one and
  has exactly two such votes. Thus $\rho+2=3u$ is
  sufficient. At greater lengths only the insertion
  changes the weight and $\rho<u$.

Other changes leave this score fixed. The two ends
have separate votes while both buffers are positive.
Stop both scores at first exposure or a finite cutoff.
Their sum cannot increase in conditional mean, and
is at least one on exposure. Let the cutoff increase.
Its initial value is at most $\rho^l+\rho^r$. Within
the surviving interval old hubs retain their identities,
order and consecutive links. No global growth outside
that interval can increase their mutual distance beyond
the initial index difference.

### Do such intervals form?

Every finite run count is eventually reached almost
surely from a triangle. The accumulated one-vote rate
diverges by the [strip proof](../u002/strip.md).
Wait for votes on the two ends. Include the three
triangle births when at that boundary. There are at
most six designated votes and always at least one
that starts a word, lengthens the list by an opposite
insertion, or takes the triangle to the diamond.
The next end vote has conditional probability at least
$1/6$ to make the desired change, by summing over the
waiting histories. Other moves cannot change the run
count. For a target $h$, a block of $h+1$ such choices
therefore has uniformly positive probability of reaching
it. Repeated blocks prove the claim.

Fix any desired interval length $a$. At first arrival
at $2d+a$ runs take its middle $a$ hubs. The probability
that **no** permanent chain of length $a$ ever forms
is at most $2\rho^d$ for every $d>0$, hence zero.
Intersect over all $a$. Almost surely arbitrarily long
permanent chains occur. This does not designate in
advance the particular sites that will last. These
chains retain old identities, so they cannot serve as
evidence of full constituent turnover.

## Checks before confirmation

The initial script compared the number of faces with
a function of the edge count and accepted zero outputs.
Corrected the filter to $T=n-2$ and added minimum coverage
assertions. Through length six all nontrivial one-end
inequalities then passed including tight cases. Keep
the empty result as a failed coverage check.
