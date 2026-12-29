# A square that replaces every corner

**Universe 2.0 · Fourth two-hour iteration · 29 December 2026 UTC**

[Objective](../README.md) · [Original concept](https://kintaroai.com/blog/2026/02/06/universe-2.0-concept/) · [Previous report](third-iteration.md) · [Evidence](../verification/EVIDENCE.md) · [Research log](../RESEARCH_LOG.md)

**Can a structure stay small and active while
all its constituent sites change?** We found
a way to do this on a growing graph. Four changes
replace all four corners of a square. The rule
can identify its next move from links and triangles
alone. We also found why achieving this is difficult
when ordinary growth continues everywhere.

![A square on A, B, C, D moves one corner to E. After four moves its corners are E, F, G, H.](../experiments/u002/tip.png)

The example requires a particular arrangement
to get started and a way for its moves to keep
winning. A single additional leaf at the active
end can stall the construction. There is no
evidence yet for a naturally arising particle,
mass or a gravitational source.

## The experiment behind the question

In the reference model a split subdivides a link
and connects the new site to another neighbor
when possible. A merge has to undo a legal split.
Give each distinct possible new graph on the
current and new identities one vote. Begin with
one site. There is no fitted expansion rate,
preferred direction or coordinate system.

Short loops appear frequently. For example, at
16,384 sites around **58.5% of sites** had
[a locally recognizable square](../experiments/u002/part_trials.md).
At one site, look at the connections among its
neighbors. If the square enters and leaves through
different connected groups, it cannot be filled
in with triangles. Pooling these tests found
every independent unfilled loop dimension in
4,096 snapshots. A [seven-site counterexample](../experiments/u002/parts.md)
shows the test can miss information in other
graphs.

To ask if a later square is still revealing
something about the original, we also use a
diagnostic. Mark a link of the original square
that lies in no triangle. A walk reads the mark
if it crosses marked links an odd number of times.
As the graph changes we carry this binary label
by a fixed consistency rule. Mergers that would
make a triangle odd can destroy the distinction.
The mark changes no probabilities. It is a way
of comparing readings across a history. The model
has yet to supply its own memory or means of
making these measurements.

## A loop can change identity under a shortcut

Follow an actual circuit through insertions and
small changes around triangles. One convention
stops when a new link cuts across it or when a
single site touches all its corners. Under the
ordinary rule [each such trajectory eventually
ends with probability one](../experiments/u002/extinction.md),
even if allowed to grow without a length limit.
The finite bound on mean lifetime in a calibrated
clock is too large to estimate a practical
lifetime. The stopping convention matters.

A shortcut can instead divide the circuit into
smaller pieces. Discard triangles and pieces filled
by a common hub. Add the binary readings of
the remaining pieces modulo two. Every interior
shortcut is counted twice and cancels. As a result
the [combined reading](../experiments/u002/fan_repair.md)
matches the original on **every** surviving old
assignment. Sometimes no single piece suffices.

| Rule for following the same square | First 4,096 worlds | Second 4,096 |
| --- | ---: | ---: |
| Stop at a shortcut | 52.76% | 53.42% |
| Remove triangular detours only | 80.27% | 80.98% |
| Keep every eligible piece | 95.00% | 95.75% |

These are [survival rates after 1,024-fold growth](../experiments/u002/fan_trials.md#results)
on identical graph histories within each group.
The family occupied about 70 sites on average.
Of 7,803 worlds with a nonzero original response,
four required combining several pieces to reproduce
it. Many extra pieces revealed nothing about the
old assignments.

## A static reading can move onto new sites and become hard to reach

We allowed a search for the best circuit anywhere
in the graph. One result has a simple form. If
the shortest detecting walk has length $g$, the
smallest possible radius of a ball containing
a reading and the smallest possible diameter of
a reading set **both equal** $\lfloor g/2\rfloor$.
A shortcut strictly shorter than both arcs of
a shortest detecting circuit would give a smaller
detecting walk. Thus it keeps every distance of
an ordinary polygon. The [ball proof](../experiments/u002/ball.md)
also handles observers off the circuit.

In a [new comparison of 4,096 worlds](../experiments/u002/ball_trials.md#results),
3,848 retained the chosen mark after 1,024-fold
growth. Among those survivors,

- **3,809** had a detecting circuit made entirely
  of sites born after detection.
- **751** had replaced all the sites in the
  particular family we were following.
- **10** allowed a reading anywhere within
  four links of a center, even with old sites
  included.

![Readings on new sites rise toward 100% of surviving worlds while readings within four links fall toward zero. The minimum radius rises from two to about twelve.](../experiments/u002/ball_trials.png)

Removing access to the old sites still had a
cost. About 72% could attain the original optimum
length on new sites alone. Removing the same
number of sites chosen at random left about
98% able to do so. The old-distance multiplier
1.486 predicted the mean minimum radius to within
the registered 10% score over the last quadrupling.
It failed to predict the perimeter of a tracked
family.

### What about an actual message?

Even the shortest possible walk may never be
usable in the right order. In a separate
[all-site broadcast test](../experiments/u005/observer_map.md#results),
only **five of 978 worlds** with the sign still
present at 256 times detection size had even
one successful reader by the next quadrupling.
The twenty successes across more than 16 million
launch sites were individually replayed.

The [matched observer tests](../experiments/u005/paired_returns.md)
showed why length alone misses part of the effect.
For different signs of equal return length, the
one with more shortest walks had a 7.72 and
8.68 percentage point advantage in the first
size comparison. Matching length and count met
the five-point average margin. The outcomes on
individual histories still differed. A separate
[causal calculation](../experiments/u005/return_bound.md)
found that remote erasures can advance a message
relative to its starting distance. A local tick
count by itself sets no deterministic speed.

## A quicker repair can cost information

We lengthened every detecting square through
the same marked side. One intervention made
a legal split including a third connection.
The other inserted the same site without this
extra connection. Both made the shortest
reading five links long. Both then evolved
under the ordinary rule.

The extra connection always supplied at least
one more immediate route back to four. The
[total number of possible changes](../experiments/u002/stretch.md)
can also increase enough to lower the probability
per update. We found a seven-site example.

In [123,737 matched pairs](../experiments/u002/stretch_trials.md#results)
from natural starts, the extra link increased
the fraction ever returning to four by **4.76
and 4.50 percentage points** by fourfold growth.
The five-point target failed. Direct reversals
explained less than half the observed increase.
By 64-fold growth the extra link had **reduced**
sign survival by .22 and .18 points. Across
both treatments and groups just five cases still
had a reading of length four entirely on sites
born after the injury.

The mechanism has a simple constraint. Loss is
impossible while the shortest detecting length
exceeds four. A return to four reopens the
possibility of destruction. This helps explain
why maximizing the number of early repairs
would be an unreliable design goal.

## How much feedback would be needed?

Let $h$ count sites on all detecting circuits
at most one link longer than the current best.
[Under ordinary growth](../experiments/u002/reselect.md),
if the old distinction survives indefinitely,
$h$ must reach arbitrarily large values almost
surely. A longer minimum and a larger choice of
readers can both cause this. We have not proved
the minimum length itself tends to infinity
when erasures are allowed.

A [stronger test of changing the rates](../experiments/u002/weights.md)
allows arbitrary suppression of erasures. Give
every subdivision at least the reciprocal of its
acting site's degree in weight, and limit the
weights of slides and erasures by a fixed bound.
If $h$ remains bounded on indefinite survival,
the whole set of shortest witnesses must eventually
stop changing almost surely. The proof counts
actual replacements, even if a clock elsewhere
is unreliable.

The illustrated [moving square](../experiments/u002/weights.md#a-compact-moving-square-when-some-births-are-forbidden)
sidesteps that result by prohibiting competing
moves. It has exactly eight near-optimal sites.
We then [removed the need for the entire strip](../experiments/u002/continuation.md)
from the existence proof. A five-site configuration
suffices for an allowed split to supply its own
next opportunity. Another eligible action can
interrupt that particular continuation. This
distinction is the next test.

## Where to resume

[U-002b.09](../experiments/u002/competition.md)
will first test whether interference can remove
all equivalent readings, then measure how often
the initiating pattern forms in ordinary growth
from one. Keep the deterministic strip as a
positive control. A particle interpretation would
require spontaneous formation, persistence through
turnover, recovery under disturbance and a measurable
effect on the surroundings.

This round used one independent review and both
GPUs. The [register](../verification/EVIDENCE.md)
now has 108 model results with 115 checked Lean
declarations. The graph enumeration, mathematical
arguments, formal statements and simulations have
different scopes. No observational law of physics
has been recovered yet.
