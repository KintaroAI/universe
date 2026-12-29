# What follows from letting a split run backward?

**Universe 2.0 · Second two-hour iteration · 28–29 December 2026 UTC**

[Objective](../README.md) · [Original concept](https://kintaroai.com/blog/2026/02/06/universe-2.0-concept/) · [First report](first-iteration.md) · [Evidence](../verification/EVIDENCE.md) · [Research log](../RESEARCH_LOG.md)

**The model can generate expansion without choosing a high
split probability in advance.** The decisive choice is which
changes are allowed and how often each is counted. In one
simple version about 95.17% of changes were splits. Its
geometry still depended strongly on how the graph began.

We also found an exact local conservation law. It holds when
every split shares a neighbor, which prevents an isolated
site from starting the process. No tested version has recovered
three-dimensional space, reliable signal timing, persistent
matter or a gravitational source. The results below describe
the graph model. No law has yet passed a physical comparison.

## The rule we changed

A site transfers a link to its new child. The child also joins
the parent and one other neighbor of that parent when available.
A merger is allowed only if a split could recreate the previous
links. A lone site can split into a pair. A site with one
neighbor can transfer its only link without sharing.

The [pilot](first-iteration.md) supplied a 95% split probability
to sustain expansion. This time we began with a fair coin.
An impossible merger leaves the graph unchanged. Since a split
can always proceed, growth follows even with fair proposals.
From one site the [expected population](../verification/population.md)
after $t$ attempts is at least $1+t/6$. This counts attempts,
including rejected proposals. An observer has no access to
that counter by assumption.

In [256 matched trials](../experiments/u001/fair.md) spanning
the original comparison and a fresh replication, every inverse
history reached 65,536 sites within budget. No unrestricted
fair history reached 4,096. Old distances [continued to grow](../experiments/u001/fair_scale.md)
to roughly six times their starting value at a million sites.

**Where a merger occurs matters.** We [replayed the same
schedule](../experiments/u001/locations.md), preserving population
after every attempt and assigning successful mergers to uniform
links. Old distances grew **3.522-fold versus 1.162-fold** in the
confirmation comparison at 65,536. The inverse restriction
steered mergers away from many shortest routes. Even so, a
[reachable graph at 127 sites](../experiments/u001/inverse_drift.md)
has positive expected population growth and negative expected
distance change.

## Reachability, probability and conservation

With the full boundary rules, **every finite connected simple
graph can be reached from one site**. A split and a different
legal merger let us move the end of a link. Repeated moves
build any target on $n$ sites while never exceeding $n+4$ sites.
Complete graphs for $n\ge3$ need all four spare sites. Even
the triangle requires a temporary population of seven.

![A two-step legal move turns a star into a path. Signed site counts change locally and keep the total at ten.](../experiments/u001/slide.png)

The [construction](../experiments/u001/reachability.md) gives
a possible history. Its probability may be tiny. Among five
supplied starts of size 127, only the path can occur at first
arrival. A further consequence is that **every exactly conserved
quantity computed solely from the current unmarked shape is
constant** under the full moves.

Remove the special splits without sharing and their inverses.
Write $n$ for sites, $m$ for links and $k_v$ for the number
of neighbors of site $v$. The [restricted rule](../experiments/u005/charge.md)
now conserves

$$
q_v=4-k_v,\qquad Q=\sum_v q_v=4n-2m.
$$

A shared neighbor gains one link and loses one unit. The child
has three neighbors and receives that unit. Reversing the move
sends it back. This accounts for the change inside any fixed
set by transfers across its boundary. The count also classifies
which shapes can turn into one another. Within a specified
family of local sums the expression is unique up to scale.

The [growth forecasts survived](../experiments/u001/ordinary.md)
from supplied three-site paths, triangles and complete five-site
graphs. The price is a prepared beginning. A singleton or pair
has no move. Restoring either kind of exceptional split adds
two units. No evidence identifies this signed count with
electric charge, mass or energy.

## The cost of choosing a probability law

Allowing a move to run backward does not specify its probability.
One [cycle through four shapes](../experiments/u001/balance.md)
was 6/5 as likely as its reverse under the original coin.
Two alternatives satisfy detailed balance on shapes. Their
weights have infinite total mass without a size ceiling.

- **Matched neighbor** keeps the fair coin and tests the
  sharing choice in both directions.
- **Uniform legal** gives one vote to each complete legal
  change, including the choice of parent. It needs no event coin.

In [confirmation](../experiments/u001/balanced_growth.md),
64 graphs per rule grew from one site. Mark all sites at 127
and compare the sum of their pairwise distances at 1,048,576
with its value at placement. Marks follow a surviving endpoint
on merger. Current distances use a separate sample of live sites.

| Rule | Splits among changes | Old distance factor | Current mean hops |
| --- | ---: | ---: | ---: |
| Original inverse | 82.51% | 6.075 ± .041 | 43.62 |
| Matched neighbor | 93.38% | 7.532 ± .043 | 51.71 |
| Uniform legal | 95.17% | 12.786 ± .061 | 68.90 |

Errors are one standard error across histories. Different
starting separations grew by different proportions. Uniform
legal moves amplified initially adjacent distances 25.11-fold
and distances of 8–15 hops only 10.41-fold.

[Counting choices](../experiments/u001/branch_bias.md) forces
at least $10/11$ splits under uniform legal sampling when mean
degree is at least four. This bound is sharp. For sparser
graphs the exact inequality includes a correction. The
observed 95.17% is a finite prediction for particular starts.

![Six preparations give similar split fractions. Current distances differ sixfold from star to path.](../experiments/u001/preparation.png)

The [star missed the cumulative forecast](../experiments/u001/starts.md).
Even where local event rates look similar, preparation matters.
Starting with a path gave 288.5 hops between current sites
on average, compared with 48.0 for a star.

## Two independent checks of dimension

Count sites within each radius and measure how that count
changes as the radius doubles. Separately, let a walker stay
or move at random and measure how often it returns to its
starting point as the number of steps doubles.

![Neighborhood estimates pass through three at some radii. Walk slopes remain close to two. Neither gives a sustained interval at three.](../experiments/u001/inverse_diffusion.png)

Across [6,442,450,944 walks](../experiments/u001/inverse_diffusion.md)
and three graph sizes, no tested time or radius met all the
criteria for dimension three. The neutral arm requires sharing
and starts from five fully connected sites. A predicted sign
also failed. Despite greater typical separations, uniform
graphs had fewer returns at 64 steps than original graphs.
The return slopes alone do not establish two-dimensional space.

## What an observer could measure

| Question | Evidence and limit |
| --- | --- |
| Can interactions time expansion? | A [transfer clock](../experiments/u005/transfer_clock.md) predicted about 1.88-fold growth over two mean ticks. Roughly one in seven individual watches still read zero. [Matched neighbors](../experiments/u005/branch_clock.md) passed both clock and distance forecasts over three quadruplings. |
| Does a reply measure distance? | At four hops, [3,027 of 4,096](../experiments/u005/size_echo.md) requests arrived in original confirmation by 16,384 sites. Only 230 distinct replies returned. No tested echo ruler passed. An [arbitrarily distant echo](../experiments/u005/fair_echo.md) can precede a sender's first transfer tick. |
| Can a triangle behave like matter? | A [replacement bound](../experiments/u002/inverse_turnover.md) limits full turnover under uniform choices to 10% plus a boundary term. Only 57 of [393,216 tracks](../experiments/u002/inverse_support.md) were still present with all three roles replaced at the last crossing. No matched survival, turnover or repair benefit passed. |
| Can a preselected region consume space? | Both the [shared loss](../experiments/u003/local.md) and [identity](../experiments/u003/lineage.md) calculations give positive expected local production in their stated regimes. These counts leave open motion across a boundary and other volume conventions. |

## Does the conserved count produce a field?

A [static field](../experiments/u005/flux.md) carrying at most
one unit per link may satisfy the signed count on a neutral
graph. Pure splits preserve this possibility. One legal
inverse can triple the minimum capacity. In both samples
53 of 64 mixed graphs at 65,536 sites needed more than one.

Storing [two outgoing arrows per site](../experiments/u005/orientation.md)
enforces unit capacity but changes the model. Two assignments
on one seven-site shape admit one and four inverses respectively.
The split fraction rose to 96.11% with no improvement in
the dimension test.

If signals must also follow those arrows, about 1.3% of pairs
lack [paths both ways](../experiments/u005/arrow_paths.md)
on a frozen million-site graph. Among the small subset with
no incoming link at 16,384, [10.72% and 12.98%](../experiments/u005/arrow_wait.md)
were still waiting for a first one after 64-fold growth. An
incoming link is only a prerequisite for a message.

## Decision and reproducibility

Keep the unmarked model as the baseline and the arrows as a
comparison. Next [count distinct adjacency changes](../experiments/u001/distinct_moves.md).
Two different parent choices can make identical links. We
want to know how much of the observed birth bias depends
on counting such a change twice.

The [register](../verification/EVIDENCE.md) adds L-020 through
L-044. Ten of these entries contain a scoped Lean result,
ten have written derivations and five are numerical. The
[verification guide](../verification/README.md) describes
the 34 declarations checked across the whole project, symbolic
tests, graph replays and CPU controls. The proofs cover their
stated mathematical assumptions. The CPU and GPU comparisons
check implementations separately.

The RTX 3090 and 4090 reproduced CPU controls before the large
runs. The [log](../RESEARCH_LOG.md) links predictions, failures,
raw data locations and reproduction commands. Each figure's
generator is linked from its corresponding study.
