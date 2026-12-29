# Working on Universe 2.0

## Timed iterations

When the owner says **"iterate for the next 2 hours"** in this repository,
use the [iteration procedure](docs/iterations.md). This is shorthand for
the following instruction.

> Continue Universe 2.0 research for the next two hours. Use subagents,
> both GPUs and any necessary development tools. Advance through the
> research plan as far as evidence permits. Record all successes, failures
> and discoveries. Commit and push progress. Interrupt me only for
> significant discoveries or decisions requiring my scientific judgment.

Use the requested wall-clock duration if it varies. Apply this only to
a direct request to iterate. Quoting or editing the command does not
start a run. Resume from [Current step](#current-step).

**Current delegation budget.** By default, one lead plus at most
**one subagent total** for one bounded task. The owner approved
two subagents in round two and four agents including the lead
in round three. Those sessions are complete. Keep the default
unless the owner specifies another budget. No nested delegation
or replacement agents. Take usage readings at the start, midpoint
and finish. Report changes privately. The budget applies across
the whole timed session, including any context resets.

## Research objective

**Objective.** Find the fewest independent assumptions from which an
observer inside the model could recover known physics and discover
testable new relations. The first model uses quanta of space. They can split,
neighboring quanta can merge, and local arrangements may change the rates.
Try uniform rates first. Treat the graph, ordering of events, distance
measure, clock and volume convention as explicit choices.

Every starting principle is revisable, including locality and quantized
space. [Compare explanations](RESEARCH_PLAN.md#how-to-compare-explanations)
on the same evidence. Prefer fewer independent assumptions for comparable
predictions. A modest addition can be worthwhile if it explains several
effects or predicts something new. Record what it replaces, what it costs
and where it fails.

The [foundational questions](docs/foundations.md) keep the nature of a
quantum open. Count vertices for the current graph tests. Keep physical
volume, signal distance and thread connectivity separate until measured.
Use simple prepared starting conditions first. Record what they supply
and later [test whether one quantum can generate it](RESEARCH_PLAN.md#u-001f-test-whether-one-quantum-can-generate-the-starting-conditions).
If that start stalls, log why and continue from the simplest working case.

Keep [microscopic consumption and observable time](docs/foundations.md#3-what-does-a-clock-measure)
distinct. A consumption tick is hypothetical. Measure elapsed time with
repeatable interactions inside the model and label the denominator of
every rate. The simulation update counter is a diagnostic.

Use [seeded randomness](docs/foundations.md#4-is-randomness-fundamental)
where it simplifies a test. Record the generator and seeds. Leave the
physical origin of randomness open.

We want one set of rules to explain geometry, persistent matter, gravity,
inertia, time, energy, light, quantum behavior and other interactions.
The aim is to explain why a relation holds, predict where it fails and
distinguish a property of the simulator from a physical observation.

## Current step

Read the [inverse study summary](docs/fifth-iteration.md) for the
assumptions, two measured comparisons and failed tests.

**U-004d.05 · Do the source and wave grid agree?**
[Measure the grid tide](experiments/u004/grid_tides.md)
and test convergence. If exact matching fails, find
the scale where continuum comparisons hold. Preserve
the [directional crossing](experiments/u002/observer_marks.md)
and the supply bound. Keep [U-002b.09](experiments/u002/competition.md)
pending. [Inverse plan](RESEARCH_PLAN.md#inverse-problem--a-proton-as-input).

## What we know

Read [LAWS.md](LAWS.md) for the exact domains and evidence. At present
L-001 through L-003 describe node counts and expected distances on trees.
The tree pilot showed that growing a graph can bring original markers
closer together. L-004 and L-005 show that sharing neighbors creates
cycles and transferring a connection can increase a distance. Loops
alone cannot guarantee expansion. L-006 gives the exact drift for the
four rules. Transfer can lengthen a route only via a link common to all
shortest paths. Contraction can shorten it via any shortest route.
At 95% splitting old marker distances grew with cycles up to a million
sites. The 80% effect reversed at large sizes. A [fitted offset](experiments/u001/offset.md)
predicts much of the dependence on separation at a fixed size. L-008
shows how uniform edge sampling reinforces degree under pure splitting.
Changing the parent sampler or marker policy changes measured growth.
A lone site needs an extra boundary action because it has no edge.
With that action, the 95% one-site start sustained growth through
1,048,576 sites. The measured geometry retained a strong dependence
on any preparation. L-009 gives one-step triangle loss probabilities
and shows how allowing a child to replace its parent changes survival.
Matched support failed the joint lifetime, turnover and repair tests.
L-010 separates local vertex sources from changing ball membership.
A rate weight shared by both event types cannot make a net sink in
expectation under that accounting. L-011 separates contact loss from
site-specific split rates. L-012 describes a short, approximate
expansion relation measured against an ensemble of contact clocks.
L-013 gives the exact first-tick moment threshold on trees. Rare
waiting times can dominate single-observer means. L-014 gives a
ratio of conditional means from shortest paths. Its one-tick
forecast worked better for averages than individual histories.
L-015 shows that a local message on the transfer-only tree can
fail forever as soon as the split probability exceeds one half.
L-016 gives the delivery lower bound with multiple paths.
Sharing helped arrival substantially at the tested exposures.
A ruler from half the completed echo time failed at all radii.
L-017 rules out a systematic mean motion effect for a clock
watching one contact at a time under uniform edge selection.
Even longer echo windows failed the ruler test. L-018 classifies
exact inverse moves. Some legal choices get stuck before one
site. L-019 proves positive count drift for fair proposals above
two sites when invalid mergers are rejected without a redraw.

L-020 covers every return to one or two sites. The unstopped
population from one site grows in expectation by at least
one site per six attempts on average. Under the ideal draws a
missed 65,536 crossing by 524,288 attempts warrants a code audit.

L-021 isolates all possible negative drift in eligible contractions
on optional shortest-route links. A reachable 127-site counterexample
has falling total distance in expectation. Actual contact loss
depends on the two local merger directions.

L-022 replicated a late multiplier near 1.32 for old distances
under fair inverse proposals through 1,048,576 sites. The mean
growth depended on separation. No radius qualified for dimension
three.

L-023 shows each preselected region is a net source in conditional
expectation under fair inverses and symmetric site accounting at
three or more sites. Faster fresh contact loss means less expected
production per incident link.

L-024 gives a uniform conditional rate by counting lost contacts
only when their ends remain distinct. Raw losses differed across
renewal policies at the same centers.

L-025 predicted a roughly 1.88-fold increase of old distances
over two mean transfer ticks. About one in seven individual
uniform watches still had zero ticks.

L-026 bounds eventual one-way delivery under fair inverses.
Arbitrarily distant replies can arrive before one local transfer
tick. The sender's echo ruler failed every tested radius.

L-027 gives a reachable four-step walk with probability ratio
6/5 against its reverse. Local invertibility alone does not
balance the original probabilities.

L-028 bounds mean growth from one site by at least a quarter
per matched-neighbor attempt or a third per uniform legal move.

L-029 gives detailed-balance weights on unmarked shapes for
both paired measures. Without a size ceiling the weights
cannot be normalized.

L-030 rules out expected net consumption at four or more
sites even charging a loss entirely to the erased identity.
The uniform legal clock must specify the sharing choice.

L-031 bounds expected observable ticks to a population threshold
via a harmonic sum. The upper bound per quadrupling approaches
2.773, independent of distances.

L-032 predicted mean ticks and old distances over three
quadruplings with matched neighbors. For uniform legal moves
fractional credit worked better than counting every transfer.
More than half the discrete branch watches read zero.

L-033 forces at least 10/11 splits at mean degree four
under uniform complete choices. A degree and triangle count
gives the exact next-step probability.

L-034 found similar final birth probabilities on five
preparations. The star broke the cumulative forecast. Current
distances differed sixfold between path and star starts.

L-035 bounds full replacement of a marked triangle under
uniform moves by 10% plus a small boundary correction.
The three roles need to switch before the pattern breaks.

L-036 connects every finite shape to one site if temporary
growth is allowed. Consequently every exact invariant of
the instantaneous unmarked graph alone is constant.

L-037 shows complete graphs need all four spare sites
in that construction. Even a bare triangle first becomes
accessible at a ceiling of seven.

L-038 classifies ordinary moves by the deficit 2n−m. At a
shared split one unit of 4−degree moves from the shared
neighbor to the new child. A fallback creates two units.

L-039 makes this the unique additive direction even allowing
arbitrary endpoint-degree weights and triangle and bridge
terms. No field or force has been established.

L-040 preserved two finite growth forecasts after requiring
sharing. The rule cannot start at one site, and every neutral
million-site graph had leaves.

L-041 characterizes a static field for neutral charge by
all cuts. A unit field exists after pure growth from five
fully linked sites. Allowing inverses destroys this guarantee.

L-042 shows that keeping an orientation changes probabilities
even on identical underlying shapes. At a million sites the
directed variant produced about 96.11% splits.

L-043 shows a legal inverse can break two-way reachability
with just seven sites at peak. About 1.3% of pairs lacked
mutual paths on the frozen directed graphs at a million.

L-044 gives the first incoming arrow a chance of 1/k per
adjacent split of degree k. After 64-fold growth 11–13% of
the original zero-indegree sites were still waiting.

L-045 removes the parent designation from each possible
link change. Both directions remain locally recognizable.
On some graphs the split probability rises and on others
it falls.

L-046 proves sharp split floors of 5/7 from three sites
and 453/527 at mean degree at least four with connectedness.
A 138-site construction attains the latter.

L-047 restores a mean gain of at least one site per three
changes from a singleton despite negative drift at the pair.

L-048 retained the old distance forecast with distinct
changes despite a measurable miss on split frequency.
One comparison of current distances missed its 5% test.

L-049 keeps a uniform clock in expectation by counting one
nominated result. A different sampler can require a different
calibration even with the same visible changes.

L-050 rules out an expected local sink even when every
ambiguous birth goes elsewhere. The upper bound on mean
one-channel ticks per quadrupling approaches log 4.

L-051 distinguishes the rules using one center's conditional
odds. Both independent cohorts passed. Most detectors failed
to see the required change by the deadline.

L-052 bounds all compatible descendants of a triangle
together. Each further one-channel tick reduces the bound
by a factor of 7/9 before a return to three sites.

L-053 shows that growing hubs cannot silence a continuously
renewed one-channel watch forever. Both count rules permit
unbounded readings almost surely.

L-054 shows that two such calibrated readings have ratio
tending to one almost surely. There is no bound here on
their absolute difference or time to exchange readings.

L-055 removes the clock and small-size qualifications for
eventual extinction of any given triangle family under
distinct sampling. New triangles may keep forming.

L-056 identifies one local restriction with conservation
of triangles minus cycle rank. It separates the bare
triangle from the singleton, despite equal conserved values.

L-057 gives a quadratic bound on mean time to a size
crossing under the restriction. A uniform positive drift
fails, and the local source ledger still has no sink.

L-058 protects a family forever in prepared polygons and
wheels. In a wheel every face keeps the hub forever, so
persistence alone can be misleading.

L-059 saw about 39% full turnover after imposing protection
at 1,024 sites, against .6% in the same worlds left alone.
The switch is an intervention.

L-060 preserved over 99% of sampled families from a
singleton but only 5–6% fully turned over by 65,536.
In the polygon fewer than .4% turned over.

L-061 reduces the polygon to a strip of faces. Mean site
count at actual boundary ticks is of quadratic order from
a bare triangle. This component needs preparation.

L-062 allows observer renewal despite protected links.
At tick j of one watch the second has mean j and variance
2j if hits are disjoint with equal conditional rates.

L-063 gives linear mean diameter growth in the same ticks.
Both cohorts passed the count, diameter and second-clock
screens. The extreme separation differs from random pairs.

L-064 shows that an unfilled loop can remain after three
records form a triangle again. Local repair is weaker than
restoration of the original graph structure.

L-065 saw over 70% local recovery of an admitted split,
against one observed instance in 8,192 external subdivisions
under protection by 512 sites.

L-066 transports binary distinctions between walks without
choosing an acting parent. Death can destroy information.
A global test can ask what remains visible on new sites.

L-067 retained about 94% of old rank on new sites alone.
Short walks lost almost all access to it.

L-068 delays the next possible loss when the shortest
detecting loop is long. No loss occurred in the last
measured quadrupling of the two GPU cohorts.

L-069 shows that growing diameter can hide old distances
that stay bounded forever. Permanent chains occur almost
surely in the prepared strip.

L-070 predicts large local degree fluctuations even when
the hub identities remain and old distances barely change.

L-071 bounds the chance of crossing many successive
gaps on one side of a buffered strip.

L-072 gives permanent silence with high probability
between prepared neighbors. Broadcasting to all sites
in the same change restores contact under protection.

L-073 gives one source over half the initial loop rank
by broadcast and under 7% on selected links by a fixed size.

L-074 uses two flags per probe per site. Most assigned
signs survived. A delayed readout rarely succeeded.

L-075 found a strong difference between old and new loop
readout even with the same carrier, launch and changes.

L-076 computes the shortest odd return at the actual
observer by checking disagreement across links after
a single breadth-first search.

L-077 bounds the cost of an odd return, allowing for
erasures away from the record. A local clock alone
cannot set a deterministic speed.

L-078 found a residual advantage of more shortest walks
at fixed length. Equal length and count met the paired
absolute margin. Individual responses still differed.

L-079 counts shortest odd returns by their middle. Distance
to the shortest cycles alone can overestimate return length.

L-080 saw five worlds with a broadcast reader anywhere
among 978 with a live sign at 256. The deadline was
one further quadrupling.

L-081 recognizes an unfilled circuit at a site when
its two neighbors on the circuit are disconnected
within that site's neighborhood.

L-082 finds the exact dimension missed by all such
observations. Any miss needs a subgraph with at least
two links per site and at least three erasures from one.

L-083 found an intrinsic square witness at 58.5% of
sites at 16,384. Pooling the local tests captured
all unfilled dimensions in 4,096 measured graphs.

L-084 checks the finite inequalities behind the
perimeter exit and return forecasts, conditional
on counts of extensions, shortenings and deaths.

L-085 shows that every continuously surviving perimeter
under the stated insertions and replacements grows
beyond each fixed length almost surely. A return
from 16 to four has probability at most 1.104%.

L-086 found growth of typical spatial extent slower
than growth of perimeter. Chords ended 880 of 973 lost
tracks over 1,024-fold growth.

L-087 verifies the algebra of high-degree alarms and
of a potential for exterior contacts. Counts and the
continuous exposure argument are separate.

L-088 bounds rapid changes at one site uniformly over
the degrees farther away, using an auxiliary continuous
exposure parameter.

L-089 rules out indefinite survival of any one of
these material circuits. Other representatives of
the same unfilled distinction may remain.

L-090 gives a uniform finite mean and geometric tail
in nominated ticks. The explicit constants are much
too large to predict a practical lifetime.

L-091 checks the finite arithmetic used to combine
the exposure and return bounds.

L-092 allows shortcuts by retaining a family of pieces.
The sum of their responses is preserved on every
surviving old sign. A single daughter can fail.

L-093 shows that every old nonzero distinction in
uniform birth-only growth eventually needs long
walks, even with new circuit choices.

L-094 gives examples with erasures where even a
single mark has several equally short branches.
The minimum length can only drop or stay unchanged.

L-095 checks the finite steps from overlapping
site charges to the mean exit bound.

L-096 requires unbounded peaks of simultaneous
membership in any indefinitely surviving family,
even with a sign to guide the choice of repairs.

L-097 recovered about 42 percentage points of
finite survival by following shortcuts. Nearly
all retained families had a single piece able
to carry their old nonzero response.

L-098 verifies the finite price inequalities
for choosing a new shortest circuit at every move.

L-099 forces unbounded peaks of the number of
places where a surviving sign could be seen
within one link of the best current length.

L-100 gives the exact radius test for an odd
walk anywhere in a ball and a way to compute
all reading lengths from marked edges alone.

L-101 makes the minimum possible diameter and
radius half the shortest detecting length,
rounded down. This works even when any surviving
old measurement is allowed.

L-102 shows that one extra link can increase
the number of repairing votes but reduce their
chance per global change.

L-103 found a circuit on new sites in about 99%
of final survivors. Only ten of 3,848 had any
radius-four reading, even allowing old sites.

L-104 saw more first recoveries with the shared
link and less survival of the sign. Only five
readings on new squares remained at age 64.

L-105 checks finite charges for weighted votes
and the short-walk balance in the strip.

L-106 extends the obstruction to bounded feedback
and even complete erasure suppression. With bounded
near-optimal support the set of shortest witnesses
would have to freeze.

L-107 constructs a prepared strip with a uniquely
selected square replacing all corners every four
moves. It suppresses competing growth and fails
under a single leaf at the active end.

L-108 replaces the prepared strip by one local
condition for the existence of a continuation.
Two eligible choices can interfere at five sites.

L-109 requires more mergers than splits for a closed emitter
cycle with a net loss. A traveling mark and one merge
can do it. A newly split quantum needs at least two merges.

L-110 checks the finite inequalities for a tracer carried
by a steady stream. The continuum conditions are separate.

L-111 forces at least 45.45% worst error over fourfold
radius for the tested tracer class. Independent
identical emissions give quadratic tracer acceleration.

L-112 rules out even approximate steady advection to
better than half the local tidal strength everywhere
around two sinks under the stated boundary conditions.

L-113 reduces the specified bond model exactly to a
scalar memory from rest. Initial circulation can
remain invisible in the shortage.

L-114 permits static flow with no ongoing local
shortage in an open undamped system. A closed
domain needs compensation for positive loss.

L-115 gives an inverse-square exterior for independent
probe velocities with an additive local acceleration
response. The sign and mass scaling remain extra inputs.

L-116 predicts a transient outward current during
sufficiently rapid switch-off in the undamped model.

L-117 matches moments through degree four at one
lattice radius. Several lengths allow simpler
angular controls on the transport stencil.

L-118 checks uniqueness and the finite potential
identity under a specified visit balance.

L-119 shows that shared neighbor weights give the
same mean exterior as point consumption, even with
asymmetric clouds. A converse needs interior readings.

L-120 measures grid error of opposite sign and
different order for two cubic stencils. Keep the
infinite-lattice values separate from the evolution.

L-121 proves that a matched link meter can yield
exactly radial directions even with directional
bias in the magnitudes.

L-122 finds one allowed ratio of link weights
for those two one-link meters. Interpolated
measurements can still give transverse acceleration.

L-123 measured 311 held-out vectors and four pair
tides on the prepared grid. The 19-point response
passed. The simpler stencil missed the accuracy target.

L-124 checks that equal response and reciprocal
static forces require emission proportional to inertia.

L-125 rules out simple fixed proton and neutron
weights for the whole reciprocal force. Binding matters.

L-126 obtains reciprocal acceleration and momentum
exchange from one classical coupling at the loss.

L-127 rejects direct capture and isotropic
re-emission with a subluminal ordinary current.

L-128 shows a positive extended cloud must spread
or shift at least one of six directed pulses.

L-129 finds a pulse variance split set by the
spatial moment of departures before loss.

L-130 checks a temporal replacement for one hop
whose field discrepancy stays at its launch site.

L-131 extends this to arbitrary bounded stops
with a common positive waiting profile. The point
is filtered in time. There is still a delay.

L-132 finds no linear angular lag for undamped
uniform motion of a point. Damping introduces a wake.

L-133 shows a separate lag from past-site
emission. Preserving launch velocity cancels the dipole.

L-134 reproduced the contrasting lag trends on
the grid. The faster smooth line missed its accuracy
target behind the source.

L-135 passes stationary fall, orbit and finite
escape tests on the 19-point snapshots. Orbit orientation
and interpolation change small precession signals.

L-136 finds a frequency copy behind moving
deposits. Smoothing can greatly reduce its size.

L-137 proves the algebraic obstruction to
canceling both branches of a dispersion surface.

L-138 shows at least linear field energy growth
for nonzero net loss from compact periodic translation
along an axis on these two grids. This is a model cost.

L-139 bounds the second moment from equal odd
and even accounts.

L-140 finds a translating profile of minimum
width with bounded energy of the mean. It needs
unbounded reach and velocity memory.

L-141 shows linear expected excess energy for
independent discrete losses under that same schedule.

L-142 removes periodicity and rational velocity
for nonnegative emission in a bounded region moving
along either grid's axis.

L-143 matches field coefficients under a uniform
change of clock and ruler scales. Both unchanged
would leave no redshift.

L-144 derives reciprocal exponential factors
under offset composition and the linear static
operator. This recovers a known scalar branch.

L-145 obtains the relativistic velocity factor
for closed ideal rays given reciprocal arms. Free
action per cycle remains a hypothesis.

L-146 tested a small supported field clock in a
prescribed field. It approaches the echo rate. The sign
of the first finite-size correction depends on mode
and orientation.

L-147 derived the active rate including speed. At
reciprocal clock and length factors, a massless
particle has twice its energy in source units.

L-148 checked the slope and sign constraints in Lean.

L-149 showed the reciprocal scalar needs extra vacuum
consumption or a different inventory. No isotropic
first-derivative count can keep its static flux and
have only terminal losses for arbitrary waves.

L-150 checked the minimum and virial algebra in Lean.

L-151 gave a candidate ruler and clock. A tension
and a wound phase set a length. A radial period is
one null lap at all amplitudes. The action gives
positive strength averaging to the total energy.
Fixed length still leaves shape free.

L-152 found exponential growth of a shape perturbation
at 20% radial amplitude. A phase traveling one way
at the local signal speed removes this growth in
the linear normal sector.

L-153 checked the product sum and angular yields in Lean.

L-154 gave a local step rule. Two cyclic words
meeting once per pair yield the target motion factor
and a mass bound. Many integer examples are singular
as smooth lines. Regular rational boosts passed too.

L-155 realized the words as graph structure. Deliberate
legal changes from one site prepared a working source.
Three examples consumed 32, 40 and 72 ordinary vertices
in two turns while restoring their cores. Finite
supply and an imposed dispatcher remain costs.

L-156 found 768 and 1,152 graph losses produced
the expected mean strengths on supplied grids. Two
harmonic tests failed. The instantaneous signal can
be far larger than the mean.

L-157 separated startup from continuing wave cost
with an exact integer impulse recurrence. Only the
folded drives kept adding substantial field energy.

L-158 checked the last integer step of the coherent
shift obstruction in Lean.

L-159 found a sharp count of eight equal marks for
the coherent alternating shift on the 7-point grid.
A local arrangement removed the persistent wave
cost without changing the mean exterior.

L-160 failed the proton magnetic factor for every
stationary single-sign phase current. The moving
circle fitted to the magnetic moment missed the
charge radius. Shape freedom can fit either test.

L-161 showed that quiet full-support charge of
one sign needs a stationary second path on the
chiral branch. The two-parameter fit radiates at
least 0.117% per cycle at leading order.

L-162 constructed coincident opposite currents that
cancel electrically. A five-cover fit has no electric
dipole offset. It still emits scalar waves because
the positive mechanical source moves in a plane.

L-163 checked clock, storage and inlet algebra in Lean.

L-164 requires an extremely small conversion per
step if the signal and volume share one length.
A few ordinary sites per station cannot explain
the mass under the extra density identification.

L-165 derived leading agreement with static weak
clock, ray and orbit coefficients in the reciprocal
branch and larger bending and near-circular advance
at higher orders.

L-166 reproduced the ray and time predictions with
independent trajectory solvers. Solar differences
are small even when the strong-field cases diverge.

L-167 Two integrations confirm the static comparison.
The reciprocal branch loses radial stability at
$X=0.158886$ versus $1/6$ for Schwarzschild.

L-168 V-043 checks the finite balance and shell
identities for the active energy.

L-169 Active strength includes binding in a closed,
stationary object. Supply pressure and any supports.
All 27 shell equilibrium tests passed.

L-170 V-044 checks strict excess inertia for
finite nonnegative weights and delayed sites.

L-171 The single-scalar inertial energy weights
directional energy plus stress by the squared ray
index. Weak binding gives a Nordtvedt coefficient
of 8 when $g=1$, failing the lunar comparison.

L-172 The post-Newtonian metric confirms the
binding failure and gives zero spin dragging. The
reciprocal preferred-frame parameter is $-8$.

L-173 Circular radiation is one sixth of the
leading GR power. Eccentric motion adds a variable
isotropic amplitude. Direct integration confirms
the weak calculation.

L-174 Tidal mirror response gives only one
long-wavelength antenna pattern for all scalar
slopes. A tensor control survives transverse
trace-free projection.

L-175 The GW170817 primary scalar residual
5.42 missed the required 6. Both scalar residuals
exceeded all control values. Preserve the failure.

L-176 The phase-free energy test found the
event but failed to reject the scalar response.
Wrong timing could reverse that result.

L-177 A follow-up correlation test found a high
scalar residual on the full event, with a null
early result. End these tests on the same data.

L-178 V-045 checks weak current matching,
including a sign obstruction for stable independent
quadratic modes.

L-179 The coefficient four repairs weak current
tests. Neither an isolated positive-energy vector
wave nor an instantaneous physical shift is sufficient.

L-180 V-046 checks both routes to the five
couplings for observable tides.

L-181 One retarded kernel with isotropic local
driving and the selected tides gives linearized GR
at common speed. Energy plus pressure trace drives
the temporal component.

L-182 V-047 checks the physical work sign
on the cone given the four conservation equations.

L-183 Conserved weak sources give the tensor
quadrupole coefficient. Standalone kinetic emission
from prescribed circular orbits misses binding
stress and gives only a quarter of the power.

L-184 V-048 checks ten moving-frame readings
and excludes a single positive invariant yield at
nonnegative rest density.

L-185 The shift-corrected balance measures
linearized curvature. A volume-acceleration rule
for all freely released observers is equivalent to
Einstein's equation with the stated assumptions.

L-186 Finite clouds recover the local pressure
target and show false apparent losses from vacuum shear.

L-187 The two stored directions supply the
stress and nonnegative moving readings. Some cells
with no scalar output still carry tension.

L-188 Directional placement on a grid conserves
the source exactly. Integer weights cost at least
32 under this edge rule, or 2048 with collapsed
pairs. Field propagation remains open.

We have yet to establish three-dimensional space or recover a physical
law from the rules. The [hourglass and clock calculations](docs/derivations.md)
start from extra assumptions. The gravity profile, a value of the speed
of light and relativistic clock rates belong in comparisons. Keep them out
of the dynamics and out of definitions of measured quantities.

## How to work on a step

1. Read the [objective](README.md), [plan](RESEARCH_PLAN.md), relevant
   experiment notes and [history](RESEARCH_LOG.md). The original
   [article](https://kintaroai.com/blog/2026/02/06/universe-2.0-concept/)
   motivates the hypotheses. The repository contains the adapted transcript
   notes, so the original PDF is optional.
2. Scope the task to one question. Give the attempt a unique ID. Before
   running, record assumptions changed, controls, seed ranges, observable,
   predicted outcome, failure condition and reserved tests. For an unplanned
   observation, label the original run exploratory and test a fresh prediction.
3. Prefer a small exact test or counterexample first. Keep update rules
   separate from measurement and benchmark code. Compare with the simplest
   surviving alternative. Preserve failed cases, uncertainty and limits.
4. Track every law in the [verification register](verification/README.md).
   Update the ID, assumptions, dependencies, evidence and scope together.
   A written derivation is distinct from a Lean proof. Run
   `.venv/bin/python tools/verify.py` after changing a principle or law.
   Repeat with `--replay` before the final push. Prioritize proofs of
   claims that determine which experiment can proceed.
5. Put runnable code, a reproduction command and compact text results in the
   experiment directory. Append an entry to [RESEARCH_LOG.md](RESEARCH_LOG.md)
   for every decision, including null results, invalid runs and failures.
   Update [LAWS.md](LAWS.md) and this summary when evidence changes.
6. Set **Current step** above to the next unresolved test, including the
   attempt ID, protocol link, decision and fallback. Keep historical entries
   intact. Commit the evidence and handoff together. Check links, run the
   relevant checks and review the diff before pushing.

For delegated work, follow the assigned question and file scope. Report
the command, evidence, uncertainties and proposed next decision to the
lead. The lead integrates shared log, law and current-step updates and
pushes to `origin/master` unless that work is explicitly delegated. Preserve
other contributors’ edits. Normal pushes are authorized for this project.

## Data storage

Store large data, binaries, checkpoints and full image collections on
the NAS under `/data/universe/experiments/<attempt-id>/`. Check that
`/data` is mounted before a large write. If unavailable, use temporary
storage outside the checkout for small tests and report any unsaved outputs.

**Documentation exception.** Commit a small selection of illustrations,
plots or graphs that help readers understand a README or Markdown report.
Embed them with relative paths and descriptive alt text. Keep the full
series and high-resolution originals on the NAS. Choose the smallest
useful set based on the report and file sizes, with no fixed count limit.

Commit generators, settings, seeds, dependency versions and concise text
summaries. Record the NAS path relative to `/data/universe/` and the
regeneration command in the experiment notes. Stage files by name and
review `git diff --cached --numstat` and staged file sizes before each
commit. Check that any staged images appear in the documentation.
Exclude large outputs even when the file is plain text.

## Running experiments

From the repository root, the baseline checks use Python 3.8+ and its
standard library. Compare the first output with the [pilot table](experiments/u001/README.md#results).
The second should cover 771 graphs, 73,134 splits and 4,294 merges.

~~~sh
python3 experiments/u001/geometry.py
python3 experiments/u001/check_rewrites.py
~~~

The owner permits writing code, installing libraries and using both GPUs
when useful. Keep dependencies isolated, for example in `.venv/`, and record
versions and reproduction steps. Check the hardware on the host you use.

- This machine has an RTX 3090 and RTX 4090 with about 24 GiB each.
  `nvidia-smi -L` lists the devices. CUDA enumerated them in the opposite
  order during setup. Select by GPU UUID through `CUDA_VISIBLE_DEVICES`
  when targeting a particular card, and record the model in the run log.
- Compare accelerated code against a small CPU reference. For large sweeps
  split independent trial IDs across cards, keep seeds independent of device
  order and aggregate by trial ID. Record precision and backend. Check that
  parallel scheduling or rounding does not change the conclusion.
