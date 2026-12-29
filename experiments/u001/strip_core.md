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

## Numerical protocol after graph verification

Rebuild the graph at each reading and check the exact
distance of the marked hub pair by breadth-first search.
Share the transition implementation of [the strip test](strip_clock.cpp).
Use one fixed boundary watch at the first ear as before.
A buffer failure is any visit to zero before or on the
reading. Do not restart or replace the sample.

1. From a bare triangle at tick 32 require at least eight
   runs and leave $\lfloor r/4\rfloor$ on either side of
   the interval. Record old distance at 32, 64, 128 and
   the current diameter including failed records. Predict
   coverage over 95%, intact buffers over 95% of eligible
   records at 128, mean diameter over three times the
   starting value and mean intact old separation below
   1.5 times its own initial value. Evaluate the last
   two by paired differences, the last on surviving
   intervals only. Also report the original mean upper
   bound on exposure from the initial buffers.
2. As an independent test of what happens **inside**
   a protected region, prepare 41 alternating letters
   (starting with zero) with one letter per run.
   Mark the 13th through 29th hubs with 12 runs at
   either side. Compare at 16 and 64 actual ticks.
   Predict initial separation eight and eventual
   separation at most 16 on protected trials. Expect
   intact mean separation above 14 by tick 64.
   Inspect the middle run with hub 21. For a run of
   initial length one that cannot reach an end, predict
   a broad distribution. At tick $j$, its length $K$
   should obey

$$
\Pr(K>j)=\int_0^\infty
   \left(\frac{t}{1+t}\right)^j
   \frac{t^{j-1}e^{-t}}{(j-1)!}\,dt.
$$

Count a failure of either buffer as false on the left.
The resulting probability can be lower by at most
$2(3/5)^{12}$. Require agreement within that bound plus
four sample errors and the exposure bound plus four
errors for buffer loss. Record measured length spread.
This test concerns degrees. A deterministic local density
law would require more.

Use keys `(75, ID, preparation)` with 0 for a triangle,
1 for the alternating word. Validate on IDs 3156–3163.
Use two independent groups of 2,048 histories per
preparation, IDs 48000–50047 and 50048–52095. Keep
the 32 million change cap. Require all readings.
Use three graph errors for one-sided mean comparisons
and observed coverage for eligibility. No fitting
or conditioning the tail test on continued protection.

## A local distribution without an extra physical time

Until a marked run reaches an end, let $q=K-1$. The
votes affecting length upward, downward and the nominated
end tick are $q+1,q,1$ respectively. The chosen tick
and the local change are disjoint. Other moves can
change all the waiting times. Couple the record to
a reference chain that keeps these odds even after
exposure. One can first decide if any of the three
types occurs and only then sample the type with those
relative weights. A tick that exposes the interval
still counts. Until exposure the chains agree.
Differences on recorded events are bounded by the
exposure probability.

For clarity, derive the distribution using an integral
as a calculation device. No new clock enters any vote.
Start the reference chain at $q=0$. At its $j$th tick
the mass at $q$ is

$$
p_j(q)=\int_0^\infty
  f_q(t)w_j(t)\,dt,\quad
f_q(t)=\frac{t^q}{(1+t)^{q+1}},\qquad
w_j(t)=\frac{e^{-t}t^{j-1}}{(j-1)!}.
$$

Here is a direct discrete verification. With
$p_0(q)=\mathbf 1_{q=0}$ the expected visits to each
state between ticks equal $2(q+1)$ times the probability
of ticking there. The arrivals consist of the starting
mass and the two incoming transitions. Hence the recursion

$$
2(q+1)p_j(q)=p_{j-1}(q)+q\,p_j(q-1)+(q+1)p_j(q+1).
$$

At zero omit the negative subscript. Differentiate
$f_q$ to obtain
$f'_q=qf_{q-1}+(q+1)f_{q+1}-(2q+1)f_q$.
Integrate by parts against $w_j$. At $j=1$ the lower
endpoint contributes the initial mass. At later steps
$w'_j=w_{j-1}-w_j$. This verifies the recursion.
The proposed distribution sums to one by the geometric
sum and repeated integration by parts. Expanding the
recursion over paths of bounded length gives a lower
bound on every nonnegative solution from the actual
paths that have ticked. The chain eventually ticks
almost surely since $q$ grows at most one per step
and the tick probability is $1/(2q+2)$. The path
probabilities also sum to one. Hence the formula is exact.

Summing the geometric tail gives the protocol integral.
The reference mean and variance of $K$ are $1+j$ and
$j^2+3j$, by the first two moments of these same densities.
The integral tends to $e^{-1}$, since under $w_j$ the
ratio $t/j$ has mean one and variance $1/j$. Mean length
can grow substantially even while the old separation
is bounded.

### Verification details

[Reading the graph after every move](check_strip_core.py)
confirmed all hub identities, degrees, adjacency and
one-sided inequalities. The held-out inputs at lengths
7–10 supplied 37,248 changes, 12,048 tested ends and
7,920 equalities. Code and proof frozen at `5b9543b`.
[V-016](../../verification/Universe/Core.lean) checks
the two scalar comparisons, the best worst-case factor
for the two given weights, and the finite stopping bound.
The local graph mapping, occurrence of long chains,
coupling, integral and infinite-time limits are written.

The shared [word sampler](strip_clock.hpp) reproduced
the previous eight validation IDs exactly after extraction.
Breadth-first search matched the hub distance recurrence
on both new preparations on IDs 3156–3163, .18 s on
four CPU workers. Quadrature uses midpoint sums on
$[0,512]$ with two mesh sizes. The discarded gamma tail
at $j\le64$ is at most $2^{64}e^{-256}$ by integrating
$e^{t/2}w_j(t)$ and applying Markov's inequality.

## Results

**The diameter expanded while old hub distances barely
changed.** All 4,096 worlds from a triangle were eligible.
No monitored interval reached an end in either preparation.
Zero events in a finite test cannot establish permanence.
The mean initial upper bounds on exposure from tick 32
were 2.64% and 2.85%.

| First ID | Ticks | Mean diameter | Mean old distance |
| --- | ---: | ---: | ---: |
| 48000 | 32 | 37.64 ± .18 | 18.74 ± .09 |
| 48000 | 64 | 76.56 ± .25 | 19.16 ± .09 |
| 48000 | 128 | 155.41 ± .37 | 19.35 ± .09 |
| 50048 | 32 | 37.35 ± .18 | 18.62 ± .09 |
| 50048 | 64 | 76.44 ± .26 | 19.09 ± .09 |
| 50048 | 128 | 155.12 ± .37 | 19.25 ± .09 |

The mean paired margins in confirmation were 43.07 ± .49
above three times starting diameter and 8.69 ± .05 below
1.5 times starting separation. Errors use 2,048 histories
per cohort. All readings were reached.

In the alternating preparation the separation rose from
8 to 15.77 ± .01 and 15.76 ± .01 of its maximum 16.
At 64 ticks the middle run had length 64.53 ± 1.41 and
65.01 ± 1.49 with standard deviations 63.75 and 67.41.
The fractions above 64 were .365 ± .011 and .369 ± .011
against .368 from the integral. At 16 the fractions were
.360 ± .011 and .372 ± .011 against .369. All forecasts
passed, including the additional .00436 tolerance for
the probability of buffer exposure.

### Reproduction

[Simulator](strip_core.cpp), [analysis](analyze_strip_core.py),
g++-12 and Python 3.12.3. Integer changes and float64
analysis. Production code `ec72aa6`. NAS
`experiments/U-001g.17/`. The groups ran concurrently in
5.49 s each. Triangle histories used 1,862,292,393 and
1,825,248,446 changes. Alternating histories used
588,110,988 and 589,028,539. All tickets were accepted.
From `experiments/u001` run

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-001g.17
mkdir -p "$w"/{bin,validation}
python3 check_strip_core.py 10
g++-12 -std=c++17 -Wall -Wextra -Werror -O3 -fopenmp strip_core.cpp -o "$w/bin/strip_core"
OMP_NUM_THREADS=4 "$w/bin/strip_core" 3156 3164 > "$w/validation/test.csv"
for first in 48000 50048; do
  time OMP_NUM_THREADS=36 "$w/bin/strip_core" "$first" "$((first+2048))" > "$w/$first.csv"
  python3 analyze_strip_core.py "$w/$first.csv" "$first" 2048
done
~~~
