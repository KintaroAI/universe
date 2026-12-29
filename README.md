# Universe 2.0

[Current step](AGENTS.md#current-step) · [Research plan](RESEARCH_PLAN.md) · [Laws and limits](LAWS.md) · [Research log](RESEARCH_LOG.md)

## Research objective

**How few independent assumptions do we need to recover known physics?**

We want to find the smallest set of rules that can produce a universe with
measurable distances, clocks, matter and interactions. We will derive the
consequences of those rules, simulate them, and compare what an observer inside
the model could measure with established physical laws. The same rules should
explain many phenomena without changing parameters for each one.

Our first hypothesis is that the local behavior of quanta of space can
do this. Every part of that hypothesis is open to replacement. Ideally,
one principle would explain several things we currently assume separately.
We [compare proposals](RESEARCH_PLAN.md#how-to-compare-explanations) by
what they predict and how much we had to supply to get there.

The starting point is Baraban’s [Universe 2.0 Concept](https://kintaroai.com/blog/2026/02/06/universe-2.0-concept/)
and the December 2026 discussion in `Universe-2.0-Chat.pdf`. The derivations
reconstruct the arguments from that discussion and identify which steps
still need a physical explanation.

The [three-page brief](#rebuild-the-research-brief) covers the original
proposal and pilot. See the [derivations](docs/derivations.md) for the
hourglass, gravity and clock arguments. Contributors can pick up the
next experiment from [AGENTS.md](AGENTS.md).

## Can a wrapped source produce gravity?

[The fifth study](docs/fifth-iteration.md) starts with an emitter, tests its
inflow against free fall and gravitational waves, and works back to a loop
that can remove sites. It includes the field and detector measurements.

## Continue the research

In a Codex session opened in this repository, say **iterate for the next
2 hours** to resume the [current step](AGENTS.md#current-step). The
[iteration procedure](docs/iterations.md) covers delegation, compute,
quota measurement, checkpoints and the end-of-session report.

## Check the mathematics

The [verification index](verification/EVIDENCE.md) tracks assumptions,
dependencies and evidence for each law. The first [Lean audit](verification/pilot.md)
covers the successful-event count, local inverse criterion and the
fair-coin growth bound. Z3 and SymPy check selected counterexamples,
identities and units. See the [setup and reproduction steps](verification/README.md).

~~~sh
.venv/bin/python tools/verify.py --replay
python3 tools/verify.py --without accepted
~~~

## Starting principles

1. **Space is the only constituent.** Its quanta constitute space itself. They have no positions in an external container.
2. **A quantum can split** into two quanta of the same kind.
3. **Two neighboring quanta can merge** into one.
4. **Local arrangements can affect the probabilities** of splitting and merging. Start with uniform probabilities to see which observations actually require this feedback.

These are proposals. They leave open what makes two quanta neighbors, how
connections change, and how events are ordered. A graph is one way to make
those choices precise. A slight excess of splits, a fixed volume per quantum,
and a universal microscopic speed are all additional assumptions to test.

## The central test

The idea we want to test is that one process explains both expansion and
gravity. A surplus of splits could increase distances across the vacuum.
A persistent pattern that favors nearby mergers could shorten distances
around it. Such a pattern would be a candidate for matter. Its internal
cycles might also supply a clock.

Suppose a pattern survives while its constituent quanta turn over. Does it
consume more space than the surrounding vacuum? Do two such patterns approach
each other? Does the pattern that is harder to accelerate also produce a
stronger gravitational field?

Measure **inertia** from the response to a controlled impulse, **gravitational
source strength** from the motion of distant probes, and **consumption** from
local event counts. Test whether one calibration predicts the relationships
across patterns of different sizes and internal structures. Independently,
check whether different probes fall alike in the same field. Defining all
three quantities by the same count would make the test circular.

## What counts as a derivation

- **State every extra assumption.** Record the initial geometry, update rule, free parameters, measurement conventions and boundary conditions. Remove each extra rule in turn and repeat the test.
- **Keep target laws out of the dynamics.** Applying an inverse-square force between nodes would build gravity into the result. Use Newton’s and Einstein’s equations as independent benchmarks.
- **Define measurements independently.** A simulation step orders events. A physical clock requires a repeatable process inside the model. Likewise, a growing node count alone says little about distance.
- **Separate predictions from fits.** Record what fixes the units and parameters. Test new sizes, seeds, source strengths and distances without retuning. Report uncertainty, the range of agreement and failed cases.
- **Show the reasoning.** A numerical match is evidence for a particular model. For a derivation, explain how the microscopic rules imply the relation, under which approximations, and where it breaks down.

## Simulation program

The first seven questions follow page 11 of the transcript. Each experiment
has an observable that could contradict the proposed explanation.

| ID | Question | What to measure |
| --- | --- | --- |
| [U-001](experiments/u001/README.md) | Can space expand and become effectively three-dimensional? | Follow marked pairs, compare fractional growth across distances, and estimate dimension from how neighborhoods grow with radius. |
| U-002 | Can matter form spontaneously? | Measure pattern lifetimes and recovery after perturbations against a vacuum with the same average event rates. |
| U-003 | Do persistent patterns act as sinks? | Count excess merges and splits in shells, track crossings, and measure how distances to passive probes change. |
| U-004 | Can the same rules produce gravity? | Fit the radial dependence of flow and probe acceleration independently. Test the source-mass dependence and compare different probe compositions. |
| U-005 | Can internal processes keep relativistic time? | Compare several clocks at rest, in motion, held near a source and in free fall. Measure signal speed separately. |
| U-006 | Can two formations orbit? | Vary separation and initial motion. Track orbital period, stability and drift without adding a binding force. |
| U-007 | Do propagating disturbances bend near matter? | Measure far-field deflection versus impact parameter and source strength using the calibration from U-004 and U-005. |

The longer-term goal includes conservation of energy and momentum, the
mass–energy relation, relativistic symmetry, quantum interference and
measurement statistics, and the interactions of particle physics. Each needs
its own quantitative tests. For example, random splitting and merging alone
would give us fluctuations. We would still need to explain interference and
the probabilities of detector outcomes.

## What we have learned

**[Fourth iteration report with figures](docs/fourth-iteration.md)** · 29 December 2026 UTC

A [local rule](experiments/u002/continuation.md) can replace
all four corners of a square in four changes while keeping
the same loop reading. A competing choice can interrupt it.
The next test asks [how often this begins naturally and
whether it can continue](experiments/u002/competition.md).

![A prepared square replaces all its corners over four local changes.](experiments/u002/tip.png)

Under ordinary growth the distinction can last even
as its smallest possible reading region expands. After
1,024-fold growth, [3,809 of 3,848 surviving signals](experiments/u002/ball_trials.md#results)
could still be read using entirely new sites. Just ten
could be read anywhere within four links of a center.
A [matched perturbation](experiments/u002/stretch_trials.md#results)
helped early recovery and reduced later survival.
The moving square remains a controlled construction.

**[Third iteration report with figures](docs/third-iteration.md)** · 29 December 2026 UTC

A growing network can keep information in its loops while
making it hard to measure locally. In [1,395 matched trials](experiments/u005/same_record.md)
with two surviving test labels, the same observer read the
fresh local one **670 times** and the old one **four times**.
The experiment supplied the labels. We still need to explain
how matter could form and maintain its own structure.

Counting each possible change once gave [sharp growth bounds](verification/distinct.md).
[Local clocks](experiments/u005/unbounded.md) can keep ticking
and agree in the long run. Yet in a [prepared geometry](experiments/u005/strip_relay.md)
two sites can remain neighbors without exchanging a message.
The [following experiment](experiments/u005/return_length.md)
tested how well routes on a snapshot predict communication.

**[Second iteration report with figures](docs/second-iteration.md)** · 28–29 December 2026 UTC

We removed the preset preference for splitting. Sampling
complete legal moves from a one-site start produced about
**95.17% splits** by a million sites. Changing which mergers
succeeded had a large effect even with the same population
at every step. Neither neighborhood growth nor random walks
gave a sustained three-dimensional interval.

[Every connected shape is reachable](experiments/u001/reachability.md)
with at most four spare sites. Requiring a shared neighbor at
every split gives an [exact local conservation law](experiments/u005/charge.md)
for four minus the number of neighbors, but that rule needs
a prepared beginning. This motivated the [third round's test](experiments/u001/distinct_moves.md)
of how growth changes if two choices that produce identical
links count only once.

**[First iteration report with figures](docs/first-iteration.md)** · 28 December 2026

We derived a way to predict average expansion from the links of
a graph and tested where it fails. We also found limits on
[local clocks](experiments/u005/race.md) and
[message exchange](experiments/u005/echo.md). The tests have
yet to recover a physical law, persistent matter or a gravitational
source. This led to the [fair proposal test](experiments/u001/fair.md)
in the second iteration.

In the [U-001 pilot](experiments/u001/README.md) at 60% split probability,
both graphs grew from 63 to about 75 nodes on average. Across identical
event sequences, attaching a new neighbor reduced mean distance between original
markers by **30%**. Inserting a node between neighbors increased it by
**19%**. The tree model explains why connectivity matters. Whether three
dimensions can emerge remains open.

A [second test](experiments/u001/rewrites.md) explains why adding loops
alone cannot solve the problem. A new node can share a neighbor with its
parent and form a triangle while **every old separation stays fixed**.
Transferring a link to the new node can increase an old distance. We proved
the one-event bounds and verified them on all 771 connected labeled
graphs with two through five vertices.

We then derived an [exact distance law for graphs with loops](experiments/u001/drift.md)
and tested [four split rules in 6,144 simulations](experiments/u001/dynamics.md#results).
Only transfer with sharing sustained both growth of old distances and
cycles at the tested sizes. At 95% splitting, mean separation grew by
58% on a 511-site path and 115% on a binary tree of the same size in
the confirmation runs. The factor also varied by separation.

At [a million sites](experiments/u001/scale.md#results) the 80%
result reversed. At 95% a graph [grown from one quantum](experiments/u001/origin.md#results)
increased the separation of markers placed at 127 sites by a factor
of 5.43. A singleton required one extra rule allowing it to split
without a neighbor. None of these trials produced a sustained range
of three-dimensional neighborhood growth.

Reproduce the first two checks with Python 3.8 or newer using only the standard library.

```sh
python3 experiments/u001/geometry.py
python3 experiments/u001/check_rewrites.py
```

## Data storage

Store large data, binaries and image collections on the NAS under
`/data/universe/`. Use `experiments/<attempt-id>/` within that directory
for simulation outputs. Keep code, configuration, seeds and compact
summaries in Git. A small selection of illustrative figures embedded in
Markdown belongs alongside the report. For external inputs, record their
location and version. See the [storage instructions](AGENTS.md#data-storage).

### Rebuild the research brief

The [Typst source](docs/research-objective.typ) and [build script](tools/build_brief.py)
generate `/data/universe/docs/research-objective.pdf`. Use Python 3.9+
with Noto Sans and Noto Serif installed. The pilot simulations
use only the Python standard library. Larger experiments
document their own Python, C++ and CUDA requirements alongside
the results.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install typst==0.15.2
.venv/bin/python tools/build_brief.py
```

On a machine without the NAS, supply an output path outside the checkout,
for example `.venv/bin/python tools/build_brief.py /tmp/research-objective.pdf`.
