# Research log

[Current step](AGENTS.md#current-step) · [Research plan](RESEARCH_PLAN.md) · [Laws and limits](LAWS.md)

Each entry records a decision, including failures and inconclusive runs.
Entries below are in chronological order. Append corrections with a link to
the original entry so a later reader can reconstruct what changed.

## Entry format

Use one ID per attempt, for example `U-001c.01`. A rerun with a new rule,
fit window or decision threshold gets a new ID. A faithful reproduction
can cite the original protocol. Keep longer calculations in the experiment
notes. Follow the [storage policy](AGENTS.md#data-storage) for NAS
outputs and selected figures embedded in reports.

~~~text
## YYYY-MM-DD · ID · Short question
Outcome — supported / ruled out / inconclusive / invalid / unexpected
Prediction and test — prior protocol, assumptions changed, control, failure criterion
Model comparison — what was removed or added, predictions gained or lost
Reproduce — code revision or stable path, command, environment, parameters and seeds
Evidence — effect and uncertainty or counterexample, NAS path if applicable, failed cases
Interpretation — scope, competing explanations, effect on any registered law
Decision — advance, revise, repeat or retire, and the next discriminating test
~~~

## 2026-12-28 · U-001a.01 · Does node growth imply expansion?

**Mixed outcome.** The pilot ruled out node growth as a sufficient condition
for increasing old distances. It supported the predicted distance changes
under two specific tree rules. This entry reconstructs the pilot from
commit `1e7ff1a`. The .01 identifier was assigned afterward.

**Reproduce.** Run `python3 experiments/u001/geometry.py` with Python 3.12.3.
The [pilot](experiments/u001/README.md) specifies the 63-node tree, all
1,953 original marker pairs, 60 events, split probabilities 0.5, 0.6 and
1, and 1,024 paired schedules per probability. Trial $i$ has event seed
$2i$ and site seed $2i+1$ for $0\leq i<1024$.

**Evidence.** At $p=0.6$ both rules produced 75.104 nodes on average.
Mean final-to-initial distance ratios were $0.7007\pm0.0027$ for adding
a leaf and $1.1934\pm0.0062$ for inserting on a link. Errors are standard
errors across trials. The conditional predictions averaged over schedules
were 0.7012 and 1.1952. With only splits, leaf attachment left all old
distances unchanged. A repeat on the same machine reproduced all six
[reported rows](experiments/u001/README.md#results) at displayed precision.

**Decision.** Keep both rules as controls. Both preserve trees, and
neither establishes three-dimensional geometry. Check whether the proposed
addition of loops is sufficient to separate old markers.

## 2026-12-28 · U-001b.01 · Can a loop separate existing points?

**Ruled out** the sufficiency of loop creation. **Supported** the
predicted changes in cycle count and distances for a single event.
The [protocol](experiments/u001/rewrites.md#protocol) was committed in
`ecc0848` before enumeration.

**Reproduce.** Run `python3 experiments/u001/check_rewrites.py` at
revision `52fd09d` with Python 3.12.3 on CPU. The enumeration uses
no random samples or fitted parameters. The
[enumeration and proof](experiments/u001/rewrites.md#result) cover
different scopes. The code checked 73,134 splits and 4,294 contractions on
all 771 connected labeled graphs of sizes 2–5 without a counterexample.
The path argument extends the claims to arbitrary finite sizes under the
stated assumptions.

**Decision.** Keep the triangle built on an existing link as a control.
A local split that transfers one link and shares another can create a loop
and increase an old distance. Whether it sustains expansion is open.
Validate the dimension measurement on known graphs before applying it to
unknown geometries.

## 2026-12-28 · Foundational question 1 · Volume remains open

**Modeling decision.** Preserve the [alternative interpretations of a
quantum](docs/foundations.md) for comparison. In particular, a single
quantum might grow before splitting, or two descendants might initially
share the original volume. Compare measurements during a transition as
well as at its endpoints. The thread and knot proposals also need rules
for contact and persistence. This records hypotheses, with no new
experimental claim. U-001c.01 continues under its existing protocol.

## 2026-12-28 · Foundational question 2 · Start simple and work back to one quantum

**Research decision.** A single quantum is the long-term starting point
to test. First use prepared graphs to establish what to expect. U-001f
will test whether the rules can generate those conditions from scratch.
An unsuccessful start limits the origin claim and leaves other experiments
available. U-001c.01 remains active.

## 2026-12-28 · Foundational question 3 · Time from interactions

**Working hypothesis.** An atom's capacity to consume space per microscopic
tick may be fundamental, while observable time emerges from interactions.
The tick has no established measurement or synchronization rule. U-003
and U-005 will [compare consumption and clock cycles](docs/foundations.md#3-what-does-a-clock-measure)
without assuming a simulation update is a unit of elapsed time. This
leaves the current geometry calibration unchanged.

## 2026-12-28 · Foundational question 4 · Keep randomness open

**Modeling decision.** Use reproducible random choices when helpful.
Keep [determinism, branching and possible recombination](docs/foundations.md#4-is-randomness-fundamental)
open for later tests. No mechanism for branching or merging entire
histories is assumed in the current graph experiments.

## 2026-12-28 · Foundational question 5 · Every principle is revisable

**Research decision.** Prefer the [simplest explanation that retains
predictive power](RESEARCH_PLAN.md#how-to-compare-explanations). A new
mathematical description or a replacement for the original principles is
welcome if it reduces assumptions or explains more with modest added
complexity. Compare against earlier successes and failures. This changes
how we evaluate models and leaves the U-001c.01 calibration unchanged.

## 2026-12-28 · U-001c.01 · Validate the dimension measurement

**Supported on controls.** The [frozen estimator](experiments/u001/dimension.py)
at `c5d36cd` passed the [predefined grid and saturation tests](RESEARCH_PLAN.md#u-001c-validate-a-dimension-measurement)
on Python 3.12.3, CPU. Use the [commands and all slopes](experiments/u001/calibration.md).
Integer counts in `experiments/U-001c.01/` on the NAS matched in 294/294
cases. Maximum slope error was 0.1474. No saturated control returned a
dimension. The known geometry was supplied only by the test fixtures.

**Decision.** Advance to matched dynamics. Preserve missing slopes and
their frequency when a graph runs out of range. No claim about physical
dimension follows from this calibration.

## 2026-12-28 · U-001d.02 · A prediction for the four-rule comparison

**Derived in the model.** [L-006](LAWS.md#l-006--expected-distance-change-with-loops)
matches the [prediction](experiments/u001/drift.md) frozen at `9d35736`.
An independent derivation and an exhaustive comparison of 7,521 marked
pairs on 771 graphs agreed. No new dynamical assumption. Reproduce with
`python3 experiments/u001/check_drift.py`. Under transfer with sharing
a long path initially contracts in expectation even at 95% splitting
when the separation exceeds 19. Branches can reverse this sign.

**Decision.** Finish U-001d.01 with the original thresholds. Check the
sign at later times separately. The graph changes after every event.

## 2026-12-28 · U-001d.01 · Expansion with cycles

**Replicated in the finite model.** [Methods and results](experiments/u001/dynamics.md#results)
from 6,144 CPU trials in `experiments/U-001d.01/`. The code frozen at
`ac5197d` reproduced the development decisions on IDs 64–127. All four
cells per cohort passed for transfer with sharing at 80% and 95%.
At 60% that rule contracted old distances. Sharing alone failed on
growth, transfer alone failed on cycles and leaf failed on both.
Exact controls, 10,806 replayed transitions and a serial rerun passed.

**Limits and decision.** The predicted early long-distance loss at 95%
had already reversed by the first measurement. At 511 initial sites
a tree produced a median slope of 3.032 at radius 16 and exhausted
the measurement range at the next radius. Path and tree expansion
factors disagree, as do short and long pairs. Test both probabilities
in [U-001e.01](experiments/u001/scale.md). No physical time or dimension
has been established.

## 2026-12-28 · U-001e.01 · Change the size by a factor of 256

**Partial replication, failed dimension and scale tests.** [Code and results](experiments/u001/scale.md)
frozen at `64131b1`. In 256 graphs at five sizes, the 80% control
lost its early growth, whereas 95% expanded even at 1,048,576 sites.
No common radius passed the three-dimensional test. The initial
separation still mattered. No signed reflection alarm. All targets
reached. The CPU and both GPUs agreed on all reference cases. NAS
`experiments/U-001e.01/` has per-trial CSVs, estimates and coverage.
Keep both rates for [paired sensitivity tests](experiments/u001/sensitivity.md).

## 2026-12-28 · U-001e.02 · An offset and a late proportionality

**Replicated empirical fit.** The [secondary prediction](experiments/u001/offset.md)
used the development cohort from U-001e.01. An affine mean distance,
frozen at `e4fe0c7` before IDs 160–191, reduced mean bin errors from
12–21% to 0.24–4.46%. At 95%, a factor of 1.29 for the final population
quadrupling worked for all bin and probe means. At 80%, large maximum
degrees accompanied contraction as predicted. This is the same dataset
as U-001e.01. Neither a cause nor physical time has been identified.
Record [L-007](LAWS.md#replicated-observations-in-finite-graphs) as
empirical and check sensitivity to the observer definition.

## 2026-12-28 · U-001e.04 · Uniform choices can reinforce high degree

**Derived in the model.** [L-008](experiments/u001/degree.md) gives
conditional degree and cycle changes for both U-001e.03 samplers.
All 3,806 marked sites in the small graphs agreed. With no leaves
and pure splitting, a fixed site's expected degree grows with exponent
one quarter. The limiting expected fraction at degree three is $4/7$.
All 120 finite-recurrence checks passed over two cohorts of 256 CPU
trials each. The code and rare-count caveat were frozen at `dc65f6e`.
NAS `experiments/U-001e.04/` contains both cohorts.

**Limit.** The star center is a counterexample to reinforcement based
solely on degree when leaves exist. Merges introduce neighbor-degree
and triangle terms. Keep the pure-split result as a control while the
paired sensitivity tests run.

## 2026-12-28 · U-001f.01 · The isolated boundary

**An extra action is necessary for the edge model.** [First-passage
test](experiments/u001/beginning.md) at `99966db`. Without a rule
at one, a singleton stalls and even a pair can collapse. At 80% a
linked pair has about a one-in-four chance of stalling before 127.
Allow one site to split into a linked pair and the two starting
conditions agree in distribution after the initial wait, without
a fixed deadline. All 131,072 repaired size walks reached 127 within
512 attempted events. Both cohorts agreed with the exact recurrence
including the untreated controls. NAS `experiments/U-001f.01/`.

**Decision.** While U-001e.03 finishes, prepare [the graph-level
test](experiments/u001/origin.md) at matched size. The recurrence
measures arrival only. It cannot tell us which geometry is supplied
by a prepared path or tree.

## 2026-12-28 · U-001e.03 · Sampling and observer sensitivity

**Partial robustness.** Across 1,024 [matched trials](experiments/u001/sensitivity.md#results)
on the RTX 3090 and 4090, 95% expansion survived every change and
80% failed the growth screen. One 80% late sign was unresolved.
Uniform parents weakened expansion and increased the largest degrees.
Periodic ordering preserved the signs. On identical graph histories
coin inheritance changed adjacent-pair growth more than far-pair growth.
No common three-dimensional range or global initial scale factor
emerged. Keep fixed-parent markers as one explicit convention.

**Reporting correction.** The first development pass printed each arm's
summary into the combined report and left the individual text reports
empty. Redirected those lines and reran analysis. The reconstructed
combined report and contrast CSV matched byte for byte. Measurements
and cutoffs from `83d4158` were unchanged. Raw and derived files are
under `experiments/U-001e.03/`. Proceed to [U-001f.02](experiments/u001/origin.md)
at the original rates and sizes.

## 2026-12-28 · U-001f.02 · Unprepared graphs can expand

**Replicated under the extra boundary convention.** The [graph
experiment](experiments/u001/origin.md#results) at `c81d2d9` used both
GPUs, CPU reference searches and independent initial-matrix checks.
Of 640 trials, 23 unprotected pairs collapsed. Every graph reaching
127 sites reached a million. Without supplied geometry, one-site
95% runs gave a confirmation ratio of 5.425 ± 0.058. At 80% the
ratio fell to 0.558 ± 0.019. Neither rate qualified on dimension.
A prepared path still gave much longer probe distances. NAS
`experiments/U-001f.02/` contains the arrivals and all snapshots.

**Decision.** U-002a can use the expanding 95% model to test local
patterns. No three-dimensional gravity or physical clock follows.
Run the independent [diffusion test](experiments/u001/diffusion.md)
on frozen graphs to separate transport from ball growth.

## 2026-12-28 · U-002a.01 · Tracking changes triangle lifetime

**Derived in the model.** [L-009](experiments/u002/triangles.md)
predicts the exact loss probability for fixed and switching roles.
The prediction at `ec29b2c` matched all 1,149 marked triangles on
graphs through five vertices. Every triangle has fixed-marker loss
probability $3/m$ per event. The switching advantage is built into
the observation rule. It cannot demonstrate a protected structure.

**Decision.** Compare supported and isolated triangles with identical
degree profiles on naturally grown graphs. [U-002a.02](experiments/u002/support.md)
scouting found 32 disjoint matched pairs on every 8,192-site graph
in 64 histories. Freeze the survival, turnover and repair tests
before measuring later events.

## 2026-12-28 · U-002a.02 · Turnover without demonstrated protection

**Negative matched result.** The [test](experiments/u002/support.md#result)
at `73c0e89` followed 65,536 degree-matched pairs on 2,048 graphs.
Only 398 of 131,072 tracks achieved turnover by 64×, and 39 survived
with turnover to that horizon. Support gave no replicated improvement
in survival, turnover or repair. All shuffled controls passed. CPU
reference tracking agreed after every event on the validation runs.
Raw outcomes and estimates are in `experiments/U-002a.02/`.

**Decision.** No candidate matter pattern yet. Test one parameter-free
[local rate change](experiments/u002/feedback.md) and remove it again
in otherwise paired worlds. Do not infer consumption or gravity from
a count of triangles.

## 2026-12-28 · U-002b.01 · A local slowdown protects survival alone

**Replicated lifetime effect, failed joint test.** The [paired
ablation](experiments/u002/feedback.md#result) at `e8fc386` compared
4,096 graphs with and without the new weight. Supported triangles
outlived controls. Turnover did not improve reliably. Repair passed
on the second cohort alone. The weighted sampler and direct tracking
checks passed. Earlier scale and origin CPU controls reproduced
byte for byte. NAS `experiments/U-002b.01/` contains both arms.
Retain the simpler uniform rule as reference. The extra feedback is
a control for retention, with no established matter interpretation.

## 2026-12-28 · U-003a.01 · Where local site loss can come from

**Derived in the model.** [L-010](experiments/u003/balance.md)
excludes a negative conditional mean source in any prospectively
selected region under either edge sampler at the two tested rates.
This holds when split and merge share the sampler and the endpoints
share responsibility for a merger equally. The [enumeration](experiments/u003/check_balance.py)
covered 12,162 balls in 771 graphs. In 1,504 cases the ball shrank
during a local birth. All balances closed exactly. NAS
`experiments/U-003a.01/` has the CPU transcript.

**Decision.** Check [shell flows over whole histories](experiments/u003/shells.md).
The candidate object is missing, so report these as transient-site
measurements only. Do not advance a claim of gravity.

## 2026-12-28 · U-003a.02 · Ball accumulation is a poor production proxy

**Replicated.** [Transient region measurements](experiments/u003/shells.md#result)
at `c8c2c06` on 4,096 CPU graphs closed every half-site balance.
The radius-one gain was below half the local source. At radius
three, 14–18% of confirmation balls shrank despite positive net
creation. No shell showed a negative mean source. The development
CSV reader initially lacked its comma delimiter. It stopped before
analysis, then parsed the same raw data after correction. Results
and full counts are under `experiments/U-003a.02/`.

**Exploratory.** Despite matching center degrees, supported centers
saw fewer births net of losses within three hops under uniform
selection. Starting ball sizes also differed. Use the [pre-event
link exposure](experiments/u003/exposure.md) on new graphs to test
the difference.

## 2026-12-28 · U-003a.03 · Less exposure explains a regional count deficit

**Replicated with no fitted parameter.** On [8,192 new graphs](experiments/u003/exposure.md#result)
the confirmation difference of −9.12 net births was predicted to be
−9.20 using pre-event link exposure. The paired residual was
+0.074 ± 0.226. Neither cohort triggered a residual alarm. Code
`47515fc`, CPU, NAS `experiments/U-003a.03/`.

**Decision.** The tests have no persistent body or independent
gravitational source for U-004. Leave those questions open and test
the [independent clock prerequisite](experiments/u005/contact.md).
Use local contact changes to measure intervals and compare them with
a second count that could be sensitive to degree.

## 2026-12-28 · U-001e.05 · Probe transport independently

**Failed dimension screen, replicated size prediction.** The [lazy
walk](experiments/u001/diffusion.md#results-on-generated-graphs) passed
the finite-grid and exact CPU controls. Both GPUs ran 6.98 billion
walks on 640 snapshots of 192 graphs. No rate had a common interval
of three qualifying times. The 80% model returned less often at
64 steps. The 95% multiplier extrapolated to 4,194,304 sites, with
confirmation 1.3044 ± 0.0062 against a forecast of 1.29. Code
`e8fc386`, NAS `experiments/U-001e.05/`. This is transport on a
frozen graph, without a measured propagation speed.

## 2026-12-28 · U-005a.01 · Expansion against local contact counts

**Derived clock rates and replicated empirical growth.** [L-011 and
L-012](experiments/u005/contact.md) used 8,588 contact checks, CPU
replay and 512 clock trials across both GPUs. Before confirmation the
analysis was fixed at `b4dff5c`. The 95% graph gave a distance factor
1.953 ± 0.009 at two mean ticks, versus the earlier forecast 1.946.
The quartiles met the tolerance but retained a dependence on initial
separation. The 80% graph contracted. NAS `experiments/U-005a.01/`.

**Limit and decision.** Raw split counts varied with degree. Over
13% of individual comparison clocks still showed zero ticks. Test
[the first local tick](experiments/u005/first_tick.md) before assuming
that averaging many clocks represents a typical observer.

## 2026-12-28 · U-005a.02 · The observer can change the mean

**Derived in the tree model.** [L-013](experiments/u005/first_tick.md)
gives an exact stopping-time law. At 95% one off-path contact yields
mean distance $10d_0$ and infinite variance. A 256-event cutoff gave
a completed-only average near 11 instead of 40 for $d_0=4$. At pure
splitting even the mean diverges. All 288 rational barrier checks
and both cohorts of 262,144 direct CPU runs passed the finite-horizon
predictions. Code `d668e92`, NAS `experiments/U-005a.02/`.

**Decision.** Check [clock aggregation and a rate computed directly
from links](experiments/u005/forecast.md) on the growing graphs with
loops. Keep the tree result separate from that prediction.

## 2026-12-28 · U-005a.03–04 · Clocks and a forecast from the graph

**Replicated in scope.** Independent [first ticks with a cutoff](experiments/u005/forecast.md#one-observer-versus-many)
gave a 1.443 multiplier at 95%, versus 1.402 using an ensemble
clock and 1.375 discarding incomplete records. All order and
precision tests passed. [L-014](experiments/u005/forecast.md#growth-from-shortest-paths)
used the graph alone and the chosen split probability. It predicted
1.403 for the first ensemble interval. Average errors passed at
both rates for all three intervals. The old fit still won on
individual 95% errors. No change beat the forecast on the first
80% interval. Checked all 7,521 small-graph pairs, repeated
markers and CPU versus both GPUs. Code `7a6b280`, 512 graphs,
shared NAS `experiments/U-005a.03/`.

**Decision.** [Change the input probability](experiments/u005/switch.md)
after preparing the graph. Test whether the initial rate can predict
the response and when the frozen approximation breaks down.

## 2026-12-28 · U-005a.05 · Change the split probability

**Partial pass.** [Matched copies](experiments/u005/switch.md#results)
passed all one-tick mean tests, including 85% and 90%. The slope
test failed for 80% preparation in confirmation at 15.84% against
15%. After switching 95 → 80 the mean drift became negative
within a quarter tick. At two ticks the frozen forecast gave
1.0094 and observed distance was 0.9431 ± 0.0066. Retain L-014
only as an instantaneous law. A failed binary lookup ran no trials
and was corrected before collecting data. Code `044f36e`, 512
preparations with four branches each, NAS `experiments/U-005a.05/`.

**Decision.** Test whether any local comparison of clocks is even
possible with a [selected-edge relay](experiments/u005/signal.md).
Treat the bit and its copying rule as extra assumptions.

## 2026-12-28 · U-005a.06 · Can a message catch a target?

**Derived on trees.** With the extra [passive relay](experiments/u005/signal.md),
beyond one hop delivery is certain exactly at or below 50% splitting.
At 95% and four hops the exact chance of ever arriving is 11.80%.
The graph stays connected. All 65,706 rewrites, 534 rational checks
and 100 finite trial cells passed, including frozen controls.
L-015, code `9df370a`, 1,638,400 CPU trials on the NAS at
`experiments/U-005a.06/`.

**Decision.** Test the [general distance-change formula](experiments/u005/relay.md)
and whether adding sharing can beat the tree's entire eventual
delivery fraction within three units of contact exposure.

## 2026-12-28 · U-005a.07 · Sharing helps a local relay

**Derived and replicated.** [L-016](experiments/u005/relay.md)
extends the distance-change count to a set of carriers. The tree
gives a lower bound on eventual delivery. Across 771 graphs and
55,702 configurations all 2,019,763 rewrites agreed. In 196,608
paired graph runs, sharing beat even the unlimited tree delivery
probability. At 95% and four hops, 46.57% and 36.95% arrived on
the two starts by exposure three, versus 11.80% ever with transfer
alone. Code `6ed8720`. NAS `experiments/U-005a.07/`.

**Decision.** Try [an actual reply timed by one sender](experiments/u005/echo.md).
Keep coalescence and failed returns separate. The eventual
probability on graphs with loops above half splitting stays open.

## 2026-12-28 · U-005a.08 · The echo ruler failed

**Failed despite calibration.** At 95% and four initial hops,
[5,169 of 8,192](experiments/u005/echo.md#confirmation-counts)
targets received a message, but only 207 distinct replies returned
by exposure three. Of those, 26 had zero clock ticks. Frozen
controls passed. The simple completed-echo ruler failed at every
distance and both rates. No cap was hit. No inference of permanent
loss follows. Code `8841392`, NAS `experiments/U-005a.08/`.

**Decision.** Test whether [motion can affect clock readings at
all](experiments/u005/race.md) under the uniform edge sampler.
No independent speed calibration is available.

## 2026-12-28 · U-005a.09 · Motion cannot shift this mean clock rate

**Derived.** [L-017](experiments/u005/race.md) proves equal
expected readings at a common stop with finite expected exposure,
even with adaptive motion. The stronger joint law for three
distinct links passed both fixtures and cohorts. Selecting only
trials with actual hops produced an apparent shift. In mobile
confirmation, A minus B was +0.0009 ± 0.0054 overall and
−0.2403 ± 0.0109 among those with a hop. Code `0a27a41`,
131,072 paired graphs, NAS `experiments/U-005a.09/`.

**Decision.** [Extend the echo window](experiments/u005/late.md)
to challenge the failed distance calibration before selecting a
new clock or scheduler.

## 2026-12-28 · U-005a.10 · Do late echoes rescue the ruler?

**More replies, still no calibration.** Extending exposure from
three to five on [fresh matched graphs](experiments/u005/late.md)
raised the distinct four-hop confirmation count from 23 to 103
of 1,024 at 95% and 395 to 937 at 80%. Even the latter estimated
1.602 ± 0.032 hops for four. All early records replayed exactly.
Code `61fa240`. NAS `experiments/U-005a.10/`.

**Decision.** Keep the clock and relay results as limits. Test
whether making the two changes inverses can remove an assumption
before introducing a different scheduler or more clock mechanisms.

## 2026-12-28 · U-001g.01 · Can every merger undo a split?

**No.** [L-018](experiments/u001/inverse.md) identifies the exact
local criterion. Only 87,200 out of 436,988 oriented contractions
could be undone over all connected labeled graphs through six
sites. The triangle already fails. Code `4c60315`. NAS
`experiments/U-001g.01/`. Check whether local inverses suffice
to recover a split-only start.

## 2026-12-28 · U-001g.02 · Does the choice of inverse matter?

**Smallest counterexample.** A [triangle with two leaves](experiments/u001/reduction.md)
can reduce to one site or get stuck at a four-site star. Of 360
reachable five-site labeled graphs, 120 have both outcomes.
Code `5bfe17a`. NAS `experiments/U-001g.02/`. Treat rejected
mergers as explicit outcomes and measure the induced bias.

## 2026-12-28 · U-001g.03 · Growth from a fair proposal

**Derived.** [L-019](experiments/u001/bias.md) bounds the fraction
of allowed oriented mergers by two thirds at three or more sites.
A triangular prism saturates the bound. A fair coin gives at least
one sixth of a site in expected growth per attempt if rejections
are retained. Direct enumeration verified the bound through six
sites. NAS `experiments/U-001g.03/`.

**Decision.** Run [U-001g.04](experiments/u001/fair.md) next.
Compare growth of site count against growth of old distances,
retaining unrestricted fair and 95% controls. No extra spatial
dimension, rate fit or force was supplied.

## 2026-12-28 · V-001 · Which claims have machine-checked proofs?

**Verified within the model.** [Lean checked](verification/pilot.md)
the rational successful-event identity in L-001, the ordinary
neighborhood reconstruction criterion in L-018 and the L-019
bound for arbitrary finite connected simple graphs of at least
three sites. A prism attains the bound. A pair violates it if
the size hypothesis is dropped. The proof handles the three-site
path separately because its center allows both orientations.

Z3, SymPy, an independent replay of 436,988 proposals and a clean
build passed. The checks rejected an added axiom, a weakened
theorem and a stale index in disposable test copies. The
[register](verification/EVIDENCE.md) identifies the remaining
written derivations and numerical claims. No new physical law
is asserted and no new simulation cohort was inspected.

**Decision.** Keep [U-001g.04](experiments/u001/fair.md) next.
Report growth per attempt and per accepted update separately.
Track assumption changes and run the verification workflow before
generalizing results. The delegation cap is unchanged.

## 2026-12-28 · U-001g.04–05 · Freeze the matched cohorts

**Controls passed.** Preserved the original 128 IDs in [U-001g.04](experiments/u001/fair.md).
Added a separate 128-ID replication with the same predictions.
Before production, direct recovery agreed on 55,064 orientations
and the CPU and both GPUs produced identical files on IDs 3000
and 3001. The formal count proof and independent distance audit
are separate from this numerical decision. No production IDs
entered the choice of parameters or thresholds.

## 2026-12-28 · V-002 · Growth through returns to the boundary

**Machine checked.** [L-020](verification/population.md) extends
L-019 to all fixed horizons from the singleton. Subtracting one
third at every larger size absorbs the zero drift at the pair.
Lean checked the mean bound and an exact rational tail giving at
most $10^{-240}$ probability of ending below 65,536 by 524,288
attempts. A written comparison bounds arrival in the unrestricted
arm by $8/65{,}535$. No seed or measured size was used to fit
the bounds. Keep the first-passage and fixed-time questions separate.

## 2026-12-28 · U-001g.04 · Fair proposals expand old distances

**Predictions passed except for the separate dimension target.**
With [frozen code](experiments/u001/fair.md) `1213422`, every
inverse and 95% reference run reached 65,536. No unrestricted
fair run reached 4,096. The two inverse cohorts grew to mean
distance ratios of 3.515 and 3.464 relative to 127 sites. Both
averaged a further factor of 1.315 or 1.314 over the last step.
All retained cycles. No radius passed the dimension screen.
NAS `experiments/U-001g.04/{0,64}/`.

**Decision.** Preserve the original result. Execute the registered
U-001g.05 replication separately. Then test whether expansion
persists at a million sites and identify the effect of choosing
*which* mergers to accept.

## 2026-12-28 · U-001g.05 · Independent replication

**Repeated.** In [128 fresh matched triples](experiments/u001/fair.md#results)
the inverse rule passed again, with late factors 1.329 and
1.319 and no individual declines. Both active arms retained
cycles. The unrestricted fair control again never reached 4,096.
No radius passed the dimension screen. NAS `experiments/U-001g.05/`.
Proceed to [U-001g.06](experiments/u001/fair_scale.md) before
testing whether the observed 82.5% accepted split fraction alone
can explain the expansion.

## 2026-12-28 · U-001g.04a · Can growth fail even at marker placement?

**Yes, locally.** The [independent exact audit](experiments/u001/inverse_drift.md)
checked 27,475 graphs, 408,081 pairs and 218,494 contacts.
A prepared 127-site graph reached by splits alone gives expected
site gain $123/256$ and expected summed distance change
$-15877/512$ hop per attempt. Negative pair drift needs competing
shortest paths. Replacing the local merger weights by their global
mean can even reverse the predicted sign. The three watches at
one site of a seven-site fixture tick at $1/20,3/40,1/10$.
These are attainable states, with no estimate yet of how often
they arise. Recheck geometry and clocks with L-021.

## 2026-12-28 · U-001g.06 · A million sites on a fair coin

**Growth and both extrapolations passed.** [L-022](experiments/u001/fair_scale.md)
gave mean late factors 1.325 and 1.320 and accepted split
fractions near 0.825. At 1,048,576 sites fixed old distances
were about six times their initial total. Both the common
scale factor and dimension tests failed. Every crossing retained
cycles. Both cards matched CPU at a million sites. NAS
`experiments/U-001g.06/`. Test whether identical event counts
with different contraction locations give the same result.

## 2026-12-28 · U-001g.07 · Separate event count from merger location

**The schedule alone fails.** In [128 matched replays](experiments/u001/locations.md#results)
every attempt had identical population in both copies. At 65,536,
the confirmation ratio fell from 3.522 to 1.162 after assigning
successful mergers to uniform links. At fixed graph the legal
directions put only 34% as much shortening weight on shortest
routes as uniform thinning would. Both paired predictions and
the hub test passed. The late replay factor was consistent with
one. NAS `experiments/U-001g.07/`. Next check local production
and clock bias under the restricted directions.

## 2026-12-28 · U-003a.04 / V-003 · Pointwise source bound

**A negative mean source is impossible here.** [L-023](experiments/u003/local.md)
bounds valid merger directions incident to **each** site, improving
the global count argument. Under the half-merger ledger the
conditional expected source is at least degree divided by $12m$.
Actual loss of a fresh uniform contact has the complementary rate.
Lean checked the count and rational bounds and their exceptions.
Direct event enumeration agreed at all 164,030 marked sites on
graphs of two through six sites. NAS `experiments/U-003a.04/`.
Test a clock recording transfer without coalescence next.

## 2026-12-28 · U-005a.11 · Distinguish two visible losses

**A contact clock with uniform mean exists.** [L-024](experiments/u005/transfer_clock.md)
counts only lost contacts whose marks remain distinct. The other
possible loss, coalescence, explains the observed difference
between renewal policies. [L-025](experiments/u005/transfer_clock.md#two-tick-expansion)
predicted the four ensemble readings through two transfer ticks
with both a previously measured coefficient and the initial
graph alone. Mean ratios ended at 1.872 and 1.883. About 14%
of individual uniform watches had zero ticks. NAS
`experiments/U-005a.11/`. Test a single sender's echo next.

## 2026-12-28 · U-005a.12 · A clock can miss a round trip

**A strict counterexample and a failed ruler.** [L-026](experiments/u005/fair_echo.md)
allows an echo at any initial hop distance before the first
sender tick. The carrier bound passed every small-graph test.
In confirmation at four hops and exposure three, 5,957 of
8,192 receivers heard the bit and 383 distinct replies returned.
31 of those recorded zero transfer ticks. The half-time ruler
failed all four radii, including after extending the deadline.
NAS `experiments/U-005a.12/`. With the geometry, local source,
contact and relay comparisons available, check whether the
supposed inverse dynamics also balance forward and reverse
probabilities.

## 2026-12-28 · U-001g.08 / V-004 · Probability balance and growth

**A counterexample and two repairs.** At ceiling five no cycle
failed in the singleton component. At six an unmarked cycle was
[20% more likely](experiments/u001/balance.md) than its reverse.
Matching the shared neighbor or sampling complete legal moves
uniformly restores detailed balance on every checked pair through
seven and by a general counting argument. The unbounded measures
have infinite mass. Growth persists from the special singleton
start. Lean checked the rational cycle obstruction and the
one-step gain bounds after explicitly reducing the two-direction
case to equal degrees of three. NAS `experiments/U-001g.08/`.
Test the spatial price of the two changes before preferring either.

## 2026-12-28 · U-001g.09 · Growth with balanced shape weights

**Both samplers expanded.** [384 million-site histories](experiments/u001/balanced_growth.md#results)
ended at mean ratios of about 6.1 for original inverse, 7.5
for matched neighbors and 12.8 for uniform legal moves.
Matching passed the original late factor tolerance by only
0.00012 in confirmation. Uniform moves gave 95.17% births
without a direction coin, an exploratory observation. Their
transfer-rate coefficient of variation was 0.508. All arms
failed the dimension and common scale tests. NAS
`experiments/U-001g.09/`. Preserve all comparisons and check
whether a single clock convention can cover the three rules.

## 2026-12-28 · U-003a.05 / V-005 · Growth measured in transfer ticks

**The no-sink result survives a different ledger.**
[L-030 and L-031](experiments/u003/lineage.md) give a mean
creation floor even when the removed site pays the entire
cost. At four or more sites each vertex has at least one extra
birth direction. Lean checked the degree result, potential
increments and finite stopped histories. The written limit
bounds expected ticks from a singleton to 1,048,576 by 29.214.
The local counter for uniform moves must select the sharing
choice. NAS `experiments/U-003a.05/`. Test the clock's utility
and noise against raw transfer counts.

## 2026-12-28 · U-005a.13 · Read the same unit on different links

**One successful joint forecast.** [Matched neighbors](experiments/u005/branch_clock.md#forecast-decisions)
passed the tick and distance screens over three quadruplings.
The original failed at the longest distance. For uniform moves
raw transfer counts differed by .833 on high versus low
degree links. Weighting by the reciprocal number of choices
removed the detectable mean difference and passed the distance
test. Over 55% of individual discrete watches had no ticks
and the joint forecast failed. NAS `experiments/U-005a.13/`.
Check why uniform choices favor births so strongly.

## 2026-12-28 · U-001g.10 / V-006 · A sharp count bound

**A large part of the birth bias is forced.**
[At mean degree four](experiments/u001/branch_bias.md)
uniform legal moves split with probability at least $10/11$.
A 20-site construction attains equality. Lean checked both
inequalities. Direct enumeration covered 27,474 graphs.
The link deficit identity held after 148,577,300 actions.
The deficit averaged 6.25 links, giving a corrected floor
just below $10/11$. A measured degree and triangle census
gave the exact next-step probability at all 768 crossings.
NAS `experiments/U-001g.10/`. Test the numerical value .9517
under fresh preparations, without changing the action weights.

## 2026-12-28 · U-001g.11 · A hub preserves a memory of the start

**The .9517 prediction has a boundary.** In two cohorts of
[five preparations](experiments/u001/starts.md), the star
failed the realized split fraction screen. Every final
conditional probability passed, narrowly for the star.
Mean distances between current sites differed sixfold
between path and star, and every preparation missed the
one-site late multiplier. No radius qualified for dimension.
NAS `experiments/U-001g.11/`. Keep the cases separate. Test
whether the reversible choices also constrain turnover of
a marked triangle before inferring any material structure.

## 2026-12-28 · U-002a.03 / V-007 · Replacement under inverse moves

**At most one in ten before a boundary visit.** Under uniform
legal moves a corner switches at the rate of one branch clock.
Loss of a triangle is at least twice as fast on four or more
sites. [The finite history proof](experiments/u002/inverse_turnover.md)
bounds complete replacement even with changing local rates.
A diamond refuted a proposed shortcut about returns to three
sites. A separate proof bounds these visits. Enumeration
covered 1,149 marked triangles. NAS `experiments/U-002a.03/`.
Try the earlier lifetime, replacement and repair comparison
with equal immediate loss probabilities.

## 2026-12-28 · U-002a.04 · Equal initial risks, no detectable protection

**None of the inverse samplers rescued shared-edge support.**
[6,144 unplanted worlds](experiments/u002/inverse_support.md)
supplied 196,608 pairs of triangles matched on all degrees
and directed merger risks. Of 393,216 tracks only 57 were
still present with full turnover at the last crossing. No
lifetime, turnover or repair contrast passed. NAS
`experiments/U-002a.04/`. Check whether graph structure
alone can keep a permanent record at all by revisiting
accessibility under intermediate expansion.

## 2026-12-28 · U-001g.12 / V-008 · Temporary growth removes obstructions

**All connected shapes communicate.** [An explicit construction](experiments/u001/reachability.md)
uses a split followed by a different legal inverse to slide
one end of a link. Any $n$-site target can grow from the
singleton with peak at most $n+4$. Complete graphs require
that peak. Lean checked the count obstruction. All 772
targets through five sites, complete graphs to 12, five
prepared starts at 127 and both 20-site examples passed.
Only the path of the five prepared starts can occur at first
arrival. A nonconstant exact invariant of current unmarked
shape alone is impossible. NAS `experiments/U-001g.12/`.
Ask which quantities could still be conserved away from
the small-degree boundary.

## 2026-12-29 UTC · U-005b.01 / V-009 · A conserved count and a local current

**An exact continuity law survives inside the model.**
[With sharing required](experiments/u005/charge.md), $2n-m$
classifies all connected shapes under the moves. The site
count $4-k$ moves one unit along the link between a shared
neighbor and a new child. Linear witnesses uniquely fix
this form, even allowing degree-pair, bridge and triangle
weights. Lean checked the rational reduction and Python
verified every one of 14,605 small transitions including
the exceptions. Restoring a fallback removes the invariant.
NAS `experiments/U-005b.01/`. Compare growth with and
without those exceptions before supposing an additional
degree of freedom is needed.

## 2026-12-29 UTC · U-001g.13 · What does conservation cost?

**Growth survived without a leaf fallback.** [All three
restricted arms](experiments/u001/ordinary.md) conserved
the signed count at every move. Both finite growth predictions
passed. The path-start comparison met its 5% criterion.
A singleton and pair are inactive. No radius met the dimension
criterion. Every neutral graph at 1,048,576 had at least one
leaf, ruling out unit flux there. NAS `experiments/U-001g.13/`.
Test what capacity would suffice and whether leaves are needed
for a failure.

## 2026-12-29 UTC · U-005b.02 · Static fields require a separate test

**A local conserved current does not ensure a unit field.**
[The capacity test](experiments/u005/flux.md) checked over
14 million cuts and 116,631 small neutral graphs. A single
inverse can triple the needed capacity. A cycle attached by
one bridge needs arbitrarily large flux with no leaves.
On mixed histories 53 of 64 graphs failed at 65,536 in each
cohort, including leafless cases. Pure controls all passed.
NAS `experiments/U-005b.02/`. Do not introduce a force from
this count. Use the independent diffusion probe to compare
the surviving geometries.

## 2026-12-29 UTC · U-001e.06 · An independent test of geometry

**The walk measurement also failed the dimension screen.**
Across [6,442,450,944 walks](experiments/u001/inverse_diffusion.md)
no tested time qualified. Despite much greater current
separations, uniform graphs returned less often at 64 steps
than original graphs, reversing the prediction. The uniform
and neutral return probabilities agreed within the 5% test.
NAS `experiments/U-001e.06/`. Compare passive transmissions
separately. A frozen random walk is an external measurement.

## 2026-12-29 UTC · U-005a.14 · Compare four rates of message return

**No contact ruler passed.** All four graph dynamics missed
the [round-trip criteria](experiments/u005/size_echo.md)
at all four distances and both horizons. At four hops and
size 16,384 original beat uniform in one-way receipt by
19.70 ± 1.04 percentage points on confirmation. Uniform
and neutral receipt were close. Only 230 of 4,096 original
and 39 of 4,096 uniform targets returned distinct replies.
NAS `experiments/U-005a.14/`. Keep the local time and signal
questions open. Check the predictive cost of storing one
link orientation to enforce unit flux.

## 2026-12-29 UTC · U-005b.03 · A unit field has an observable cost

**A seven-site counterexample to ignoring the field.**
[Two orientations of the same shape](experiments/u005/orientation.md)
admit one or four legal inverses. In both cohorts at a million
sites the directed histories blocked about 21% of ordinary
inverse choices and produced 96.11% splits. The old distance
comparison passed at 5%. No radius qualified for dimension.
NAS `experiments/U-005b.03/`. Test whether following the
arrows can even connect an arbitrary pair in both directions.

## 2026-12-29 UTC · U-005a.15 · A limit on communication by arrows

**A legal inverse can cut off a site.** A [reachable witness](experiments/u005/arrow_paths.md)
requires a peak of seven. Pure splits preserve all mutual
paths. All 64 mixed histories at a million sites lost some
two-way paths, including among sites with incoming links.
In confirmation 1.306% of ordered pairs lacked mutual paths.
Component counts agreed with exhaustive searches at 127.
NAS `experiments/U-005a.15/`. Test how much waiting restores
by measuring the first incoming link on the same identity.

## 2026-12-29 UTC · U-005a.16 · The first incoming link

**Many waiting sites regained an incoming link.** [Conditioned
on a neighboring split](experiments/u005/arrow_wait.md), first
entry has probability $1/k$ at parent degree $k$. Across 128
histories the two cohorts began with 2,887 and 2,794 sites with
no incoming link. After growth from 16,384 to 1,048,576,
10.72% and 12.98% were still waiting by graph mean. All
forecasts passed. This is a necessary condition only. NAS
`experiments/U-005a.16/`. Keep the arrows as an optional
comparison. Return to the unmarked dynamics and [test
redundant choices](experiments/u001/distinct_moves.md) before
adding any more state.

## 2026-12-29 UTC · Second iteration review

[Report and figures](docs/second-iteration.md) cover L-020
through L-044. Two bounded reviews covered boundary growth
and a search for counterexamples. The original 128 paired
IDs and a separate replication were kept distinct. Both GPUs
were useful after CPU checks. Dividing the work by trial
instead of assuming equal throughput gave different device
allocations on graph growth and diffusion.

The [verification register](verification/EVIDENCE.md) now has
44 entries with 34 Lean declarations across 13 entries. Formal
coverage ends at each registered statement. Local checks passed
the axiom and signature audits, symbolic controls, exhaustive
small-graph replays, 12 unit tests, seven C++ controls, original
pilot tables and documentation links. Added first-entry and
mutual-path regressions using a validation history. The old
orientation comparison needed its analysis command to recreate
three summary files after the shared code was extracted. The
complete records then matched exactly.

The [next question](experiments/u001/distinct_moves.md) returns
to unmarked geometry. Does counting indistinguishable parent
choices once alter the bias toward splitting? This protocol
has no trial results yet.

## 2026-12-29 UTC · Round three · U-001g.14 / V-010–011

Return to [distinct changes](experiments/u001/distinct_moves.md).
The dependency audit for `paired-moves` flags L-028, L-029,
L-032, L-034 and L-035. Check the counting and balance first.
Freeze both replacement inequalities and the two-step population
predictions before the six-site check. Use three independent
assignments for full-output enumeration, density bounds and
observable clocks. Keep simulation design, population bounds
and integration with the lead.

## 2026-12-29 UTC · U-001g.14 · A split without naming a parent

**Redundant parent choices are observable in the rates.**
[Grouping by exact outputs](experiments/u001/distinct_enumeration.md)
gave 700,797 births and 66,605 deaths on 27,476 connected
labeled inputs through six. All 109 neighboring shape pairs
at ceiling six passed detailed balance. The old corrected
density inequality failed on 61 held-out inputs. At mean
degree four the original 20-site equality case fell from
$10/11$ to $17/19$. The new bounds survived. The prism
attained $5/7$ at lower density. NAS `experiments/U-001g.14/`.
Proceed to [a matched growth test](experiments/u001/distinct_growth.md)
with two mark conventions. Check the mathematical bounds
separately in V-010 and V-011.

## 2026-12-29 UTC · V-010 and V-011 · Sharp lower bounds

The [connected graph proof](verification/distinct.md) gives
$5/7$ for at least three sites and $453/527$ at mean degree
at least four. The prism and a 138-site graph respectively
attain the bounds. Even ten sites suffice to break the old
$10/11$ bound. A pair favors shrinking. By grouping
[two changes at a time](verification/two_steps.md), the
expected count from one still gains at least one per three
changes. The probability of missing $h$ by $8h$ changes is
at most $(3/4)^h$. The Lean statements and their scopes
are in L-046 and L-047. Proceed without raising the cap.

## 2026-12-29 UTC · U-001g.15 · Expansion and a failed forecast

[Both cohorts](experiments/u001/distinct_growth.md) of
64 pairs reached 1,048,576 sites. The .9517 prediction
failed twice for distinct changes, near .95082. Old
distances still passed the late growth test. The 5%
current-distance comparison missed once. CPU and both cards
agreed on validation. A shell exited 143 after writing all
records. Verified all assignments and completions and ran
the frozen analysis separately. NAS `experiments/U-001g.15/`.
Test which differences are visible to an internal observer.

## 2026-12-29 UTC · U-005a.17 · Clock, record and local production

[Direct grouping](experiments/u005/distinct_contact.md)
confirmed a single nominated outcome on 14,604 choices.
No common fixed positive-rate transfer score works for
both samplers. Blind handoff allowed a distance increase.
Two prior nominations always sufficed to choose a compatible
carrier. Even the minimum local birth credit precludes an
expected sink above two sites. Mean one-channel ticks to
a crossing admit a harmonic bound. Written derivations
with exact small-graph controls. Test conditional odds
without reading the clock.

## 2026-12-29 UTC · U-005a.18 · Which change will one site see?

The [degree filter](experiments/u005/local_odds.md) had
zero coverage through five sites. Added the six-site
control before history trials. It gave 11,520 active roles.
Without the filter, mergers can imitate both bits. Independent
confirmation gave 443/665 versus 290/593, agreeing with
$2/3$ and $1/2$. Most detectors were censored. NAS
`experiments/U-005a.18/`. With neither sampling nor local
accounting supplying a stable object, test [the entire family
of a triangle](experiments/u002/descendants.md).

## 2026-12-29 UTC · U-002a.05 / V-012 · All descendants at once

The unweighted count of [all compatible tracks](experiments/u002/descendants.md)
has zero drift on some triangles. Weighting those 11 and
the rest 10 gives strictly negative drift of at least six
units per track divided by total votes. The bound is sharp
on pendant triangles. The six-site census had 720 sharp
cases among 74,200 marked triangles. Four larger fixtures
passed. NAS `experiments/U-002a.05/`. The Lean proof covers
the census reduction and finite budget inequalities.
A family could still wait forever under an observed clock
that stalls. Test [the rate sum](experiments/u005/unbounded.md)
before measuring the remaining lifetimes.

## 2026-12-29 UTC · U-005a.19 / V-013 · Clocks, agreement and extinction

The expected next increase of the sum of squared degrees
is unbounded across finite starts. A [harmonic link
weight](experiments/u005/unbounded.md) compensates for the
cost of high degrees. The resulting bound on mean vote
growth forces an unbounded supply of observations on
every continually renewed calibrated channel almost surely,
under either vote convention. Specified readings agree in
ratio at long times. This also removes the silent-clock
loophole from U-002a.05. In the distinct model all triangle
families eventually end almost surely. The finite scalar
and waiting inequalities are checked in Lean. The graph
count and asymptotic arguments are written. The exact
controls passed through six and on larger fixtures. NAS
`experiments/U-005a.19/`. The remaining question is how
to protect a structure without naming it. Try [one local
restriction](experiments/u002/face_rule.md) and compare
[the two kinds of record](experiments/u002/family_trials.md).

## 2026-12-29 UTC · U-002b.02 / V-014 · Preserving adjacent triangles

[One local test](experiments/u002/face_rule.md) conserves
triangles minus cycle rank. From one, connected graphs
stay free of induced long cycles and four-cliques. The
bare triangle lies in another component. Prepared wheels
keep every family yet never replace their hubs. At six
sites 381 inputs stalled and 72 had equal positive birth
and erasure counts. The finite quadratic crossing bound
applies to active states. The unrestricted growth detector
always lands in one. All checks passed through six and on
larger fans, wheels, strip, book and ring. NAS
`experiments/U-002b.02/`.

## 2026-12-29 UTC · U-002a.06 · Matched switch at 1,024

[Every family and one marked history](experiments/u002/family_trials.md)
showed how much the tracking decision mattered. Following
all branches significantly improved survival and turnover
under the original dynamics. Full turnover still occurred
in only about .6% of families. The restricted copy gave
38.67% and 38.57% by 65,536. Both endpoints passed twice.
Direct tracking agreed after enabling the previous inspection
macro. NAS `experiments/U-002a.06/`. The externally imposed
switch and differing exposure could matter. Start both
preparations under the same rule from the beginning.

## 2026-12-29 UTC · U-002b.03 · First budget failed

Every excluded test missed 65,536 on the old cap. A faster
[proposal census](experiments/u002/prepared.md) verified
the same weighted moves. Four new validation IDs reached
the goal under extended caps in each arm. Freeze separate
samples of 256 and 64 histories per cohort. Test an
[exact word process](experiments/u002/strip.md) suggested
by the prepared failures independently of these histories.

## 2026-12-29 UTC · U-002b.03 · Starts under one rule

[Every extended history](experiments/u002/prepared.md)
arrived. Survival passed in both singleton cohorts, full
turnover failed at just 5.79% and 5.48%. Fewer than .4%
of polygon families turned over despite perfect survival.
One-time protection of an existing graph therefore gave
a poor forecast of a single rule from initialization. NAS
`experiments/U-002b.03/`.

## 2026-12-29 UTC · U-002b.04 / V-015 · The two ears

[Every word and graph output](experiments/u002/strip.md)
agreed, including the held-out 1,920 words at lengths 7–10
and three longer sequences. End effects determine the
growth bias. A corrected run count yields a lower drift
and an upper bound of quadratic order on mean size at
actual local ticks. Lean verifies the stopped budgets.
The argument requires the triangle component. NAS
`experiments/U-002b.04/`.

## 2026-12-29 UTC · U-005a.20 · Finding live clocks

The [contact forest](experiments/u005/face_clock.md)
gives a measurable channel at any site above one in
the closed class. Squared uncovered degrees bound the
aggregate activity. Unbounded readings still follow.
At six sites, 19,350 ordered contacts were individually
blocked. A hub on a wheel can have none available.
Disjoint equal-rate votes give a negative binomial
comparison at first passage. NAS `experiments/U-005a.20/`.

## 2026-12-29 UTC · U-001g.16 · Diameter and actual readings

The [ear distance](experiments/u001/strip_geometry.md)
is the diameter. Its mean grows linearly in order at
observed ticks. All predictions passed twice, including
the independent uniform-pair check. From 64 to 128
ticks in confirmation, the mean count multiplied by
3.88 and the diameter by 2.03. This cannot identify
spatial dimension. NAS `experiments/U-001g.16/`. Next
[damage a single edge](experiments/u002/scar.md) and
distinguish recovered local records from a global repair.

## 2026-12-29 UTC · U-002b.05 · What would count as a repair?

The [unfilled loop count](experiments/u002/scar.md) is
invariant under face protection. Breaking an edge outside
the rule raised that count in every case tested. The
number of incident triangles predicted the increase in
the closed class but overestimated it on a four-clique.
A local triangle could still reappear in four moves from
a square. All smaller searches through six sites failed.
NAS `experiments/U-002b.05/`.

## 2026-12-29 UTC · U-002b.06 · Matched injuries

[Two groups of 4,096 worlds](experiments/u002/repair.md)
showed a strong difference between two interventions.
Protection helped recover three roles after an allowed
subdivision and hindered recovery after omitting the
shared link. Just one sampled recovery after external
damage in development and none in confirmation. The
positive prediction failed. The gap persisted at equal
local readings. No repair of the global deficit occurred.
NAS `experiments/U-002b.06/`. Return to the simpler rule
and seek evidence for persistence beyond triangles.

## 2026-12-29 UTC · U-002a.07 · Carrying an old loop measurement

[Binary sums on closed walks](experiments/u002/holes.md)
gave a way to ask which old distinctions remain available.
Fixed missing shared-neighbor data in the measurement,
a Python trace reader and missing positive coverage for
replacement. Direct enumeration then agreed. At 256 times
the initial count in confirmation, 98.00% of rank survived,
93.91% was detectable on new sites alone and only .46%
within eight links. This uses history and passive data.
It supplies no local memory mechanism. NAS
`experiments/U-002a.07/`.

## 2026-12-29 UTC · U-002a.08 · How long must the loop be?

[Every-source searches](experiments/u002/loop_scale.md)
agreed on CPU, RTX 3090 and RTX 4090. At 16,128 sites
in confirmation, the shortest detecting loop averaged
11.04 links. Half the rank needed 21.55. The old distance
multiplier predicted the latter to within 10% in both
groups. No final-interval losses in either group. A
finite erasure bound postpones loss and cannot establish
permanence. NAS `experiments/U-002a.08/`.

## 2026-12-29 UTC · U-001g.17 / V-016 · Old distances in a strip

The first [graph check](experiments/u001/strip_core.md)
selected zero cases. Corrected its filter and added
coverage assertions. Longer words then confirmed the
hub mapping. The two end risks decay geometrically with
depth. Lean checks the scalar and finite stopping bounds.
In confirmation the diameter grew by a factor of 4.15
while the same interior pairs separated by just 3.4%.
The local degree spread agreed with the calculated tail.
NAS `experiments/U-001g.17/`. Next compare [two ways of
exchanging signals](experiments/u005/strip_relay.md)
between old neighbors.

## 2026-12-29 UTC · U-005a.21 / V-017 · Adjacent and out of contact

In the [strip experiment](experiments/u005/strip_relay.md)
a proof using the age of every gap since preparation
failed for newly created gaps. Restarting on successively
longer intervals fixed it. With 240 runs on each side
the written argument gives over 99.9% probability of
permanent adjacency without receipt by the selected
links. Lean checks scalar parts of the proof. The 1,792
longer words passed. At 16 ticks in both deeper groups
the selected relay delivered to zero protected receivers
and broadcast to all of them. The shallow positive
control gave 529 and 521 deliveries in 1,024 starts.
NAS `experiments/U-005a.21/`. Next ask how much [loop
information can return](experiments/u005/loop_read.md)
to a single record on the unprotected graphs.

## 2026-12-29 UTC · U-005a.22 · Routes that can return

[Comparing all causal routes](experiments/u005/loop_read.md)
first failed on representatives that differed by a triangle
equation. The corrected quotient check matched explicit
routes on both sets. In confirmation the single source
could distinguish 6.09% of initial rank on selected links,
55.49% by broadcast. A pooled archive reached 95.47%
with broadcast. All forecasts passed. NAS
`experiments/U-005a.22/`. Test [one label and a delayed
probe](experiments/u005/loop_bit.md) next.

## 2026-12-29 UTC · U-005a.23 · Launch time

[One bit on an unfilled edge](experiments/u005/loop_bit.md)
and two parity flags per site sufficed to see many returns.
All gauge and zero controls passed. The first quadrupling
gave 407 returns in confirmation, a delayed quadrupling
only four. The one sign was supplied by the experiment.
NAS `experiments/U-005a.23/`. Try a [simultaneous local
control](experiments/u005/same_record.md) to test whether
the later record has lost communication opportunities.

## 2026-12-29 UTC · U-005a.24 · Matched signs on the same changes

[Two simultaneous launches](experiments/u005/same_record.md)
showed that enough communication opportunities remained
to read many fresh signs at the same late record. Of
1,395 intact confirmation pairs the fresh broadcast
read 670 and the old broadcast four. Only one old sign
had an eligible odd witness square at launch in either
cohort considered separately. The 32 additional control
IDs passed. NAS `experiments/U-005a.24/`. Do not assign
the difference to age without checking support length.
Next run [U-005a.25](experiments/u005/return_length.md).

## 2026-12-29 UTC · End of the third iteration

The [report and figures](docs/third-iteration.md) cover
the independent graph enumeration, sharp counting proof,
local observer review, both GPU campaigns, all CPU controls
and the follow-up tests. Added L-045 through L-075.
The full local replay passed with 75 registered claims,
74 checked Lean declarations, Z3, SymPy, graph replays,
12 unit tests and the C++ controls. New controls include
direct comparison of causal routes, gauge changes and the
shallow and deep communication experiments. Kept large
data and executables outside Git. Resume at [the current
step](AGENTS.md#current-step).

## 2026-12-29 UTC · Round four · U-005a.25 / V-018

Resume the [odd return length test](experiments/u005/return_length.md)
on the unprotected distinct rule. The prior control
compared an old assignment with a new four-link witness.
Keep the launch carrier fixed across treatments, seek
equal lengths, and distinguish equality of assignments
up to flips from a match of different loop measurements.
One independent reviewer will challenge the transmission
bound. Start with exact geometry before measuring the
available overlap or testing any new return frequency.

## 2026-12-29 UTC · U-005a.25 / V-018 · The root matters

A square with one extra leaf requires six links from the
leaf. No simple cycle contains that record. The [shortest
path certificate](experiments/u005/return_length.md)
passed an exhaustive check through five sites. Lean
checks arbitrary thresholds and the gauge transformation
after correcting the grouping of XOR comparisons. Freeze
before six sites, the long stem and multiple-route fixtures.

## 2026-12-29 UTC · U-005a.25 · Coverage before timing

All 256,164 queries on the [held-out six-site census](experiments/u005/return_length.md)
and three new fixtures passed. NAS `experiments/U-005a.25/`.
Check how often equal lengths correspond to *different*
assignments before testing return rates. Prespecify
earlier launches to cope with missing overlap.

## 2026-12-29 UTC · U-005a.25 · Remote erasures and overlap

The [independent causal check](experiments/u005/return_bound.md)
passed 11,457,420 withheld comparisons. Allowing only
two units of progress for a broadcast at erasure failed.
Even five transmitting broadcasts can be enough after
distant erasures on an arbitrarily long approach. A
nominated clock can read zero or an arbitrarily large
number. The [coverage study](experiments/u005/return_length.md)
found distinct equal-length matches in 259, 130 and 41
of 1,024 worlds at delays 4, 16 and 64. Both thresholds
passed. NAS `experiments/U-005a.25/`. Test the same
size and two local readings in [matched trials](experiments/u005/paired_returns.md).

## 2026-12-29 UTC · U-005a.25 · Count as well as length

The 128 extra controls passed. [Two groups of 32,768](experiments/u005/paired_returns.md)
reached every size. Equal length alone did not settle
the five-point equivalence claim at the first launch.
With equal count as well, the margin passed in both
groups. When shortest walk counts differed, the sign
with more won by 7.72 and 8.68 points in the first
size test. Agreement on all shortest walks still
left 178 disagreements among 2,449 confirmation pairs.
NAS `experiments/U-005a.25/`. Test whether an observer
elsewhere has [better access](experiments/u005/observer_map.md).

## 2026-12-29 UTC · U-005a.26 · Every source

A link added around an odd square breaks equality
with the distance bound. Shortest returns can take
both kinds of route from one site in 1,800 reserved
six-site cases. Middle counts, stripping, simultaneous
probes and [separate CPU and GPU runs](experiments/u005/observer_map.md)
passed. Use 512 worlds twice. NAS `experiments/U-005a.26/`.

## 2026-12-29 UTC · U-005a.26 · When no site hears the signal

Two GPU groups completed. Corrected one overly strong
analysis assertion about detection size after arming.
All data were retained. Of 978 signs live at 256,
only five had [any reader](experiments/u005/observer_map.md#results)
within one more quadrupling. Confirmed all 20 late
receipts individually. The predicted 50% coverage
of distance-bound equality failed too. Seven other
forecasts passed. NAS `experiments/U-005a.26/`.
Test a [structural witness](experiments/u002/parts.md)
without choosing an external sign.

## 2026-12-29 UTC · U-002a.09 / V-019 · Remove the chosen sign

A circuit can be recognized using just its two links
at a site and adjacency among that site's neighbors.
Lean checks the local equivalence and extension through
the graph with the site removed. [Separating the parts](experiments/u002/parts.md)
identifies exactly what the family misses. A shortest
odd chain of triangular faces forces a dense subgraph.
Every unfilled circuit from one is witnessed somewhere
through at least two erasures. All checks through five
passed. Freeze before six and seven. NAS `experiments/U-002a.09/`.

## 2026-12-29 UTC · U-002a.09 · Sharp density threshold

The [six-site census](experiments/u002/parts.md#held-out-results)
had no misses. At seven just one of 853 shapes hid
a dimension. Joining sites one and two steps apart
on a ring realizes equality in the density threshold
and is reachable from one. The uncovered-link
restriction already missed dimensions at six. Test
[ordinary growth](experiments/u002/part_trials.md)
and availability of short witnesses, with no sign.

## 2026-12-29 UTC · U-002a.09 · Square supply

All 1,024 [unmarked growth histories](experiments/u002/part_trials.md)
hit the four targets. The 16 extra comparisons matched.
Pooling recognized every unfilled dimension throughout
these snapshots. At the last size 58.5% of sites could
witness a square and 92.4% a circuit through eight
links. Square coverage was stable to two points.
NAS `experiments/U-002a.09/`. Follow [one individual
perimeter](experiments/u002/circumference.md) through time.

## 2026-12-29 UTC · U-002a.10 / V-020 · Charge fatal replacements

All direct checks through five passed. The tempting
almost-wheel counterexample ignores a second type of
erasure that necessarily adds a chord. This suggests
a stronger [price for return](experiments/u002/circumference.md#return-to-shorter-length)
using only length, with separate equality cases on
either side of length fourteen. Freeze these and the
initial forecast before six, seven and larger circuits.
NAS `experiments/U-002a.10/`.

## 2026-12-29 UTC · U-002a.10 · Either lose the circuit or leave every fixed length

The [new price](experiments/u002/circumference.md#consequences)
passed all 652,140 changes from eligible six-site
tracks and 75,697 from seven-site shapes. The original
correction also passed but was unnecessary. Ears
and paired fans make the stronger length-only bound
optimal in its class. Survival and infinitely many
returns to any fixed perimeter have joint probability
zero. After reaching 16, return to four before loss
has probability at most 1.104%. Test [actual spatial
spread](experiments/u002/perimeter_trials.md) separately.
NAS `experiments/U-002a.10/`.

## 2026-12-29 UTC · U-002a.10 · A long circuit can fit near one site

Two fans keep the entire perimeter within two links
of one vertex at arbitrary length. An intact sign
nonetheless gives a metric lower bound from a rooted
odd walk. All scalar replay and [CPU/GPU distance
controls](experiments/u002/perimeter_trials.md) passed.
Freeze two independent groups of 1,024 to measure
perimeter, pair distances, spread and turnover.

## 2026-12-29 UTC · U-002a.10 · Chords account for most losses

Both [GPU groups](experiments/u002/perimeter_trials.md#results)
reached every size. The 1.486 ratio forecast passed
for diameter and failed low for perimeter. The majority
survival prediction was inconclusive. Among 973 lost
tracks, 880 acquired a chord. This motivates a separate
[extinction argument](experiments/u002/extinction.md)
using a recipe for a fatal chord and a bound on rapid
neighbor changes. Freeze before exact local checks.
NAS `experiments/U-002a.10/`.

## 2026-12-29 UTC · U-002a.11 / V-021 · Hold out high degrees

The five-site [local tests](experiments/u002/extinction.md#controls-through-five)
passed 7,200 degree and rate comparisons, 1,800
oriented recipes and 360 permitted interleavings.
Lean verifies the rate charges and the two irregular
regimes. Freeze larger graphs and engineered hubs.
NAS `experiments/U-002a.11/`.

## 2026-12-29 UTC · U-002a.11 · Every material circuit eventually ends

The first hub failed a proposed equality control.
The two other rim neighbors and the leaf fallbacks
make comparisons strict there. Added a shared
hub where equality holds. Reran the interrupted
and withheld tests successfully including 173,520
six-site recipes and 227,640 remote interleavings
on the large plain hub. A uniform short-exposure
bound near high degrees closes the [extinction
argument](experiments/u002/extinction.md). It
concerns individual circuits with the specified
correspondence. Check for a uniform bound on mean
calibrated ticks. NAS `experiments/U-002a.11/`.

## 2026-12-29 UTC · U-002a.11 / V-022 · Uniform tick tail

The [auxiliary exposure proof](experiments/u002/extinction.md#repeated-opportunities)
also bounds the expected ticks of any one-vote watch
uniformly over finite starts. The huge constants serve
only to distinguish finite and infinite expectation.
Lean checks the finite combination. Now remove the
decision to stop at a chord. Freeze a
[shortcut test](experiments/u002/fan_repair.md)
that leaves the dynamics alone.

## 2026-12-29 UTC · U-002a.12 · A loop can become several

The [fan rule](experiments/u002/fan_repair.md) passed
10,080 sign checks at five sites. Shortest old
circuits cannot multiply at constant minimum in a
birth. This gives divergence of the old minimum for
pure growth. Counting votes for an extension with
one shared marked link first missed the slide along
a selected arm. Freeze the corrected forecast and
the branching examples before the larger tests.
NAS `experiments/U-002a.12/`.

## 2026-12-29 UTC · U-002a.12 · A single choice can lose an old response

The six-site family census gave 2,067,840 sign
comparisons. At seven sites two erasures required
both daughters. The corrected shared-link prediction
passed. A single marked link can have a shortest
odd length that cannot grow on the next move but
can shrink. A length-only price therefore fails
for that minimum. Freeze [matched family trials](experiments/u002/fan_trials.md).
NAS `experiments/U-002a.12/`.

## 2026-12-29 UTC · U-002a.12 · An unrelated new square

A five-change recipe produces two unfilled pieces,
but one responds to no old measurement. Both are
needed on a [fresh measurement just before erasure](experiments/u002/fan_trials.md#controls-and-allocation).
The 56 earlier-control rows and all CPU and GPU files
matched. Freeze two groups of 4,096 through 1,024-fold
growth. NAS `experiments/U-002a.12/`.

## 2026-12-29 UTC · U-002a.13 / V-023 · How big is a family?

While the frozen paired trials run, count distinct
sites in any moving family. Freeze the [exit test](experiments/u002/family_size.md)
and a stronger vote comparison for overlapping
circuits. Restored chronological order in the
previous nine entries after an insertion error.

## 2026-12-29 UTC · U-002a.13 · Overlapping branches

A shared birth both slid one piece and extended
another in 360 of the first [5,664 tests](experiments/u002/family_size.md).
All vote bounds passed. Freeze larger overlap and
equality examples. NAS `experiments/U-002a.13/`.

## 2026-12-29 UTC · U-002a.13 / V-023 · Repairs cannot confine membership

The [membership bound](experiments/u002/family_size.md)
passed 19,553,553 changes of families on seven-site
shapes. The count of nearby erasures can be twice
the count of insertion votes. An indefinite survivor
must reach peaks at least logarithmic in nominated
ticks almost surely. Lean checks the finite argument
after the graph counts. Release all commitments to
a specific circuit in a [new test](experiments/u002/reselect.md).
NAS `experiments/U-002a.13/`.

## 2026-12-29 UTC · U-002a.14 · Test all possible current circuits

Fixed an incorrect assumption that every birth in
the checker has three neighbors. All 3,384 changes
on four- and five-site cases passed both relative
[price tests](experiments/u002/reselect.md).
Freeze larger shapes and bottleneck controls.
NAS `experiments/U-002a.14/`.

## 2026-12-29 UTC · U-002a.12 · Shortcut recovery replicated

[Two groups of 4,096](experiments/u002/fan_trials.md#results)
finished. Survival rose from 53% to 95–96% with
full repair. Complete turnover occurred in 18–19%
of starts. The triangle-only threshold was
inconclusive and the perimeter forecast failed.
Four worlds required combining old responses.
The family occupied about 70 sites. Continue the
comparison with arbitrary reselection.
NAS `experiments/U-002a.12/`.

## 2026-12-29 UTC · U-002a.14 / V-024 · Choosing a new circuit anywhere

[Near-minimum support](experiments/u002/reselect.md)
cannot stay bounded forever on indefinite
survival. All 51,002 reserved seven-site votes
passed. Four lengthening votes and arbitrarily
many additions to the shortest set show why
counting only exact minima is difficult. The
bound uses the single-birth projection from
L-093 and permits erasures. Proceed to multiple
assignments and to [actual ball radii](experiments/u002/ball.md).
Lean checks the price inequalities and both
walk characterizations (V-025).
NAS `experiments/U-002a.14/`.

## 2026-12-29 UTC · U-002a.15 · Readable balls

After fixing a table key in the checker,
1,844 root and 820 readable set tests passed.
Reserve [larger cases](experiments/u002/ball.md)
with partial assignment loss and alternate routes.
NAS `experiments/U-002a.15/`.

## 2026-12-29 UTC · U-002a.14–15 · Minimum reading diameter

[All lengths, balls and diameter checks](experiments/u002/ball.md)
passed, including seven-site shapes and 20 partial
losses of pooled assignments in the six-site parent
checks. The minimum possible diameter is exactly
half the shortest length rounded down. Compare
[old and random exclusions](experiments/u002/ball_trials.md).
NAS `experiments/U-002a.15/`.

## 2026-12-29 UTC · U-002a.15 · Exclusions validated

The matched controls, actual observer certificate,
small restricted searches and 56 comparison rows
passed. Freeze [2,048 histories per group](experiments/u002/ball_trials.md)
including paired access exclusions. NAS
`experiments/U-002a.15/`.

## 2026-12-29 UTC · U-002a.16 · Require a true return to four

All 240 pairs on five sites refuted the stronger
prediction of exactly one extra repairing inverse.
Even the old endpoint can have a new repair.
Freeze [the hub example](experiments/u002/stretch.md)
to test reversal per global change. NAS
`experiments/U-002a.16/`.

## 2026-12-29 UTC · U-002a.16 · Different clocks can reverse a repair comparison

All 1,018 seven-site cases passed the repairing
vote bound. Four had a reversal after normalization.
All five hub examples matched the [predicted counts](experiments/u002/stretch.md).
Proceed to the [natural pairs](experiments/u002/stretch_trials.md).
NAS `experiments/U-002a.16/`.

## 2026-12-29 UTC · U-002a.16 · All short controls match

Independent contractions and direct walk searches
matched on the 76 eligible validation and timing
pairs. No reading using only new sites appeared.
The small cumulative repair difference had the
opposite sign to the forecast. Freeze [two groups
of 65,536](experiments/u002/stretch_trials.md)
without changing margins. NAS `experiments/U-002a.16/`.

## 2026-12-29 UTC · U-002a.15 · Turnover without accessible local memory

The [paired exclusions](experiments/u002/ball_trials.md#results)
passed every forecast. Final survival was about
94%. On new sites alone 3,809 of 3,848 surviving
signs remained accessible. Any radius-four reading
occurred in only ten. Both shortest length and the
number of near-optimal sites increased. This
distinguishes static access from an actual response.
NAS `experiments/U-002a.15/`.

## 2026-12-29 UTC · U-002a.16 · A short recovery can be temporary

Across 123,737 eligible pairs, the shared link
helped [first returns](experiments/u002/stretch_trials.md#results)
and decreased sign survival. Both five-point
margins failed. The predicted direct majority
failed. Only five successes entirely on new
squares remained at 64, verified by direct replay.
No evidence to advance to a material source.
Check a [class of feedback rules](experiments/u002/weights.md)
before tuning weights. NAS `experiments/U-002a.16/`.

## 2026-12-29 UTC · U-002b.07 / V-026 · Weight pressure and its removal

After a set-key correction, the [rate test](experiments/u002/weights.md)
passed through five sites. A prepared graph with
only one allowed slide retained an odd square
through 256 and replaced all its sites. Freeze
permutations, attachments and the larger price
checks. NAS `experiments/U-002b.07/`.

## 2026-12-29 UTC · U-002b.07 / V-026 · Replacement versus rate bounds

All withheld [weighted tests](experiments/u002/weights.md)
passed, as did all forty relabelings up to
16,384. If near-optimal membership remains
bounded under the stated weights, shortest
circuits eventually freeze on indefinite
survival. Removing insertion pressure gives a
prepared moving square changing all sites every
four events. A leaf at the active site stalls
it. Two strips give competing choices. Test
[a simpler local continuation](experiments/u002/continuation.md).
NAS `experiments/U-002b.07/`.

## 2026-12-29 UTC · U-002b.08 · Remove the global preparation from the proof

[Four-step turnover](experiments/u002/continuation.md)
requires only a local starting occurrence once
the specified successors can be chosen. Both
rules passed through seven-site shapes. Dropping
the triangle count opened two choices even in
the prepared strip. A five-site competitor can
disable a particular tuple. Natural formation,
alternative representatives and competition remain
open. [Next protocol](experiments/u002/competition.md).
NAS `experiments/U-002b.08/`.

## 2026-12-29 UTC · End of the fourth iteration

[Report and figures](docs/fourth-iteration.md).
U-005a.25–26 and U-002a.09–16 separate signal
delivery, local recognition, identity, spatial
extent and recovery. U-002b.07–08 compare a
class of rate changes with a deliberately
restricted moving square. No physical source
identified. Continue at [U-002b.09](experiments/u002/competition.md)
with the competing moves, then test supply from
one. Keep the prepared strip as a control.

The local register and replay passed through
L-108 and 115 Lean declarations including V-018
through V-026. The tools and pilot unit tests
and the compiled CPU controls passed. GPU
comparisons and rare positive replays are
documented with each experiment. Generated
histories and executables remain outside Git.

## 2026-12-29 UTC · U-002a.12 and U-002a.15 · Final replay

All [53 exceptional histories](experiments/u002/ball_trials.md#final-cpu-replay-of-exceptional-histories)
reproduced identically on the CPU including the
four split responses and every radius-four success.
No decision changed.

## 2026-12-29 UTC · Begin the fifth iteration · Start from a proton

The owner proposed moving up one level. Assume that a proton emits
a form of space that reduces ordinary space on collision. Infer the
conditions for known physics and use these to specify what to build
from space. Open a [separate inverse branch](RESEARCH_PLAN.md#inverse-problem--a-proton-as-input).
Leave [U-002b.09](experiments/u002/competition.md) pending.
Removing the graph assumption lists 106 earlier entries for
review. None supplies the new geometry or emitter. Preserve all
previous results in their original scopes.

Begin with [U-003b.01](experiments/u003/emission.md) and
[U-004a.01](experiments/u004/advection.md). Ask an independent
reviewer to test the two-center case as U-004a.02. This starts
from the owner's hypothesis and the
[original derivation](docs/derivations.md).

## 2026-12-29 UTC · U-003b.01 / V-027 · The missing merger

A new quantum followed by one merger is neutral after core
and carrier reset. Passing a mark and ending in one merger
consumes a site. A new quantum can do the same with two
mergers. [Finite ledgers](experiments/u003/emission.md)
passed on 496 histories, including 64 overlaps. Four Lean
statements cover the finite identity and implications. The
excitation, core, and capacity for repeated emission remain
assumptions. Take the passing mark to [U-004a.01](experiments/u004/advection.md).

## 2026-12-29 UTC · U-004a.01 · Freeze the shape tests

The tracer may enter a finite observing window with unknown
energy. Freeze an acceleration bound that allows this freedom
and a [separate three-speed comparison](experiments/u004/advection.md#quantitative-predictions-before-checks).
Use an exact short fitted interval as a counterexample to a
claim excluding every possible interval.

## 2026-12-29 UTC · U-004a.01 / V-028 · A bound even on a finite interval

[Advection](experiments/u004/advection.md) under the tested
slope conditions must miss by at least 45.45% somewhere on
a fourfold radius interval. The bound is sharp. It permits an
exact fit over a factor of 1.5. Independent emission gives
quadratic source scaling. All 1,976 reserved profiles passed
the separate three-speed inequality. Increasing loss per
radial length and interior production supplied counterexamples
outside its scope. A first symbolic concavity test accidentally
extended the formula beyond the outer boundary. The second
derivative factors on the actual interval resolve that failure.
Keep the one-merge emitter, change the relation between probe
motion and inward transport.

## 2026-12-29 UTC · U-004a.02 · A stronger two-source objection

An [independent check](experiments/u004/pair_review.md) found
a forced stagnation point with at least half the local tidal
strength in error, in the full derivative matrix. The hypotheses
include pointwise inward boundary directions, a steady current
carrying probes, positive continuous density where it stops and
no net production there. A crossing stream or a time-dependent
transient avoids parts of the proof. The first weaker estimate
missed a sign case. The revised argument checks both signs.
The lead repeated the SymPy and Z3 controls and reviewed the
written proof. Keep distinct probe velocities. Next test
[transport from local loss](experiments/u003/current.md).

## 2026-12-29 UTC · U-003b.02 / V-029 · A local memory of shortage

The [weighted current test](experiments/u003/current.md)
reproduced 13,596 exact cut balances and 324 staggered work
balances. A redundant simplification in the first draft of the
Lean proof failed and was removed. Starting from rest the
current is a gradient of accumulated shortage. An undamped
initial circulation escapes this description. A closed domain
with positive ongoing loss has no steady inventory. Keep the
open, small-signal model for a conditional probe test.

## 2026-12-29 UTC · U-004a.03 · Separate motion from transport

Register the [probe and signal tests](experiments/u004/response.md).
The new unknown is an acceleration response to conditions at
one point. Use an interior shell, a pair and a pulse to expose
dependencies hidden by a single static source.

## 2026-12-29 UTC · U-004a.03 · A surviving static alternative

A [position-only additive response](experiments/u004/response.md)
to the local scalar and current must be a constant times
the current. Positive sign and a common response give the
Newtonian exterior form if net consumption is proportional
to inertial mass. Direct relative-velocity kicks lose angular
momentum. A finite pulse reversed flux on three of 27 samples.
Twelve shell-pair checks and nine derivatives matched the
analytic targets. The result uses a supplied response class.
Test the field with no imposed radial dependence on a local
lattice and keep the assumptions visible.

## 2026-12-29 UTC · U-003b.03 · Freeze two independent angular choices

The [source and lattice protocol](experiments/u003/cloud.md)
separates asymmetry from the directions of emitted marks and
asymmetry from the paths of ordinary current. Test both against
an independent continuous shell before running waves.

## 2026-12-29 UTC · U-003b.04 · Can a single choice of links replace shell design?

Before inspecting the angular sweep, the relation between a
neighbor distribution and the current stencil suggested a
simplification. Register [a stopped mark test](experiments/u003/stopped.md)
for unprepared angular distributions on arbitrary fixed graphs.
The two claims concern different comparisons. Removing an
emission signature need not remove anisotropy of propagation.

## 2026-12-29 UTC · U-003b.03 · Angular error can be reduced independently

The [smallest single-radius mixture](experiments/u003/cloud.md)
through order four uses 30 endpoints at distance three.
The measured continuum axial error exponent improved from
4.0013 to 6.0175. Matching spatial moments with two lengths
needs just 24 marks instead of 960 per exact batch. Neither
choice makes the tested transport isotropic to all orders.
Proceed to U-003b.04 before adopting this extra direction rule.

## 2026-12-29 UTC · U-003b.04 / V-030 · Shape can disappear from a static field

Using the [same link weights](experiments/u003/stopped.md)
for both processes makes the mean exterior identical to a
point loss, even with a nonconvex stopping region. The interior
potential difference gives the departure count and a constructive
inverse. Exterior agreement alone admitted an impossible
four-site target. A square-grid counterexample survived the
removal of leaf sites. Anticipating the next step and changing
weights both broke the equivalence. Lean checks the rational
finite identity from visit balance. Prioritize shared links over
a scheduled direction set. Check transients and fluctuations.

## 2026-12-29 UTC · U-004a.04 · Separate grid error before using a probe

Register the [lattice Green function test](experiments/u004/lattice.md).
The stencil that cancels a fourth-moment bias can leave an
observable error from both transport and the instrument. Check
the sign and leading coefficient at a single point source.

## 2026-12-29 UTC · U-004a.04 · The sign of the grid error reverses

The [infinite lattice benchmark](experiments/u004/lattice.md)
confirmed the predicted signs and coefficients. The measured
orders for the axial current were 2.00107 and 3.99909.
The result is numerical support for an asymptotic expansion.
Use [independent time evolution](experiments/u004/waves.md)
without these field values in the dynamics.

## 2026-12-29 UTC · U-004a.05 · The local solver matches bond updates

The [small control](experiments/u004/waves.md#validation)
matched all 39,312 readings on CPU and both cards separately.
The timing pulse matched byte for byte. Freeze two geometries,
crossed emission and propagation rules, separated pairs,
pulses, the single calibration and rejection margins. Use CPU
capacity for larger tests if other work is occupying the cards.

## 2026-12-29 UTC · U-004a.05 and U-004a.06 · An unexpected directional cancellation

The static A analysis gave 1.25% maximum calibrated error
for the simpler propagation stencil, yet a transverse fraction
below two parts per billion for the walk. Treat it as an
[exploratory finding](experiments/u004/radial_direction.md).
Freeze separate point data and independent exact checks
before reading the second geometry. This could be an
instrument effect.

## 2026-12-29 UTC · U-004a.06 / V-031 · Zero torque can be an instrument property

The [matched moment identity](experiments/u004/radial_direction.md)
explains the observation in A. Even an anisotropic lattice
can give exact radial directions at all sites. All exact and
held-out controls passed. Trilinear interpolation instead
allowed transverse fractions up to 0.00520. The Lean draft
needed explicit rational equalities and cancellation. Use
independently converged trajectories before interpreting
small angular effects. The A transport analysis passed all
19 comparisons. The B histories are still being generated.

## 2026-12-29 UTC · U-004b.01 · Demand separate active and passive tests

The [composition protocol](experiments/u004/composition.md)
asks whether a constant per-proton emission can survive pair
momentum balance and weak equivalence together. Reserve
a second material pair after allowing unequal proton and
neutron weights. The limits are published benchmarks, known
before the model comparison.

## 2026-12-29 UTC · U-004a.05 · Twenty-two complete fields

All [38 comparisons](experiments/u004/waves.md#results)
met their forecasts. One calibration predicted 311 held-out
walk vectors with maximum relative error 0.00660% on stencil
19. Stencil 7 missed the 0.1% requirement. All 16 pulse sites
reversed current. The largest waveform error was 2.10%.
The 14,352 production readings from the two GPUs matched
a CPU replay exactly. This checks fixed sources and a prepared
response law. Mass and orbital motion still require tests.

## 2026-12-29 UTC · U-004b.01 / V-032 · Counting protons misses the mass

With pair reciprocity a [proton-only rate](experiments/u004/composition.md)
predicts a 13.2% differential response of the MICROSCOPE
alloys. Allowing a neutron weight to cancel that contrast
leaves 0.222% for Be and Ti. Even the perturbed two-pair
test excluded a common set of nonnegative constituent weights.
Universal passive response alone leaves an active imbalance.
Equal counts can have different total mass. Keep a proton
prototype with a rate that must account for its environment.
The [single coupling test](experiments/u004/exchange.md)
will check momentum, work and the price of physical absorption.

## 2026-12-29 UTC · U-004b.02 · Coupling at the loss can conserve momentum

A [single proposed action](experiments/u004/exchange.md)
ties response to rate per mass. Sixteen finite mode checks
preserved energy and momentum. All 48 broken controls failed
as predicted. Direct momentum capture would remove at least
64% of angular momentum per year at the inferred universal
rate for a subluminal stream. Drop that mechanism. A variable
strength, inertia and binding still need an account. Before
using the action for moving cores test the [time distribution
of collisions](experiments/u003/arrival.md).

## 2026-12-29 UTC · U-003b.05 / V-033 · A pure delay cannot hide an extended pulse

Every positive extended cloud has an [arrival mismatch](experiments/u003/arrival.md)
in at least one of six directions. The first moment of
departure positions predicts the direction dependence of
the width. Both asymmetric walks show it. Mirroring the
stop rule cancels that split but leaves broadening. Tested
144 readings exactly. The proof needed a direct sign
split. Test a [common pulse shape](experiments/u003/filter.md)
instead of a pure delay.

## 2026-12-29 UTC · U-003b.06 / V-034 · A local wait hides a cloud for every step

[Two choices of hop time](experiments/u003/filter.md)
allow a positive waiting profile on both grids. With a
finite stage count it replaces the exterior of arbitrary
adapted stopping by a point with a common pulse shape.
All 34,104 scalar checks matched including predicted
interior differences, even with wall returns. Three broken
controls disagreed on every graph. Lean checks the one-step
substitution through a whole history. Preserve its clock
cost and test [translation](experiments/u004/moving.md).

## 2026-12-29 UTC · U-004a.07 · A moving point and a delayed cloud differ

Undamped [point propagation](experiments/u004/moving.md)
produces no first-order lag at uniform speed. A mark born
at a past position does. Retaining launch velocity removes
its leading dipole. The first damped result selected a wrong
branch for negative velocities and missed the integral by
29.8%. Corrected the boundary condition before opening
the reserve comparisons. Include the finite tail and a
grid deposition control in [U-004a.08](experiments/u004/motion_grid.md).

## 2026-12-29 UTC · U-004a.08 · Freeze moving histories

The [deposition and finite-time controls](experiments/u004/motion_grid.md)
passed. CPU and both devices returned identical samples.
Keep two opposite velocity signs and a nearest-cell control.
Score all histories against separate continuum integrals.

## 2026-12-29 UTC · U-006a.01 · Measure trajectories independently

While moving histories run, start the separate [frozen
source test](experiments/u006/grid_orbits.md). Regenerate a
dense readout from the validated time evolution. Require
exact overlap with stored sparse samples and independent
subcell controls before testing fall and orbits.

## 2026-12-29 UTC · U-004a.08 · Lag trends confirmed, one profile missed

Of [26 decisions](experiments/u004/motion_grid.md#results)
25 passed. The damped lag grew with radius, old-launch lag
fell and preserving launch velocity suppressed it. Nearest
site motion generated large errors. Even the smooth line at
speed 1/4 had a peak current error of 0.22486%, above the
0.2% target. The worst readings were all behind the source.
Register a [frequency prediction](experiments/u004/alias.md)
to test grid sampling as a cause.

## 2026-12-29 UTC · U-004a.10 · Test compact motion as a class

A single alias frequency might be suppressed by choosing an
emitter profile. Before reading U-004a.09, register the
[more general question](experiments/u004/radiation.md).
Does nonzero net loss make some wave energy growth
unavoidable for all periodic translations on these grids?

## 2026-12-29 UTC · U-006a.01 · Freeze free motion

Three dense snapshots agreed byte for byte with all 5,940
overlapping samples. The [subcell instrument and integrator
controls](experiments/u006/grid_orbits.md#instrument-checks)
passed. Freeze fall times, Newtonian period and apsidal
tests, escape controls and torque comparison.

## 2026-12-29 UTC · U-006a.01 · One strength predicts slow trajectories

All primary [fall, circular, elliptical and finite crossing
checks](experiments/u006/grid_orbits.md#results) passed in
the fixed measured field. Rival powers missed. The 7-point
and linear interpolation controls failed 9 and 7 of their
14 comparisons respectively. Orientation and interpolation
both changed apparent precession. Keep injected velocity and
the stationary approximation visible in any physical claim.

## 2026-12-29 UTC · U-004a.09 · Predicted grid frequencies found

The [two new spectra](experiments/u004/alias.md#results)
peaked within 0.0023 radians per cell of the predicted
frequencies. Broadening the profile cut the worst relative
current error by factors of 271 and 222. This diagnoses the
effect without undoing the earlier failure. Continue the
general no-resonance question.

## 2026-12-29 UTC · U-004a.10 / V-035 · Some moving wave cost is unavoidable on these grids

For a repeating compact emitter translated along an axis
with nonzero rational speed below the wave speed, a
[resonant patch](experiments/u004/radiation.md) forces
at least linear wave energy growth if net cycle loss is
nonzero. Lean proves the polynomial obstruction. All 18
periodic modal tests agreed after correcting a phase
indexing error. Stationary, neutral and one-dimensional
controls limit the claim. Test [noncompact clouds](experiments/u004/guided.md)
and distinguish a mean field from individual histories.

## 2026-12-29 UTC · U-004a.12 · Challenge the repetition hypothesis

Register an [irregular clock test](experiments/u004/tube.md)
before deriving a bound. The question is whether wandering
of the terminal location inside a rigidly moving region
can suppress the resonances without any repeating pattern.

## 2026-12-29 UTC · U-004a.11 / V-036 · What a larger cloud buys

Finite-state homogeneous marks with a rational transfer
retain a resonance. A [positive profile](experiments/u004/guided.md)
with rare long trips can instead translate without secular
mean wave energy growth in a speed interval. Exact fractional
translation requires at least one cell of longitudinal
root mean square width. This profile attains it. A causal
schedule needs unbounded range. Independent unit arrivals
still add wave energy at least linearly. Investigate what
an irregular clock can achieve in a bounded region.

## 2026-12-29 UTC · U-004a.12 · Removing the cycle did not remove the wave cost

A [bounded moving region](experiments/u004/tube.md)
and nonnegative emission suffice for an energy lower bound
proportional to squared cumulative loss divided by time.
The axial speed may be irrational in cell units, and the
history need not repeat. All 1,296 finite phase comparisons
passed. This closes the compact motion question under the
two specified wave laws. Retain their long-wavelength
behavior as a comparison, and test clock and ruler response
to the integrated shortage.

## 2026-12-29 UTC · U-005c.01 · Register a clock inside a shell

The static acceleration law does not say how clocks tick.
Test [three possible inputs](experiments/u005/shell_units.md)
and whether common local dynamics in a constant background
can fix the response of both clocks and rulers. Keep
higher-velocity matter terms open initially.

## 2026-12-29 UTC · U-005c.01 / V-037 · A shell distinguishes memory from current

Only [memory](experiments/u005/shell_units.md) among the
three tested inputs retains the stationary potential inside
an undamped shell. Common unit changes, a weak matter
action and unchanged static operator fix reciprocal
exponential clock and ruler factors. Holding both field
coefficients fixed is incompatible. This recovers terms
of a known scalar theory under additional assumptions.
Test moving clocks before adopting its full action.

## 2026-12-29 UTC · U-005c.02 · Echoes constrain motion if standards are reciprocal

[Balanced echoes](experiments/u005/echo_motion.md) fixed
the longitudinal ruler response after requiring reciprocal
transverse standards. All 420 closed paths agreed on
the rate. A common dilation of both arms and a fixed
coordinate dead time exposed the assumptions. Fixed
action per circuit gives the relativistic probe branch.
Test modes of the proposed field directly.

## 2026-12-29 UTC · U-005c.03 · Small field clocks converge despite opposite finite-size signs

The [cavity test](experiments/u005/cavity.md#results)
passed. The first standing mode and a ray gave opposite
finite-size corrections, predicted before the reserve.
Holding the coordinate length fixed doubled the leading
stationary redshift coefficient. Check [count compatibility](experiments/u004/local_budget.md)
then test a [self-adjusting wrapped line](experiments/u002/loop_action.md)
as a possible source and ruler.

## 2026-12-29 UTC · U-004b.03 and V-038 · Moving and distributed consumption

The [energy and inventory check](experiments/u004/local_budget.md)
ruled out terminal loss alone for a smooth first-derivative
reciprocal scalar account. Keeping the static current
requires distributed consumption when the field changes.
Massless matter and a traveling field disturbance both
contribute twice their energy in weak source units.
Fixed consumption per proper clock fails for a moving
mass. The first search exposed an invalid shortcut at
one field value. Matching in a neighborhood resolved it.
Return to the [wrapped core](experiments/u002/loop_action.md)
with the corrected source target.

## 2026-12-29 UTC · U-002c.01 and V-039 · A length, a clock and a source

A closed line with [tension and a compact phase](experiments/u002/loop_action.md)
supplied its own length on a prescribed geometry. The
instantaneous strength is positive throughout circular
breathing. Its average is total energy. One radial
cycle takes exactly one null circuit even at large
amplitude, checked over 36 cases. The shape at fixed
length is free and the consumption per cycle depends
on energy. Test [distortions](experiments/u002/loop_shape.md)
before using the clock.

## 2026-12-29 UTC · U-002c.02 · Which distortions grow?

The [second normal harmonic](experiments/u002/loop_shape.md)
of the breathing pure winding grows by about 7.34 per
cycle at amplitude 0.2. Rational intervals confirmed
growth and a bounded control at 0.1. At null current
all nonzero normal harmonics recur exactly under
linearization. The 224 maps and 84 independent
complex comparisons passed. Try [local crossings](experiments/u002/crossings.md)
then [charge and spin](experiments/u002/moments.md).

## 2026-12-29 UTC · U-002c.03 and V-040 · Directed steps instead of a phase angle

The [two-word rule](experiments/u002/crossings.md) gives
the required average active strength even in motion.
All 9,184 axial pairs of words passed exact path and
subdivision tests. Most contain singular segments.
A regular rotating basis and boosted polygon also passed
without such segments. A constant yield misses the
motion term. Keep the local count rule. Test [actual
legal graph changes](experiments/u002/crossing_graph.md)
and a physical charged interpretation separately.

## 2026-12-29 UTC · U-002c.03b · Legal preparation, transfer and absorption

The [graph source](experiments/u002/crossing_graph.md)
is reachable in a selected history from a single site.
Two cycles in each of three prepared examples consumed
32, 40 and 72 ordinary vertices. Omitting terminal
collisions consumed none. The cores reset. The finite
supply blocked as predicted. Arbitrary forward delivery
order retains a mean demand per hop. Uniform changes
very rarely start the exact prescribed action.
Test the [actual erasures as field inputs](experiments/u004/ring_field.md).

## 2026-12-29 UTC · U-004c.01 · A repeating graph drives the field

All eight [graph-fed histories](experiments/u004/ring_field.md)
passed mean tests. Two fixed 7-point harmonic checks
failed. Alternating endpoints by a single cell gave
current RMS as large as 82 times the mean point scale
on that grid. A prescribed embedding, one round as
a clock and replenishment would be required for long
runs. Test the [startup transient](experiments/u004/ring_tail.md).
The preceding checkpoint used an incomplete law ID.
It was corrected to L-036 and the evidence index
regenerated at 50fb1c0.

## 2026-12-29 UTC · U-004c.02 · Transient and persistent harmonics

An [integer recurrence](experiments/u004/ring_tail.md)
reproduced the earlier field and extended it sixteenfold
in time. Both prior misses decayed below the ceiling at
the later comparison. With shifting endpoints the work
kept increasing. Try [integer redistribution](experiments/u004/quiet_fold.md)
on the same grid.

## 2026-12-29 UTC · U-004c.03 and V-041 · A sharp integer repair on one grid

For a [coherent alternating shift](experiments/u004/quiet_fold.md)
the number of equal marks must be a multiple of eight
to keep wave energy bounded. Two central and six axial
marks suffice. At equal mean volume the energy ratio
over the final doubling fell from 2.018 to 1.00001.
Changing the timing, displacements or grid changes the
question. Return to the [charged loop](experiments/u002/moments.md).

## 2026-12-29 UTC · U-002c.04 · Can the line carry the proton's charge?

The [stationary factor](experiments/u002/moments.md)
is at most two for single-sign carriers, below the
proton's 5.586. Moving charge can fit the moment and
a second shape parameter can fit the radius. Both
are inputs in the latter case. Check [Maxwell radiation](experiments/u002/loop_light.md)
without another fit.

## 2026-12-29 UTC · U-002c.05 · A charged loop cannot keep that fit in isolation

A [far-field support argument](experiments/u002/loop_light.md)
excludes a varying second path with nonzero magnetic
moment and one-sign charge of full support under the
outgoing Maxwell test. The first four harmonics of
the ellipse fit alone require 0.117% of the assigned
rest energy per cycle. Direct integration, Bessel
controls and a repeated first path passed. Try
[opposite streams](experiments/u002/opposite_streams.md)
and inspect scalar power as well.

## 2026-12-29 UTC · U-002c.06 · Electric cancellation leaves the mechanical source visible

[Repeated paths with opposite currents](experiments/u002/opposite_streams.md)
bypass L-161 by violating its one-sign condition.
Five covers fit the static data and cancel electrically
without a center offset. The positive scalar still
radiates. A plane support argument rules out a quiet
varying source there. The fitted first harmonic costs
4.28 W/kg if powers add. Leave the charged model as
a failed persistence test. Examine [count and length
normalization](experiments/u004/site_scale.md).

## 2026-12-29 UTC · U-004c.04 and V-042 · One scale is highly restrictive

A [single-scale crossing rule](experiments/u004/site_scale.md)
fixes the dimensionless response per elementary step by
line tension. The larger illustrative proton radius gives
$2.95\times10^{-39}$ for unit multiplicity. Equal-mass
storage on a few ordinary vertices fails the budget.
The whole-ball Planck-scale inequality depends on
several extra assumptions. Keep independent volume and
length conventions open. Test the [static exterior](experiments/u006/exterior.md)
without committing to a core.

## 2026-12-29 UTC · U-006a.02 · Where the static alternatives separate

The [reciprocal exterior](experiments/u006/exterior.md)
gives both leading static metric coefficients equal to
one. It survives the correlated Cassini and MESSENGER
comparisons. It predicts larger bending at fixed impact
and more rotation per small radial oscillation at fixed
frequency. A symbolic check needed cancellation of a
removable singularity. Test [rays](experiments/u007/rays.md)
then [orbits](experiments/u006/apsides.md).

## 2026-12-29 UTC · U-007a.01 · Deflection and signal return

The [ray tests](experiments/u007/rays.md) agreed with
both static expansions. At twice the nominal solar
radius the predicted excess was 0.182 microarcseconds.
Strong deflection differs substantially closer to the
critical orbit if the exterior continues that far.
Cartesian shooting and radial quadrature agreed.
Next check [apsidal motion](experiments/u006/apsides.md).

## 2026-12-29 UTC · U-006a.03 · Two frequencies from bound motion

[Central orbits](experiments/u006/apsides.md) put
the reciprocal and Schwarzschild contributions near
42.98048 arcseconds per century in the Mercury-scale
example. All eight weak tests passed. Distant frequency
matching made the separation clear in stronger fields.
Both stability thresholds passed radial perturbation
tests. Continue with [binding](experiments/u004/binding.md)
before using total mass as the source of a moving body.

## 2026-12-29 UTC · U-004b.04 · Static binding

For a [relaxed isolated body](experiments/u004/binding.md)
the integrated pressure trace equals the field gradient
energy. The distant strength counts total energy in
all three scalar examples. V-043 checks the finite
implication. All 27 stationary shell tests passed.
Forcing the coordinate radius while ignoring the
support broke equality for every nonzero ruler slope.
A pure-tension surface still needs local creation or
compensating stress. Next test [slow inertia](experiments/u004/inertia.md).

## 2026-12-29 UTC · U-004b.05 · A conflict between light delay and self gravity

[Uniform translation](experiments/u004/inertia.md)
weights directional energy plus stress by the
squared ray index. In the elastic model inertia
exceeds the active and passive masses for a positive
delay and nonnegative weights. V-044 checks the
finite inequality. All 39 finite-speed controls
passed, including the conformal equality control.
Weak reciprocal binding predicts a differential
Earth–Moon acceleration ratio of order $10^{-9}$
against a lunar ranging scale of $10^{-13}$.
Reject full scalar equivalence. Check the result
via [the moving metric](experiments/u004/moving_metric.md)
and test whether a separate current term can help.

## 2026-12-29 UTC · U-004b.06 · Full weak metric

[The moving-source expansion](experiments/u004/moving_metric.md)
reproduces the independently predicted self-energy
coefficient, including the change with scalar speed.
The ten parameters imply preferred-frame coefficient
$-8$ and zero spin dragging for the reciprocal branch.
The geodetic coefficient alone agrees with the
gyroscope reference. Two symbolic form checks needed
algebraic cancellation. All 15 reserved speed and
slope controls then passed. No positive choice of
the scalar kinetic coefficient restores universal
fall here. Next check [binary power](experiments/u004/binary.md)
and the need for independent current response.

## 2026-12-29 UTC · U-004b.07 · Binary wave normalization

[Direct integration at separate retarded times](experiments/u004/binary.md)
gave one sixth the GR power in the weak circular
limit. The prefactor in Ibison's Eq. 43 is twice
the one in Eq. 41. Using that change fails the
static check. Including the variable integrated
source and the quadrupole trace gives 0.16772 at
eccentricity 0.088 for the reciprocal case. This
is a weak-source comparison, with no strong-star
calculation. All 33 propagation checks passed.
Next test [the wave polarization](experiments/u007/polarization.md)
and [public detector data](experiments/u007/event.md).

## 2026-12-29 UTC · U-007a.02 · A single antenna pattern

[The mirror and ray calculation](experiments/u007/polarization.md)
gives transverse and longitudinal amplitudes 1 and 2
for the reciprocal wave. The first is isotropic in
the transverse plane. Its trace-free projection is
zero. Equal-arm differential responses reduce to
one common scalar pattern at long wavelengths.
All 144 transit comparisons passed. Prepare
[a fixed-sky strain test](experiments/u007/event.md)
before considering extra gravitational degrees of
freedom.

## 2026-12-29 UTC · U-007a.03 · Mixed public event result

[Fixed-sky GW170817 test](experiments/u007/event.md)
on the three cleaned GWOSC streams. The complex
scalar residual exceeded every control in each
band. The primary value 5.42 missed the threshold
6 and the reserved value 6.20 passed. The combined
decision therefore failed. Both tensor residuals
were below 0.44. The joint 8.35 scalar residual
fell to a 5.81 lower bound in a response stress
test. The event has four Livingston seconds with
reduced burst flags. Continue with [power without
a phase template](experiments/u007/track.md) including
a time cut. Files stored on the NAS.

## 2026-12-29 UTC · U-007a.04 · Power along a chirp

[Removing the matched phase](experiments/u007/track.md)
retained a large event excess, including the
time-cut early segment. Scalar residual energy did
not pass. Thirteen of 115 controls were at least
as high. Deliberately wrong detector timing would
have passed. Keep the physical delays. Test
[correlations with the allowed part](experiments/u007/correlation.md)
once and return to the field model.

## 2026-12-29 UTC · U-007a.05 · Conditional network correlation

[Correlating the allowed component with the residual](experiments/u007/correlation.md)
gave scalar score 9.65 against a maximum of 5.21
across 115 controls. The tensor residual was ordinary.
All 64 constant gain corners retained the scalar
excess. The reverse control and the early cut did
not pass. This follow-up uses the same event after
two failed decisions. It is evidence for a mismatch
on the full track with limited early sensitivity.
End the event study. Return to [the field response
to current](experiments/u004/current_response.md).

## 2026-12-29 UTC · U-004d.01 · A needed shift and two failed completions

[The coefficient four](experiments/u004/current_response.md)
of a weak vector potential repairs spin dragging,
preferred motion and slow inertia at common speed.
Two independent shape integrals agreed, including
three nonspherical tests. V-045 checks the parameter
relations. An independent propagating vector with
the selected sign needs negative energy or becomes
unstable. A literal instantaneous shift responds
outside the signal cone even for conserved sources.
Keep the near-zone target and derive a [joint
retarded response](experiments/u004/stress_response.md).

## 2026-12-29 UTC · U-004d.02 · Five coefficients of a common stress response

[Isotropy and transverse trace-free radiation](experiments/u004/stress_response.md)
select the trace-reversed linear Einstein response
at common speed from five unknown algebraic
coefficients. Equivalently, pressure-weighted loss,
static reciprocal work and transversality suffice
at this speed. V-046 checks the finite implication.
All 81 tilted source tests passed. The wave target
and the metric and conserved source are inputs.
This result recovers known linear theory. It leaves
the physical loss interpretation open. Test
[work and radiation](experiments/u004/stress_energy.md).

## 2026-12-29 UTC · U-004d.03 · Energy carried by shear

[Work on smooth extended sources](experiments/u004/stress_energy.md)
matches outgoing power to better than $8\times10^{-12}$
relative in four radiating cases. Two controls were
consistent with zero. Conservation cancels the
negative vector contraction. V-047 checks this on
the cone. The leading quadrupole coefficient follows.
Omitting force stress on a circular binary would
give only a quarter of that power. Continue with
[an operational volume test](experiments/u003/focusing.md).

## 2026-12-29 UTC · U-003c.01 · What loss can mean for an observer

[The divergence balance](experiments/u003/focusing.md)
becomes the linearized Ricci component after including
the shift and changing the density variable. If
every initially stationary infinitesimal ball obeys
the same pressure-weighted focusing law, this is
the known small-ball form of Einstein's equation.
It supplies a conditional target with significant
geometric assumptions. V-048 verifies ten directional
readings suffice and proves a single positive
observer-invariant deletion density cannot supply
them. All 35 extra-frame checks passed. Next measure
[finite clouds](experiments/u003/clouds.md).

## 2026-12-29 UTC · U-003c.02 · Finite free clouds

[Geodesic measurements](experiments/u003/clouds.md)
recovered the predicted local volume acceleration
in two stellar interiors, flat space and a de Sitter
patch to below $6\times10^{-12}$ absolute. Omitting
pressure or measuring in distant time missed the
stellar values. Tangential and radial free fall
in a vacuum and a plane wave produced a fourth-order
volume decrease with zero initial focusing. Finite
windows can misread shear as a loss. Return to
[directional crossings](experiments/u002/observer_marks.md).

## 2026-12-29 UTC · U-002c.07 · Directional readings on the loop

[Two characteristic directions](experiments/u002/observer_marks.md)
give a nonnegative effective yield for every observer,
including information missing from a scalar pulse.
All 780 exact projections passed. Mean stress is
that of translating dust. Shared world-sheet edges
cancel on four closed histories. A zero-yield
crossing can have nonzero tension. Continue to
the [grid source](experiments/u004/diamond.md).

## 2026-12-29 UTC · U-004d.04 · Conserved grid deposition

[Direction-dependent footprints](experiments/u004/diamond.md)
gave zero discrete divergence on all four histories.
Both point and common footprints failed. In the
tested cancellation class the minimum integer
multiplicity is 32 for the regular axial alphabet
or 2048 if collapsed pairs are admitted. These
are source weights. Their supply as actual erasures
and the [grid wave compatibility](experiments/u004/grid_tides.md)
remain open.

## 2026-12-29 UTC · Inverse study recap

[Results, failures and figures](docs/fifth-iteration.md) cover L-109 through L-188.
The prepared loop generates real site losses. The one-field gravity model
fails dynamical tests. Next, evolve the conserved directional source in
[U-004d.05](experiments/u004/grid_tides.md).
