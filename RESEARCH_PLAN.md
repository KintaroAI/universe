# Universe 2.0 research plan

[Current step](AGENTS.md#current-step) · [Model laws](LAWS.md) · [Results and failures](RESEARCH_LOG.md) · [Research objective](README.md)

**Can the same local rules produce an expanding space, the things in it
and the laws an observer would measure?** Start with the quanta, splitting,
merging and possible local feedback in [Universe 2.0 Concept](https://kintaroai.com/blog/2026/02/06/universe-2.0-concept/).
Every extra choice needs a test. A graph, a clock tied to update count,
or a fixed number of quanta per physical volume each adds an assumption.

The immediate goal is a geometry on which a measurement has a consistent
meaning. Eventually we want one model that predicts many independent
observations. Preserve the smallest model that passes each test as a
control for the next one.

## How to compare explanations

Simplicity guides the search. A candidate still has to reproduce the
observations it claims to explain. When comparing two models, use the
same observables, calibration data and independent tests.

1. **List what each model needs.** Include state variables, dimensions,
   rules, adjustable constants, special initial conditions, exceptions
   and choices hidden in the measurement procedure. A single equation
   can hide many independent decisions.
2. **Try removing something.** Pick an assumption and predict what should
   break without it. Repeat the earlier tests. If the simpler model keeps
   the same predictive reach within uncertainty, prefer it for that domain.
3. **Explain the trade.** One new idea may replace several rules or
   account for a new observation. Test that gain on fresh cases and record
   any losses. If each failure needs its own exception, revisit the shared
   assumptions before extending the model again.

For example, [treating a split and a merge as two directions of one change](docs/foundations.md#5-which-principles-can-we-replace)
would simplify the theory if it also explains how the alternatives are
chosen. Keep the existing model as a comparison while testing the idea.

Before changing a principle, consult the [verification index](verification/EVIDENCE.md)
and run `python3 tools/verify.py --without NAME` for the affected
assumption. Recheck the listed claims in the new model. Use the
[verification workflow](verification/README.md) to distinguish
a conjecture, numerical support, a written derivation and a formal
proof. Test agreement with physical observations separately.

## How an attempt advances the project

1. **Ask one question.** Pick the next unresolved claim. State the smallest
   change to the last tested model and what stays fixed. Write a prediction
   and a way it could fail before the run.
2. **Define the measurement.** Specify what an internal observer could
   count, how units are set and which quantities are still simulator
   diagnostics. Keep the desired law out of the update rules, initial
   conditions and instrument definitions.
3. **Derive first where possible.** Seek an invariant, a bound or a small
   counterexample. Use exact cases and a control that should fail to test
   the implementation.
4. **Run a matched comparison.** Vary one assumption at a time. Keep the
   same event schedules where meaningful. Record seeds, environment, sizes,
   ranges, observables and stopping conditions. Estimate uncertainty across
   independent runs, since pairs within one graph can be correlated.
5. **Challenge a positive result.** Freeze the parameters and analysis.
   Predict new seeds, sizes, initial graphs or physical conditions. Remove
   the added assumption and try a simpler explanation. Repeat earlier tests
   that the change could affect.
6. **Record the outcome and choose the next step.** Link the command,
   code, evidence and decision in the [log](RESEARCH_LOG.md). Update the
   [laws register](LAWS.md) if the scope of any claim changed. Move the
   [current step](AGENTS.md#current-step) to one concrete next test.

| Outcome | Decision |
| --- | --- |
| Supported within the stated scope | Preserve the result and run the next independent test. A numerical fit still needs an explanation. |
| Ruled out | Keep the counterexample and retire or narrow that mechanism. Change one assumption the failure implicates. |
| Inconclusive | Identify the missing resolution, scale range or statistical power. Design a discriminating test or leave the question open. |
| Invalid run | Record the faulty control, bug or interrupted run. Mark affected results, fix it and repeat. Draw no physical conclusion. |
| Unexpected pattern | Preserve the original output and use the discovery procedure below. |

A failure can close a question. If a prerequisite is missing, work on its
smallest unresolved part. Later experiments can use artificial fixtures to
test an instrument, with the artificial ingredient clearly labeled.

## U-001 · Geometry

The [volume and thread hypotheses](docs/foundations.md) remain open.
U-001c measures how **node counts** grow with **hop radius**. Interpreting
that slope as a physical dimension requires independent rulers and a
reason to relate counts to volume.

### U-001a Separate node count from distance

Follow fixed pairs during leaf attachment, edge subdivision and contraction.
The [tree experiment](experiments/u001/README.md) showed opposite changes
in separation under identical growth schedules. Keep it as a regression
test. Counting nodes alone cannot establish expansion.

### U-001b Identify which local changes can work

The [single-event proof](experiments/u001/rewrites.md) separates loop
creation from distance growth. Sharing a neighbor creates a cycle.
Transferring a neighbor to the new child can separate an old pair.
Keep sharing alone as a negative control. Test the combination over time.

### U-001c Validate a dimension measurement

Measure $B_x(r)$, the number of vertices within $r$ hops of $x$, including
$x$ itself. Report the full counts and the slope over a doubling of radius,

$$
d_x(r)=\frac{\log B_x(2r)-\log B_x(r)}{\log 2}.
$$

Before using the measurement on a grown graph, implement these controls
in `experiments/u001/`. The following settings define this calibration
attempt. Changes after inspecting results belong to a new logged attempt.

1. Generate periodic grids in one, two and three dimensions with side
   lengths 80 and 160. Use unit links to nearest neighbors along each axis.
   The estimator receives only adjacency and a starting vertex. Generate
   neighbors on demand to avoid building the largest grid in memory.
2. Check breadth-first counts against an independent formula for each
   integer radius $q$ through $2r$. For $2q<L$, where $L$ is side length,

   $$
   B(q)=\sum_{j=0}^{D}2^j \binom{D}{j}\binom{q}{j}.
   $$

   Choose the $j$ nonzero axes, their signs and positive displacements
   summing to at most $q$. Use this known $D$ only for validation.
3. On side 80 use $r=8,12,16$. Freeze the implementation and repeat on
   side 160 at $r=16,24,32$. Include a complete graph of 64 nodes as a
   saturation control. A ball already covering the graph has no usable
   scaling range.
4. **Decision.** Require exact counts, all six slopes per dimension within
   0.20 of the known dimension and an explicit insufficient-range result
   for the saturated control. Report the rows even if one fails. The 0.20
   tolerance is a test of the instrument on these fixtures. It does not
   define physical three-dimensionality.

A pass permits U-001d. A mismatch in counts calls for debugging. Correct
counts with poor slopes call for a finite-size analysis before changing
the estimator. Save the original output and explain any revision.

### U-001d Evolve graphs with and without shared neighbors

Use the same initial graph and paired event sequences for four variants.
In each split sample an oriented edge $(v,x)$ uniformly. Create a child
$w$ connected to $v$ and retain the old marker at $v$.

| Variant | What changes at the old neighbors | Purpose |
| --- | --- | --- |
| Leaf | Keep all links. | No new cycle or longer old distance. |
| Share | Keep all links and also link $w$ to $x$. | A new cycle alone. |
| Transfer | Move the link to $x$ from $v$ to $w$. | Subdivision without a new cycle. |
| Transfer and share | Transfer $x$ and share one other uniformly chosen neighbor of $v$ if available. | Both effects in one local split. |

Contract a uniform edge on a merge. Log how often the fourth variant lacks
a second neighbor. Sampling an edge biases parent choice by degree compared
with uniform vertex sampling in the original leaf pilot. Use the common
sampler for this comparison and test that bias separately.

Start with paths and branched trees at multiple sizes. Record the cycle
count, degree distribution, fraction of coincident markers, distance
ratios by initial separation and distributions of $d_x(r)$ across origins.
Preserve the original pairs, including those that coincide. Freeze sizes,
seeds, stopping times and decision thresholds before comparing results.

**Advance a candidate** only if it sustains growth of old separations
alongside surviving cycles on fresh runs. If there is no usable range
for measuring dimension, report that limitation. If all variants fail,
use the failed observable to choose one change to the split or merge rule.

### U-001e Test emergent geometry at larger scales

Look for a widening interval of radii with dimension near three as system
size increases. Test multiple seeds, starting topologies, marker inheritance
rules and update schedules. Check directional variation and consistency
between origins. A single radius with slope three is insufficient.

Test whether the same scale factor predicts distance growth for held-out
pairs at different separations. Report dimension and expansion separately.
Proceed with any viable geometry as a named model. Reserve claims about
acceleration in physical time until internal clocks exist.

### U-001f Test whether one quantum can generate the starting conditions

Use the [starting conditions strategy](docs/foundations.md#2-how-much-must-exist-at-the-beginning)
as a follow-up to any promising model. Reduce the initial graph to a
linked pair and then a single vertex. The U-001d sampler chooses an edge,
so it cannot act on an isolated vertex. Document how an isolated quantum
can split, including when a merger brings the graph back to one vertex.
Count any extra rule as an assumption.

Record how often each start reaches a chosen size within a fixed event
budget, including stalled runs. At that size, place markers by the same
procedure and compare subsequent growth, cycles and dimension without
retuning. If only a prepared start works, report which structure it
supplied and continue testing what the model can sustain. Keep the
origin question open.

## From geometry to physical laws

These stages retain the experiment IDs from the original discussion.
Each row names a test and the evidence needed to carry its interpretation
forward. The [mathematical notes](docs/derivations.md) specify the
conditional benchmarks for gravity, clocks, energy and light bending.

For U-003 through U-005, use the [clock hypothesis](docs/foundations.md#3-what-does-a-clock-measure)
to distinguish consumption per microscopic tick from consumption per
observable cycle. Label rates per simulation update as diagnostics.
Compare clock counts between shared events and exchange the clocks'
paths before attributing a rate change to motion or gravity.

| Step | Experiment | What would justify advancing the claim |
| --- | --- | --- |
| U-002a · Matter | Define a pattern detector before running unseeded worlds. Track persistence through turnover of the constituent nodes. | Lifetimes and recovery after perturbation exceed matched random controls. Rule out static defects inherited from the starting graph. |
| U-002b · Feedback | Compare uniform rates with one local dependence on the neighborhood. Remove the dependence and repeat. | Specify which structures need feedback. Keep the simpler rule if it predicts the same outcomes. |
| U-003 · Consumption | Track splits, merges, crossings and accumulation in shells around persistent formations and matched empty regions. | Close the count balance and distinguish local consumption from transport. Define volume separately before inferring density. |
| U-004a · Motion | Release dissimilar probes. Measure separation, radial acceleration and flow independently across source sizes. | A calibrated source predicts held-out trajectories. Compare inverse-square behavior with the constant-volume sink and other fitted powers. |
| U-004b · Mass | Measure response to controlled impulses, gravitational source strength and net consumption independently. | One calibration predicts their relationship across structures. Check universality of free fall separately. |
| U-005a · Signals and time | Find repeatable internal processes and propagating disturbances. Compare clocks in relative motion, supported near a source and in free fall. | Different clocks agree after independent speed calibration. Test direction, frame dependence and the effect of the scheduler. Recheck U-001e and U-004 using those clocks. |
| U-005b · Energy and momentum | Infer candidate conserved quantities from collisions. Test rest and moving formations, including opposite and aligned disturbances. | Predict independent collision outcomes and the mass–energy relation without defining energy from the target equation. |
| U-006 · Orbits | Vary initial speed, separation and mass ratio. Measure period, drift and escape. | Predict periods and trajectories with the earlier gravity calibration across new initial conditions. |
| U-007 · Lensing | Send disturbances past isolated formations at different impact parameters. | Predict both the magnitude and scaling of deflection with the same mass and propagation-speed calibration. |
| U-008 · Quantum behavior | Compare single and multiple paths and vary detector arrangements. Measure interference and outcome frequencies. | Predict new configurations and distinguish the result from ordinary stochastic noise and classical wave controls. |
| U-009 · Other interactions | Search for conserved labels, distinct interaction ranges, bound states and scattering patterns. | One candidate mechanism predicts independent force, spectrum or scattering measurements across several formations. |
| U-010 · Cosmology | Revisit expansion, redshift, large-scale structure and strong fields with the same rules. | Compare with independent observations using fixed calibrations. Report residuals, failed regimes and alternatives. |

For U-008, begin with the simplest model that predicts the observations.
Keep [deterministic rules and branching histories](docs/foundations.md#4-is-randomness-fundamental)
as optional comparisons. Specify what each would predict differently
before simulating extra histories.

## Discovery at any step

1. Keep an unexplained residual or invariant with the exact run that
   exposed it. Record which alternatives and parameter ranges were searched.
2. State a candidate law, its units, domain, uncertainty and a prediction
   that could distinguish it from the simplest competing explanation.
3. Reserve fresh conditions before inspecting them. Check finite size,
   graph labeling, measurement definitions, boundaries, precision, random
   seeds and execution order. Seek an independent implementation or proof.
4. Log unsuccessful replications too. A robust pattern may be a new result
   about the model. Before proposing a new law of nature, compare existing
   literature and predict a measurable difference from established physics
   that independent observations could falsify.

## U-001g · Simplify the dynamics after the first measurement tests

A return to geometry is warranted when a clock or signal test
exposes a dependency on link selection. First [check whether the
same local relation can describe both changes](experiments/u001/inverse.md).
Then compare the restricted reverse moves against unrestricted
contractions on the same initial graphs. Account for the cost of
sampling an allowed reverse move, blocked states and any special
boundary cases. Require independent size, distance, dimension,
contact, source and message tests before preferring a new model.
Keep the original uniform rule as a control. A local inverse alone
does not imply a reversible probability law.

### Decision after round two · 29 December 2026 UTC

The [second report](docs/second-iteration.md) compares the
samplers at fixed size, fixed event history and fixed clock
readings. Expansion survived removal of a fitted event coin.
Geometry, material protection, consumption and echo tests
still block a physical interpretation. Requiring sharing
gives a local conservation law and sacrifices the single-site
start. Retain that case as a control. The extra oriented field
has yet to justify its cost.

Next run [U-001g.14](experiments/u001/distinct_moves.md).
Count an identical change of live identities and adjacency
only once, even when two parents could initiate it. Test
the density bound, reversibility and local implementation.
Only after the exact checks should new simulations compare
geometry and the clocks available without a parent label.
If the change has little predictive value, return to U-002b
and test one local feedback rule against the full baseline.
Keep the rate of time and dimension independent observables.

### Decision after round three · 29 December 2026 UTC

The [third report](docs/third-iteration.md) retains uniform
distinct changes from one as the control. The graph can
expand and renewed clocks can agree even while all triangle
families die. The protected rule preserves a prepared strip
with poor turnover. Keep that component for exact controls
on geometry and signaling. No physical matter or gravitational
source has been established.

Unprotected growth preserves many binary loop measurements
even as their local accessibility falls. A positive result
on surviving rank alone cannot advance U-002 to U-003.
[U-005a.25](experiments/u005/return_length.md) will test
whether route length predicts what reaches the same observer
when the labels, ages and growth windows vary. Prioritize
a small counterexample and matched opportunities. Then ask
which behavior remains without the added passive label.

### Decision after round four · 29 December 2026 UTC

The [fourth report](docs/fourth-iteration.md)
separates survival of a distinction, replacement
of its carriers, size of the smallest possible
reading, and an actual message arriving in time.
Even renewed readings can occupy a growing region.
A matched intervention helped short-term recovery
and increased loss of the old distinction. Keep
the material source stage closed.

Ordinary changes and several bounded rate changes
cannot indefinitely confine and continually replace
the best witnesses with bounded near-optimal support.
A different local restriction admits a square that
replaces all sites every four changes. It requires
a starting configuration and can lose its active
choice after a single perturbation. Begin
[U-002b.09](experiments/u002/competition.md)
by asking whether competitors can remove all
representatives, then measure natural supply from
one. Retain ordinary distinct changes as reference.
No new space, time or volume convention has been
introduced.

## Inverse problem · A proton as input

[Round five](docs/fifth-iteration.md) traces the path from a prescribed
source to a prepared loop and a conserved grid source. Continue at the
[wave and tide test](experiments/u004/grid_tides.md).

**29 December 2026 UTC.** Work down from a prescribed source in
parallel with the original aim of building matter out of space.
The [concept article](https://kintaroai.com/blog/2026/02/06/universe-2.0-concept/)
describes a core whose outgoing disturbances consume ordinary
space. Supply the core and ask what its behavior would have to be.
Park [U-002b.09](experiments/u002/competition.md) as a control.
The previous graph results keep their assumptions. A prepared
three-dimensional background, rates per external second, a steady
source and probe kinematics are extra inputs here.

1. **U-003b.** Count creation at launch, conversion, ordinary loss,
   recycling and replenishment. Separate inward flow from changes
   in total inventory. Find the smallest closed cycle with a
   measurable net deficit.
2. **U-004a.** Predict how that deficit spreads. Test a comoving
   tracer and then a freely released probe. Calibrate the strength
   once and challenge it with different radii, masses and two
   centers. Compare spherical calculations with an independent
   local simulation without an imposed radial profile.
3. **U-004b.** Distinguish active emission from passive coupling
   and inertia. Test a proton-count model against composition,
   binding, momentum balance and motion of the source. Check
   energy supply, stochastic recoil and drag where applicable.
4. **U-005 through U-007.** Ask which response of clocks, rulers
   and waves the surviving models would require. Use the same
   source calibration for redshift, orbits and light. Remove
   assumptions one at a time. Distinguish a benchmark built
   backward from independent consequences and measurements.
5. **Return to U-002.** For each survivor list exactly what a
   localized structure must emit, retain and replace. Try to
   supply those functions using only changes of space. Report
   obstacles to doing so, including the properties introduced
   by hand at larger scales.

Keep the coordinates, microscopic count, physical volume,
emitter clock and signal clocks distinct. A source imposed by
hand can test sufficiency and necessity under stated assumptions.
A result in this branch alone cannot establish that such a
proton, or even its surrounding geometry, arises spontaneously.
