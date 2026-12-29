# Verification by law

Generated from [laws.json](laws.json). [How to verify](README.md) · [Law statements](../LAWS.md)

Formal means Lean checked the indicated statement. Derived means a written argument. Numerical covers simulated or fitted results. A conjecture is open. Physical validation requires independent observations. No entry has reached it.

Inputs list direct assumptions and earlier results used. They are review dependencies. Some apply only to the indicated case or comparison.

| Law | Status | Scope | Inputs |
| --- | --- | --- | --- |
| [L-001](../docs/derivations.md) | Formal | Expected change for a rational split probability per successful event. | successful |
| [L-002](../experiments/u001/README.md) | Derived | One-event distance drift for two tree rules. | graph, tree, inherit, hops, accepted, uniform |
| [L-003](../experiments/u001/README.md) | Derived | Tree subdivision and contraction under a fixed schedule. | L-002, schedule |
| [L-004](../experiments/u001/rewrites.md) | Derived | Change in independent cycle count. | graph, rewrite |
| [L-005](../experiments/u001/rewrites.md) | Derived | One-step distance bounds. | graph, rewrite, inherit, hops |
| [L-006](../experiments/u001/drift.md) | Derived | Drift for the four split rules. Sharing applies to the combined rule. | L-005, oriented, uniform, sharing, accepted |
| [L-007](../experiments/u001/offset.md) | Numerical | Replicated affine fit on held-out distance bins. | accepted, graph, transfer, sharing, oriented, uniform, inherit, hops, fit |
| [L-008](../experiments/u001/degree.md) | Derived | Degree drift and pure-split limit. SymPy checks normalization only. | graph, transfer, sharing, oriented, uniform, pure |
| [L-009](../experiments/u002/triangles.md) | Derived | One-event loss under two tracking policies. | graph, transfer, sharing, oriented, uniform, accepted, triangle |
| [L-010](../experiments/u003/balance.md) | Derived | Expected regional source. Z3 also tests different samplers. | graph, same-sampler, accepted, ledger |
| [L-011](../experiments/u005/contact.md) | Derived | Contact disappearance and parent split rates under accepted updates. | graph, uniform, oriented, transfer, inherit, accepted, contact |
| [L-012](../experiments/u005/contact.md) | Numerical | Replicated 95% two-tick ensemble fit. | L-011, single-start, fit, sharing, hops |
| [L-013](../experiments/u005/first_tick.md) | Derived | Moment threshold for the first loss under tree subdivision. | L-002, L-011, off-path |
| [L-014](../experiments/u005/forecast.md) | Derived | Ratio of conditional means. Holding it fixed over an interval is approximate. | L-006, L-011 |
| [L-015](../experiments/u005/signal.md) | Derived | Eventual delivery for the tree relay. | graph, tree, relay, hops, inherit, uniform, accepted |
| [L-016](../experiments/u005/relay.md) | Derived | General graph bound. The tree enters only as a comparison. | L-006, L-015, relay, transfer |
| [L-017](../experiments/u005/race.md) | Derived | Equal expected readings. The joint law also requires three distinct channels. | uniform, contact, common-stop |
| [L-018](../experiments/u001/inverse.md) | Formal | Local recovery iff the degree test passes. Singleton action separate. The five-site example is enumerated. | graph, transfer, sharing |
| [L-019](../experiments/u001/bias.md) | Formal | Fraction bound for arbitrary graph sizes, rational gain, sharp prism and pair exception. | L-018, inverse, oriented, uniform, reject, fair, size |
| [L-020](../verification/population.md) | Formal | Fair inverse mean and terminal tail on finite probability trees. First passage and unrestricted control are written deductions. | L-019, single-start |
| [L-021](../experiments/u001/inverse_drift.md) | Derived | One-step signed drift, mandatory-route inequality and contact disappearance under fair inverse proposals. | L-005, L-018, oriented, uniform, inverse, reject, fair, loss |
| [L-022](../experiments/u001/fair_scale.md) | Numerical | Finite extrapolation on new million-site cohorts. No claim of an asymptotic exponent or uniform expansion. | single-start, graph, transfer, sharing, oriented, uniform, inverse, reject, fair, inherit, hops, fit |
| [L-023](../experiments/u003/local.md) | Formal | Incident-direction and rational rate bounds. Event interpretation and regional sum are written arguments. | L-018, size, ledger, uniform, oriented, fair, reject, inverse, loss, fresh |
| [L-024](../experiments/u005/transfer_clock.md) | Derived | Equal expected readings and uniqueness in the class of constant additive scores for the two visible loss types. | L-021, transfer-clock, common-stop |
| [L-025](../experiments/u005/transfer_clock.md) | Numerical | Finite comparison through two mean K ticks. No single-clock or synchronization guarantee. | L-024, single-start, fit |
| [L-026](../experiments/u005/fair_echo.md) | Derived | Carrier drift, comparison to the pure tree via finite barriers and explicit paths with arbitrarily distant zero-tick echoes. | L-024, relay |
| [L-027](../experiments/u001/balance.md) | Formal | Inconsistency of the four rational balance equations. Transition probabilities and reachability are checked separately by graph enumeration. | L-018, inverse, reject, uniform, oriented, fair, single-start, unmarked |
| [L-028](../experiments/u001/balance.md) | Formal | Link sums and one-step rational gain bounds above the pair. Boundary correction and fixed-horizon application are written. | L-018, single-start, paired-moves, uncapped |
| [L-029](../experiments/u001/balance.md) | Derived | Detailed balance for unlabelled graph classes. Unbounded path mass prevents normalization. | L-018, single-start, unmarked, paired-moves |
| [L-030](../experiments/u003/lineage.md) | Formal | Every vertex at size four or larger has a spare birth direction. The three probability interpretations are written applications. | L-018, identity, unit-weight, two-channels |
| [L-031](../experiments/u003/lineage.md) | Formal | Rational step and arbitrary finite stopped histories with stated channel weights. Infinite limit, harmonic expression and sampler mapping are written. | L-030, uncapped |
| [L-032](../experiments/u005/branch_clock.md) | Numerical | Finite, graph-level forecasts with 256 simultaneous watches. Single watch accuracy and extrapolation are open. | L-005, L-018, L-030, single-start, paired-moves, transfer-clock, hops, inherit, fit |
| [L-033](../experiments/u001/branch_bias.md) | Formal | Ordinary count bound and rational consequence at mean degree at least four. The sharpness example and empirical deficit are checked separately. | L-018, size, graph, transfer, sharing, inverse |
| [L-034](../experiments/u001/starts.md) | Numerical | Uniform legal choices only. Numerical checks on five prepared shapes at a million sites. No universal limiting fraction. | L-033, paired-moves, fit, inherit, hops |
| [L-035](../experiments/u002/inverse_turnover.md) | Formal | Rational finite histories under rate bounds, including the probability of a boundary visit. The graph application is for uniform legal choices. Local counts and infinite limit are written. | L-005, L-018, L-028, triangle, uncapped, two-channels |
| [L-036](../experiments/u001/reachability.md) | Derived | Constructive reachability of graph shapes and constancy of move-by-move shape invariants. No statement about first arrival, labels or typical probabilities. | L-018, single-start, unmarked, move-support, uncapped |
| [L-037](../experiments/u001/reachability.md) | Formal | Impossibility in an enlarged family of count histories below the required peak. Graph-to-count reduction and the matching upper construction are written. | L-018, single-start, move-support, graph, inverse |
| [L-038](../experiments/u005/charge.md) | Derived | The ordinary subsystem only. Equal deficit is sufficient via a constructive path requiring one extra vertex. Full moves have boundary sources. | L-018, graph, ordinary, uncapped, inverse |
| [L-039](../experiments/u005/charge.md) | Formal | Rational separation and uniqueness from local linear equations. The graph fixtures, real generalization and continuity interpretation are written. | L-038, additive, ordinary |
| [L-040](../experiments/u001/ordinary.md) | Numerical | Finite uniform ordinary choices with supplied path, triangle or complete five-site graph. Full action control on the path. | L-038, ordinary, inherit, hops, fit |
| [L-041](../experiments/u005/flux.md) | Derived | Existence of an auxiliary static field. No implied dynamics or unique assignment. Exact cut and flow checks through seven sites and on sampled histories. | L-038, flux |
| [L-042](../experiments/u005/orientation.md) | Derived | Unique extension and a seven-site counterexample to exact projection. Uniform choice of complete directed actions. No field evolution follows in the unmarked model. | L-018, L-041, arrows, inverse |
| [L-043](../experiments/u005/arrow_paths.md) | Derived | Strong connectivity under splits and the minimum peak for loss from the five-site seed. The pair fractions are numerical. No temporal delivery claim. | L-042, arrows |
| [L-044](../experiments/u005/arrow_wait.md) | Derived | First entry from zero incoming links with uniform complete splits at a given parent. No assurance of unlimited exposure or end-to-end transmission. | L-042, arrows, sharing, parent-draw |
| [L-045](../experiments/u001/distinct_moves.md) | Derived | Count equal labeled changes before summing transition probabilities on shapes. Detailed balance on shapes excludes observers and historical labels. | L-018, distinct, inverse, unmarked, single-start |
| [L-046](../verification/distinct.md) | Formal | Density and global bounds for the local census. Connected sharpness and counterexample checked in Lean. Identification with the labeled outputs is written. | L-045, graph, distinct, size |
| [L-047](../verification/two_steps.md) | Formal | Conditional two-step products, block mean and terminal tail on finite rational trees. Odd horizon, graph interpretation and first-passage inclusion are written. | L-046, single-start, uncapped, distinct |
| [L-048](../experiments/u001/distinct_growth.md) | Numerical | Two independent 64-ID cohorts per arm through a million sites. Surviving pairs and explicit inheritance compared. | L-034, L-045, L-047, graph, single-start, inverse, distinct, hops, fit |
| [L-049](../experiments/u005/distinct_contact.md) | Derived | One contact selected in advance, observing both endpoints and the nominated option. One erased record has an explicit tie rule. | L-045, graph, inverse, distinct, transfer-clock |
| [L-050](../experiments/u005/distinct_contact.md) | Derived | Site ledger at three or more sites. Expected tick bound includes one and two with the stated boundary actions. | L-045, L-049, graph, inverse, distinct, uncapped |
| [L-051](../experiments/u005/local_odds.md) | Derived | Comparison to uniform complete sampling. A degree report or birth observation rules out mergers. Conditional on receiving a response. | L-045, graph, inverse, distinct, paired-moves |
| [L-052](../experiments/u002/descendants.md) | Formal | Census inequalities to drift, finite stopped budgets and boundary step. Local graph classification, mapping to budgets and infinite limits are written. | L-045, L-046, L-049, graph, inverse, distinct, uncapped, triangle |
| [L-053](../experiments/u005/unbounded.md) | Formal | Complete and distinct considered separately. Finite scalar charge, drift combination and Cauchy–Schwarz budget. Graph sums and divergence proved in writing. | L-018, L-045, L-049, graph, inverse, distinct, paired-moves, uncapped |
| [L-054](../experiments/u005/unbounded.md) | Derived | Ratio limit for a specified pair with pathwise common conditional expectation and bounded nonnegative increments. Each comparison uses a single sampler. | L-053, graph, inverse, distinct, paired-moves, uncapped |
| [L-055](../experiments/u005/unbounded.md) | Derived | All births and finite starts, using the L-052 family rule. No migration to a different triangle while the marked links persist. | L-046, L-052, L-053, graph, inverse, distinct, uncapped, triangle |
| [L-056](../experiments/u002/face_rule.md) | Derived | Local conservation for all changes. Component and bridge conclusions on connected graphs without induced cycles of length at least four or a four-clique. | L-045, graph, inverse, distinct, faces |
| [L-057](../experiments/u002/face_rule.md) | Formal | Finite time budget and scalar census, conservation and return inequalities. Link classification, component closure, interpretation of the probability tree and limits are written. | L-056, graph, inverse, distinct, faces, uncapped |
| [L-058](../experiments/u002/face_rule.md) | Derived | Uses the family convention of L-052 only. Prepared polygons from a triangle, and wheels with rim length at least four. | L-052, L-056, graph, inverse, distinct, faces, triangle |
| [L-059](../experiments/u002/family_trials.md) | Numerical | Switch at size 1,024. Matched copies, 32 samples per world, until 65,536. No recovery test or equal clock reading. | L-052, L-056, graph, inverse, distinct, single-start, triangle, faces, fit |
| [L-060](../experiments/u002/prepared.md) | Numerical | Two cohorts of 256 one-site starts and 64 polygons, compared at equal population from a detector at 1,024. Extended budgets. | L-056, L-057, L-058, L-059, graph, inverse, distinct, faces, triangle, fit |
| [L-061](../experiments/u002/strip.md) | Formal | Finite budget inequalities and propagation under the score constraints. The graph reduction and convergence at the actual tick time are written. | L-056, L-058, graph, inverse, distinct, faces, strip, uncapped |
| [L-062](../experiments/u005/face_clock.md) | Derived | Forest contact choice and divergent activity in the closed class. The disjoint vote calculation needs equal conditional rates and eventual hits only. | L-053, L-054, L-056, L-057, graph, inverse, distinct, faces, uncapped |
| [L-063](../experiments/u001/strip_geometry.md) | Derived | Mean diameter of the current graph at a tick. Numerical checks on two cohorts of 2,048 worlds through 128 ticks. | L-061, L-062, graph, inverse, distinct, faces, strip, uncapped, hops |
| [L-064](../experiments/u002/scar.md) | Derived | Global invariance on protected moves. Exact defect size in the closed class. Local recovery allows erased records to move. | L-056, graph, inverse, distinct, faces |
| [L-065](../experiments/u002/repair.md) | Numerical | Marked sites selected at 127 with one common neighbor. Same histories through intervention. Distinguish original sites, sampled carriers and possible carriers. | L-062, L-064, graph, inverse, distinct, faces, triangle, fit |
| [L-066](../experiments/u002/holes.md) | Derived | Linear transport on a known history of legal graph changes. The passive labels and observer memory have no effect on votes. | L-018, graph, inverse, loops |
| [L-067](../experiments/u002/holes.md) | Numerical | Two cohorts of 256, unrestricted distinct rule. A history-dependent correspondence of walks, not localized material. | L-066, graph, inverse, distinct, single-start, loops, fit |
| [L-068](../experiments/u002/loop_scale.md) | Derived | Deterministic lower bound on erasure count on any legal history. Separate finite measurement with the unrestricted distinct sampler. | L-066, graph, inverse, loops, hops |
| [L-069](../experiments/u001/strip_core.md) | Formal | Scalar inequalities, optimality for the stated two weights, and finite risk with a linked budget. Word geometry and the infinite union argument are written. | L-061, L-063, graph, inverse, strip, faces, distinct, uncapped, hops |
| [L-070](../experiments/u001/strip_core.md) | Derived | Reference distribution and a probability coupling, not a bound on the change in moments under exposure. Tested with an end clock separate from the interior. | L-061, L-069, graph, inverse, strip, faces, distinct, uncapped |
| [L-071](../experiments/u005/strip_relay.md) | Formal | The scalar inequalities for discount, moments, end drift, decay and the final probability comparison. The gap coupling and waiting-time argument are written. | L-069, L-070, graph, inverse, strip, faces, distinct, uncapped, relay |
| [L-072](../experiments/u005/strip_relay.md) | Derived | Prepared finite strip with opposite-side hubs. Selected-edge nonreceipt and all-participant broadcast are separate passive comparisons. | L-062, L-071, graph, inverse, strip, faces, distinct, uncapped, relay, broadcast |
| [L-073](../experiments/u005/loop_read.md) | Numerical | Causal return at one source versus a pooled archive. Unlimited message paths and passive linear response across allowed labels. | L-066, graph, distinct, single-start, relay, broadcast, loops, fit |
| [L-074](../experiments/u005/loop_bit.md) | Numerical | Single assigned sign, fixed per-site flags, probes at different ages and two size-matched growth intervals. | L-066, graph, distinct, inverse, loops, single-start, relay, broadcast, fit |
| [L-075](../experiments/u005/same_record.md) | Numerical | Paired passive sign measurements at the same site on the same events. Requires an eligible local square and two surviving signs. The geometry of the two assignments differs. | L-066, L-074, graph, distinct, inverse, loops, single-start, relay, broadcast, fit |
| [L-076](../experiments/u005/return_length.md) | Formal | For symmetric signs and a certificate of shortest paths, every odd return threshold and the effect of vertex flips on any route. Counts and the simple cycle formula are written. | L-066, graph, hops, loops |
| [L-077](../experiments/u005/return_bound.md) | Derived | Arbitrary legal histories with surviving sign and a carried record. Birth transmissions concern one witness, while all erasures are counted. | L-066, L-076, graph, hops, loops, relay, broadcast, inverse, inherit |
| [L-078](../experiments/u005/paired_returns.md) | Numerical | Two groups of 32,768 paired histories at matched source and launch. The multiplicity contrast is at delay four in the broadcast size window. The match is selective. | L-066, L-076, graph, distinct, inverse, loops, single-start, relay, broadcast, fit, hops |
| [L-079](../experiments/u005/observer_map.md) | Derived | Static midpoint count, stripping and upper bound from the union of shortest odd cycles. | L-076, graph, hops, loops |
| [L-080](../experiments/u005/observer_map.md) | Numerical | Fresh all-site launches on the same history. Conditional on survival at launch. Delayed receipt is possible. | L-074, L-079, graph, distinct, inverse, loops, single-start, relay, broadcast, fit, hops |
| [L-081](../experiments/u002/parts.md) | Formal | Triangle validity of a star sign, potential extension and existence of two neighbors connected away from the site but separated within its neighborhood. | L-066, graph, loops |
| [L-082](../experiments/u002/parts.md) | Derived | Static rank of the neighborhood tests and a necessary dense subgraph. The two-erasure corollary starts at one. | L-081, graph, loops, transfer, inverse, single-start |
| [L-083](../experiments/u002/part_trials.md) | Numerical | Two cohorts of 512 histories. Static existence and rank. Individual recognition requires the entrance and exit neighbors of a given circuit. | L-081, L-082, graph, hops, distinct, inverse, single-start, fit |
| [L-084](../experiments/u002/circumference.md) | Formal | Conditional finite arithmetic given the vote and charge bounds. Excludes graph enumeration and limiting probability arguments. | graph, distinct, inverse |
| [L-085](../experiments/u002/circumference.md) | Derived | One specified material circuit, no chords or common hub, stopping at failure. Includes finite expected clock to exit and almost sure escape conditional in the sense of a joint event. | L-053, L-084, graph, distinct, inverse, uncapped, contact, perimeter |
| [L-086](../experiments/u002/perimeter_trials.md) | Numerical | Two groups of 1,024 fresh starts. Population horizons, with geometry comparisons on continuing tracks. | L-066, L-076, L-085, graph, hops, fit, single-start, loops, perimeter |
| [L-087](../experiments/u002/extinction.md) | Formal | Algebra of local counter rates, closed collection, exponential cost and drift after clearing positive denominators. The graph laws and limits are separate. | graph, distinct, inverse |
| [L-088](../experiments/u002/extinction.md) | Derived | The jump chain run with independent exponential holds of current rate Z. Arbitrary finite starts. Counts neighbor-list changes before erasure of the monitored site. | L-053, L-087, graph, distinct, inverse, uncapped, exposure |
| [L-089](../experiments/u002/extinction.md) | Derived | Almost sure eventual failure for every individual rim under the no-chord and no-hub policy. Other circuits can replace it. The independent rate clocks are a proof device. | L-085, L-087, L-088, graph, distinct, inverse, perimeter, uncapped |
| [L-090](../experiments/u002/extinction.md) | Derived | Mean and geometric tail of nominated ticks including the final change. No global update bound. | L-085, L-089, L-091, contact, exposure, perimeter |
| [L-091](../experiments/u002/extinction.md) | Formal | Rational arithmetic only. No probabilistic construction in Lean. | L-087, exposure |
| [L-092](../experiments/u002/fan_repair.md) | Derived | Material correspondence up to chord detection. Replace the stopping convention by keeping all chordless fan pieces without a hub, with multiplicity. | L-066, graph, transfer, inverse, perimeter, fan, loops |
| [L-093](../experiments/u002/fan_repair.md) | Derived | Birth-only specialization of the exposure argument. Unlimited growth with no new assignment after observation. | L-066, graph, birth-only, loops, uncapped, hops |
| [L-094](../experiments/u002/fan_repair.md) | Derived | Counterexample at arbitrary minimum length at least five. Applies to reselected shortest circuits, distinct from a single fixed track. | L-066, L-068, graph, distinct, inverse, hops, loops |
| [L-095](../experiments/u002/family_size.md) | Formal | Conditional arithmetic and finite binary trees of conditional averages. The interpretation of an incidence or a clock is separate. | graph, distinct, inverse |
| [L-096](../experiments/u002/family_size.md) | Derived | Any fixed nonanticipating policy using the common birth lifts and keeping unaffected pieces until stopping. Bounds peak membership. The number of returns and spatial diameter remain open. | L-053, L-092, L-095, graph, distinct, inverse, uncapped, contact, fan |
| [L-097](../experiments/u002/fan_trials.md) | Numerical | Three passive policies on identical changes, two groups of 4,096. A response is evaluated against all transported sign assignments consistent at that crossing. | L-086, L-092, graph, hops, fit, distinct, inverse, single-start, fan |
| [L-098](../experiments/u002/reselect.md) | Formal | Conditional rational score inequalities and induction on the exponent. Excludes graph counts and limiting arguments. | graph, distinct |
| [L-099](../experiments/u002/reselect.md) | Derived | The birth projection in L-093 is used move by move, with erasures now allowed. No claim that length alone diverges or the sign survives forever. | L-053, L-066, L-068, L-098, graph, distinct, inverse, loops, contact, uncapped, hops |
| [L-100](../experiments/u002/ball.md) | Formal | Existence of walks for symmetric binary labels with a shortest-path certificate for the ball center. The endpoints formula needs only symmetry. | L-076, graph, loops, hops |
| [L-101](../experiments/u002/ball.md) | Derived | The radius and diameter are snapshot facts. The arbitrary list is fixed on entry and only shrinks. The alternative on peaks requires distinct sampling and no ceiling. | L-099, L-100, graph, hops, loops |
| [L-102](../experiments/u002/stretch.md) | Derived | The perturbation is imposed on a particular uncovered link. The extra count is a rate per unit of expected nominated ticks at the first change only. | L-045, L-049, L-068, graph, distinct, inverse, hops, loops |
| [L-103](../experiments/u002/ball_trials.md) | Numerical | Two groups of 2,048 worlds. The sign is assigned on one uncovered link at detection. Access is a property of each snapshot. | L-048, L-092, L-100, L-101, single-start, fit, graph, hops, loops, distinct, inverse |
| [L-104](../experiments/u002/stretch_trials.md) | Numerical | Two groups of 65,536 starts with 61,793 and 61,944 eligible. External intervention versus an imposed legal birth on the same link. No automatic identification with a natural repair process. | L-102, graph, distinct, inverse, single-start, loops, fit |
| [L-105](../experiments/u002/weights.md) | Formal | Arithmetic only. The association of weights with graph moves and the longer-time conclusions are written arguments. | graph |
| [L-106](../experiments/u002/weights.md) | Derived | Distinct changes with adaptive weights, including zero on any subset of erasures. Uses the deterministic counts of L-099 and, for unit births, the exposure proof of L-053 with changed constants. | L-066, L-098, L-105, weight-cap, uncapped, graph, inverse, loops, hops, transfer |
| [L-107](../experiments/u002/weights.md) | Derived | A deterministic prepared family. No requirement for an acting sign, no competing changes, no general claim of stability or natural production. | L-066, L-105, graph, tip, transfer, loops, hops |
| [L-108](../experiments/u002/continuation.md) | Derived | Conditional on the specified local tuple and choosing its successor repeatedly. No global preparation needed for existence. No claim of natural formation or survival under other changes. | L-066, graph, transfer, loops |
| [L-109](../experiments/u003/emission.md) | Formal | All finite histories of the signed inventory rules, including transfers. No dynamics, energy or reset mechanism. | emitter |
| [L-110](../experiments/u004/advection.md) | Formal | Rational inequalities after imposing the two shell comparisons or the integrated work and slope bounds. Source scaling is conditional. No calculus in Lean. |  |
| [L-111](../experiments/u004/advection.md) | Derived | Sharp for the stated slope class. Independent-copy scaling is only needed for the mass test. A delayed peak can evade the shape test. | L-110, radial, tracer, radial-loss, copies |
| [L-112](../experiments/u004/pair_review.md) | Derived | Single-velocity current with inward boundaries. Error concerns the operator norm of a full derivative at some point. No average or typical trajectory bound. | tracer, pair |
| [L-113](../experiments/u003/current.md) | Formal | Rational updates and gradients on fixed neighbor lists. Edge mismatch, its finite history, reduction for matched states and the link work identity. | staggered |
| [L-114](../experiments/u003/current.md) | Derived | An extra linear response, externally supplied time and mean fields. Discrete work and a sufficient stability bound use positive symmetric weights. No microscopic source or particle motion. | L-113, transport, staggered |
| [L-115](../experiments/u004/response.md) | Derived | Response of a probe in fixed stationary fields. No formation, source calibration, passive universality, force sign or measurement of inertia follows. | L-114, exterior, acceleration |
| [L-116](../experiments/u004/response.md) | Derived | An imposed outgoing wave from time-dependent point loss. The scalar field and current are medium variables. No gravitational radiation interpretation. | L-114, pulse |
| [L-117](../experiments/u003/cloud.md) | Derived | Single Euclidean radius and integer endpoints for minimality. Mixed lengths test spatial moments. Angular field checks use the independent continuum benchmark. | cubic |
| [L-118](../experiments/u003/stopped.md) | Formal | Finite rational maximum principle, uniqueness and difference identity given local balance. No proof of a stopping time or convergence in Lean. | L-113, clamped |
| [L-119](../experiments/u003/stopped.md) | Derived | Static mean, linear transport and symmetric fixed weights. The converse constructs site-dependent stopping probabilities. No implication for individual histories or moving media. | L-114, L-118, clamped, walk |
| [L-120](../experiments/u004/lattice.md) | Numerical | Axial comparison with continuum, quadrature at radii 8 to 128 and symbolic coefficient calculation. No certified asymptotic remainder or continuum limit. | L-117, fourier-grid |
| [L-121](../experiments/u004/radial_direction.md) | Formal | Rational commutation and displacement identities, any finite polynomial of the propagation operator from a point. No spherical equality of magnitudes. | convolution |
| [L-122](../experiments/u004/radial_direction.md) | Derived | Exact finite rank calculations for the six and eighteen neighbor difference instruments. A different support or interpolation can break the conclusion. | L-121, cubic, meter |
| [L-123](../experiments/u004/waves.md) | Numerical | Conditional on supplied geometry, fixed sources and a response coefficient. The histories test currents, their gradients and pulse propagation. No trajectories or source creation. | L-113, L-115, L-116, L-119, L-120, evolution-runs, staggered, cubic |
| [L-124](../experiments/u004/composition.md) | Formal | Cross products over rationals after removing common geometric and mass factors. Does not prove conservation in nature or determine the overall coupling. | L-115, reciprocal |
| [L-125](../experiments/u004/composition.md) | Derived | Arithmetic on published nominal compositions and independent sensitivity box. No calculation of microscopic binding or inference of small additional forces from raw data. | L-124, reciprocal, constituents |
| [L-126](../experiments/u004/exchange.md) | Derived | Conditional classical action. Exact controls are finite mode balances and static integrals. No derivation of an inertial mass or a moving delayed mark. | L-114, L-124, wave-action |
| [L-127](../experiments/u004/exchange.md) | Derived | Central drag law and speed cap. The small-drag comparison assigns the whole fitted semimajor axis decay to this term. No orbital fit or bound on nonmaterial currents. | L-115, capture |
| [L-128](../experiments/u003/arrival.md) | Formal | Finite rational identity on time and coordinate offsets, including equality for positive weights. The retarded far-field reduction is a separate derivation. | L-116, arrival |
| [L-129](../experiments/u003/arrival.md) | Derived | Centered independent increments with isotropic covariance before an adapted bounded stop count. Constant time per link. | L-128, arrival, walk, cubic |
| [L-130](../experiments/u003/filter.md) | Formal | Rational recurrence given a column identity, source difference and timing relation. Localization through every level. Includes a necessary width-two inequality. No formal probability or optimality theorem. | L-113, wait, staggered |
| [L-131](../experiments/u003/filter.md) | Derived | Sharp span within this three-time construction. Mean fields, any finite number of attempt stages. Compare only off departure sites, excluding incident bonds. Fixed update clock. | L-130, wait |
| [L-132](../experiments/u004/moving.md) | Derived | Continuum uniform point solution including a damped transient kernel. Meter at rest in a prescribed medium. Does not describe accelerated motion or a force on the source. | L-114, translation, transport |
| [L-133](../experiments/u004/moving.md) | Derived | Bounded launch cloud and undamped steady motion in wave-speed units. First moment controls the leading gradient direction at a transverse point. No claim about a complete relativistic force law. | L-132, translation, walk |
| [L-134](../experiments/u004/motion_grid.md) | Numerical | Prescribed motions and instantaneous sensor. Frozen speed 1/4 profile exceeded the vector error target. Stencil, smoothing, clock and pulse dependent. | L-132, L-133, motion-grid, staggered |
| [L-135](../experiments/u006/grid_orbits.md) | Numerical | Trajectory tests for two strengths and two planes with a supplied velocity update. Stationary fields, external clocks, no dynamical coupling or continuum precession claim. | L-115, L-123, orbits |
| [L-136](../experiments/u004/alias.md) | Numerical | Two speeds. Axial spectral projections explain part of the residual. Smoothing changes the supplied source. No inference of a force on it. | L-134, aliases |
| [L-137](../experiments/u004/radiation.md) | Formal | Polynomial closure, identity on an infinite product, reduction by the quadratic and obstruction. No complex analysis, existence of the frequency patch or energy estimate in Lean. | quadratic-sheet |
| [L-138](../experiments/u004/radiation.md) | Derived | Open lattice estimate for the specified rational axial translations. Source-dependent positive coefficient. No inference of mechanical drag, a universal lower rate or behavior in another medium. | L-113, L-137, translated-grid |
| [L-139](../experiments/u004/guided.md) | Formal | Finite rational inequality and aggregate version given the moment assumptions. Boundary derivatives of translated Fourier series are a separate argument. | parity |
| [L-140](../experiments/u004/guided.md) | Derived | Constructive mean profile and causal rational-velocity schedule. Infinite tails, fixed direction and decay. The width minimum is for translation without additional temporal harmonics. | L-137, L-138, L-139, clean-motion |
| [L-141](../experiments/u004/guided.md) | Derived | Expected excess energy bound from three endpoint choices at an integer launch phase. No result for general correlated arrivals. | L-140, shots |
| [L-142](../experiments/u004/tube.md) | Derived | Axial speeds need not be rational. Compactness uses finite transverse extent and positivity. No uniform numerical coefficient over different extents, speeds or stencils. | L-138, moving-region |
| [L-143](../experiments/u005/shell_units.md) | Formal | Positive rational factors after matching the transformed action coefficients. Equations given as hypotheses. No derivation of universal coupling from counts. | units |
| [L-144](../experiments/u005/shell_units.md) | Derived | Conditional continuum reduction. Covers rest release and matter to second order in speed, without deriving microscopic clocks or imposing the full relativistic action. | L-115, L-126, L-143, units, offset |
| [L-145](../experiments/u005/echo_motion.md) | Derived | Additional kinematic assumptions about ideal coasting standards. No proof of their mechanical stability or universal clock behavior. | L-144, ray-clock, units |
| [L-146](../experiments/u005/cavity.md) | Numerical | Two potentials and orientations, three lengths and modes. Extrapolated frequencies checked by shooting at length one. Does not model atomic clocks. | L-144, cavity |
| [L-147](../experiments/u004/local_budget.md) | Derived | Variation at fixed momentum. Energy balance in resolved interactions. Count conversion is an extra assumption. | L-126, L-144, L-145, action-source |
| [L-148](../experiments/u004/local_budget.md) | Formal | Pointwise rational implications for matched coefficients and positive cost. No PDE or isotropic classification in Lean. | slope-match |
| [L-149](../experiments/u004/local_budget.md) | Derived | Local first-derivative balance for arbitrary initial data. Additional independent variables or history need separate tests. | L-114, L-144, L-147, L-148, inventory, action-source |
| [L-150](../experiments/u002/loop_action.md) | Formal | Rational implications. Existence and dynamics are outside the Lean statements. | radial |
| [L-151](../experiments/u002/loop_action.md) | Derived | Local thin-line action in a prescribed background. The phase profile, cone and tension are supplied. Arbitrary transverse stability and a microscopic emission rule are open. | L-144, L-145, L-147, L-150, line |
| [L-152](../experiments/u002/loop_shape.md) | Derived | Linear normal sector only. Rational enclosures of two cases rely on the transfer argument and program. Chiral neutrality does not cover nonlinear or other perturbations. | L-151, normal-modes |
| [L-153](../experiments/u002/crossings.md) | Formal | Rational weighted product sum for one axis, closed reduction and two angular constraints. No surface or path assumptions proved. | words |
| [L-154](../experiments/u002/crossings.md) | Derived | Prescribed chiral line. The count law is integrated over each cell. Degenerate axial words test only the discrete identities. Supplied boosts and phase normalization. | L-147, L-152, L-153, chiral, words |
| [L-155](../experiments/u002/crossing_graph.md) | Derived | Existence construction and exact replay with supplied topology and move choice. No typical formation, self-repair, physical rate or sustained supply follows. | L-036, L-109, L-154, directed-circuit |
| [L-156](../experiments/u004/ring_field.md) | Numerical | Two prepared shapes, two placements, two grids, one time window. Fixed-placement 7-point cases failed the harmonic ceiling. | L-123, L-138, L-155, ring-field |
| [L-157](../experiments/u004/ring_tail.md) | Numerical | Extends the two recorded drives on the 7-point grid, including selected worst sites. Exact integer kernel, floating convolution and projected signals. | L-156, axial-kernel |
| [L-158](../experiments/u004/quiet_fold.md) | Formal | Rational surface analysis is separate. Lean checks integers after the remainder premise is given. | axial-divisor |
| [L-159](../experiments/u004/quiet_fold.md) | Derived | Specific stencil, clock and common translation of a finite footprint. No minimum on other grids or for compensating displacements. | L-119, L-137, L-138, L-156, L-158, coherent-fold |
| [L-160](../experiments/u002/moments.md) | Derived | Stationary uniform coefficients and cycle averages in a prescribed moving chiral family. No quantum spin prediction or measured form factor calculation. | L-152, L-154, charged-line |
| [L-161](../experiments/u002/loop_light.md) | Derived | Thin prescribed chiral currents. Uses exterior uniqueness, Fourier analysis and the finite-fiber support argument. No electromagnetic self-energy calculation or quantum inference. | L-160, outgoing-line |
| [L-162](../experiments/u002/opposite_streams.md) | Derived | Exact cancellation for the specified covered currents. Scalar obstruction for positive thin planar periodic sources with changing supports. SI costs conditional on the assigned mass, clock, geometry and direct emission. | L-147, L-154, L-160, L-161, opposed-covers |
| [L-163](../experiments/u004/site_scale.md) | Formal | Rational implications for given scales and budgets, and an integer bound for the stipulated axial cut. The physical identifications are assumptions. | site-scale |
| [L-164](../experiments/u004/site_scale.md) | Derived | The length, elapsed step and ordinary volume have been identified. Trial radii are inputs. Neither a physical Planck lattice nor an actual proton is derived. | L-126, L-154, L-155, L-163, site-scale |
| [L-165](../experiments/u006/exterior.md) | Derived | Full motion only in a static spherical test-body sector. No binary or preferred-frame agreement implied. The Solar System comparisons share a prior. | L-144, L-145, L-147, spherical-static |
| [L-166](../experiments/u007/rays.md) | Numerical | One central scalar exterior or Schwarzschild reference, with analytic continuation when needed. No inference of detectability or observational uncertainty. | L-165, ray-tests |
| [L-167](../experiments/u006/apsides.md) | Numerical | Specified test orbits including two crossed stability thresholds. Mercury is a geometric example. High compactness requires access to the vacuum exterior. | L-165, turning-tests |
| [L-168](../experiments/u004/binding.md) | Formal | Rational algebra with the far-field and stress equations supplied. The differential field equations and the virial identity are separate. | stress-match |
| [L-169](../experiments/u004/binding.md) | Derived | Isolated equilibrium in the exponential family. A held object with a missing support can fail. This conclusion concerns distant strength and static energy. | L-144, L-147, L-168, static-stress |
| [L-170](../experiments/u004/inertia.md) | Formal | Finite weighted sums with the reduction to nonnegative weights supplied. No continuum or dynamics in the proof. | kinetic-weights |
| [L-171](../experiments/u004/inertia.md) | Derived | Conservative material model with no independent first-order induced fields. The lunar comparison is a scale test. Does not cover a current response beyond one scalar. | L-169, L-170, translate |
| [L-172](../experiments/u004/moving_metric.md) | Derived | First post-Newtonian metric under perfect-fluid and field assumptions. Observational values used for scale. No refit for preferred motion. | L-144, L-147, L-165, weak-fluid |
| [L-173](../experiments/u004/binary.md) | Derived | Normalizes the Green function to static gravity. Applies to weakly self-bound circular or eccentric binaries only. No inference of neutron-star mass or published-timing likelihood. | L-147, L-165, binary-weak |
| [L-174](../experiments/u007/polarization.md) | Derived | Linear metric tides and ideal round-trip light. Does not model detector control or calibration. Long-wavelength reduction requires small transit phases. | L-144, L-145, mirror-wave |
| [L-175](../experiments/u007/event.md) | Numerical | One known event and 115 overlapping comparison times. Detector calibration, sky, phase choice, noise and glitch treatment limit inference. The registered two-band threshold failed. | L-174, gw-event |
| [L-176](../experiments/u007/track.md) | Numerical | Same event as L-175, new statistic. Overlapping windows and segments. Identifies excess raw power, insufficient for the registered scalar decision. | L-174, gw-track |
| [L-177](../experiments/u007/correlation.md) | Numerical | Post hoc test design on the same event, fixed before this calculation. Full-track decision only. Limited sensitivity at early times and for distinguishing alternative polarizations. | L-176, conditional-gw |
| [L-178](../experiments/u004/current_response.md) | Formal | Finite rational weak-parameter and stiffness equations only. Does not analyze a field, causality or positive energy in a gauge theory. | shift-match |
| [L-179](../experiments/u004/current_response.md) | Derived | The common shift is adequate at first post-Newtonian order. The instantaneous curvature counterexample assumes this shift is exact at all distances, with no compensating fields. | L-171, L-172, L-178, mass-current |
| [L-180](../experiments/u004/stress_response.md) | Formal | Finite matching over rationals. No tensor calculus, measurement of waves or classification of other possible kernels. | tidal-matrix |
| [L-181](../experiments/u004/stress_response.md) | Derived | Conditional linearized result under a common local metric and specified source and wave class. No nonlinear exterior or emergence of a metric from graph motion. | L-174, L-180, retarded-stress |
| [L-182](../experiments/u004/stress_energy.md) | Formal | Rational real amplitudes with propagation along the third axis. Checks the sign and an unconserved counterexample. | work-cone |
| [L-183](../experiments/u004/stress_energy.md) | Derived | Conserved weak sources only. Binding stress is needed for prescribed point orbits. The calculation supplies neither a nonlinear binary solution nor an invariant local field energy. | L-181, L-182, metric-work |
| [L-184](../experiments/u003/focusing.md) | Formal | Rational evaluation and constant-rate contradiction. Observer normalization, pressure law and geodesic deviation are outside the proof. | ten-clouds |
| [L-185](../experiments/u003/focusing.md) | Derived | Weak balance uses a redefined coordinate density and shift current. The exact all-frame law is a postulate equivalent to Einstein's equation, with zero uniform extra term. No count-to-metric derivation. | L-181, L-184, volume-release |
| [L-186](../experiments/u003/clouds.md) | Numerical | Tests on known geometries only. The geodesic equations and time convention are supplied. | L-185, finite-cloud |
| [L-187](../experiments/u002/observer_marks.md) | Derived | Uses both directions and a world-sheet measure. Real graph deletions alone cannot provide the moving readings. | L-154, L-181, L-185, directional-pulse |
| [L-188](../experiments/u004/diamond.md) | Derived | Minimum within the stated common tensor and edge cancellation prescription only. Periodic source histories, without solving for the metric or executing additional graph operations. | L-187, grid-source |

## Assumptions

- **finite-cloud** — Specific prescribed interior, de Sitter, flat, vacuum radial and plane-wave geometries. Symmetric local release and proper time. Short-time and small-radius extrapolations.
- **directional-pulse** — Prepared polygonal or smooth chiral words with two future causal directions per crossing. Their symmetric product is the supplied metric source. Collapsed pairs only formal.
- **grid-source** — Two axial characteristics, optional rest for the second, centered full-step divergence, nonnegative integer translation weights applied to every component. Independent edge cancellation prescribed on the whole allowed pair graph.
- **ten-clouds** — Rational symmetric forms in an orthonormal frame. Ten supplied timelike directions. For the invariant-rate test the emission form is twice stress minus metric times its trace.
- **volume-release** — Infinitesimal geodesic cloud with zero initial relative velocity gradient. Smooth four-dimensional Lorentzian geometry and same pressure-weighted curvature reading postulated for every moving frame.
- **work-cone** — Ten real rational components of a symmetric source amplitude, four axial conservation equations and a prescribed trace-reversed bilinear form.
- **metric-work** — Metric variation fixes coupling. Weak retarded solution, conserved localized stress including confining forces, cycle averages and no incoming waves. The quadrupole reduction separately assumes a slow source.
- **tidal-matrix** — Five rational source coefficients, normalized density coefficient, positive squared inverse speed ratio and the stated transverse and trace equations after choosing an axis.
- **retarded-stress** — Linear metric response to an arbitrary conserved symmetric source. One flat retarded 1/r kernel, local algebraic rotation and reflection invariant couplings. Require radiative curvature transverse and trace free, or use the stated reciprocal alternative.
- **shift-match** — Rational doubled coefficient matches for g=1, transverse and longitudinal current strengths a,b and scalar inverse speed ratio squared s. The separate sign test supplies stationarity and nonnegative static cost.
- **mass-current** — Additional weak metric shift driven by mass current through transverse and longitudinal inverse Laplacians. Linear matter coupling, no other change at first post-Newtonian order. Unconstrained mode sign test assumes positive definite stiffness.
- **conditional-gw** — Use event pixels retained by the tested response as a common reference for residual correlations, with orthogonal projections before time selection. Gain stresses are fixed complex detector constants.
- **gw-track** — Same cleaned event release and known optical sky, per-detector spectral whitening followed by projection and summed power in the specified leading inspiral time-frequency windows.
- **gw-event** — Cleaned GWOSC GW170817 H1/L1/V1 strain version 2 at 4096 Hz. Fixed optical sky, fixed common propagation speed and frozen antenna geometry. Same linear chirp filter and time search in each data segment.
- **mirror-wave** — Weak plane wave of the single scalar with speed c_s on a flat background. Test mirrors and rays follow the same metric. Equal arms and ideal differential readout.
- **binary-weak** — Two weak masses in the preferred center-of-mass frame with negligible sensitivities, Newtonian relative orbit, common signal speed, outgoing scalar, weak slow-motion expansion. No external drive at the order of energy balance.
- **weak-fluid** — Isolated weak slow perfect fluid, standard PPN gauge and Newtonian matter continuity. Scalar speed may differ by a constant in local units. General relativistic gyroscope motion in the model metric.
- **kinetic-weights** — A finite list with nonnegative rational weights d and multipliers n at least one. Strict case requires at least one positive weight with multiplier greater than one.
- **translate** — Stationary elastic matter with no circulation or other first-order induced variables. Conservative regular comoving profiles even in velocity, scalar and matter cones coincide. Weak reduction assumes small net stresses.
- **static-stress** — Stationary solution for all matter including supports, local metric action, finite energy and no outer stress term. Flat translation symmetry of the coupled action. Optional spherical shell with positive radial stiffness.
- **stress-match** — Rational shell or integrated balance equations. Matter energy, scalar gradient energy and integrated pressure trace use the same units.
- **turning-tests** — Bound test motion with two prescribed turning radii or a perturbation at fixed circular angular momentum. Coordinate time at infinity. No companions, rotation or orbital fit.
- **ray-tests** — Prescribed outer turning rays from infinity or stationary finite endpoints in isotropic coordinates. Same photon action and weak strength, no intervening media, no refit.
- **spherical-static** — Prescribed compact stationary spherical source, weak mass parameter μ fixed at infinity. Particle and ray actions share the field cone. Test mass, vacuum exterior and no other multipoles. Strong predictions require unobstructed exterior.
- **site-scale** — Stationary parameter circuit with N causal steps of duration τ, ordinary reference volume (cτ)³ and mN² net marks per circuit. The optional speed cap, one-cell link flux, and attribution of ordinary site mass are separate, stronger hypotheses.
- **opposed-covers** — Allow a signed phase current on identical overlapping strands, a repeated first curve and piecewise smooth second path. Direct coupling of the mechanical source to the weak outgoing massless scalar. Ignore self forces.
- **outgoing-line** — Free chiral solution with nonzero mean magnetic moment. Finite preimages on the first path. Bounded one-sign charge density of full support, outgoing Maxwell field, no incoming power or other currents. Test leading radiation on the prescribed source.
- **charged-line** — Electric charge proportional to the phase current of the prescribed line. Classical spin projection, loop charge second moment and magnetic dipole compared with proton benchmarks. Supplied mass, charge and spin, no electromagnetic back reaction.
- **axial-divisor** — Integers in increasing powers, with vanishing two-component remainder after reduction by z²+6z+1. Positive total for the lower bound.
- **coherent-fold** — Unbounded half-step undamped 7-point grid. Integer footprint with finite support, active every other update, alternating between a shape and its one-cell translate. Repetition indefinitely from rest.
- **axial-kernel** — Unbounded uniform axial grid, c_s=1, half time steps, from rest. Extrapolate the measured period-four sequence indefinitely with replenishment. Work measured by the quadratic leapfrog energy.
- **ring-field** — Terminal vertex stream at prescribed external positions and time from two stationary ground-state word pairs. Unit-spacing undamped linear evolution from rest and finite reservoirs. Specified time averages, no back reaction.
- **directed-circuit** — Two prepared cyclic words are encoded by pendant stars. Only designated graph slides and terminal erasures are performed. Finite supply branches, reusable pulse stars and a dispatcher. The asynchronous bound counts legal forward word hops, without servicing the outlets.
- **chiral** — Free one-way phase on a prepared thin line in a uniform field, piecewise smooth generating paths. Kinematics, phase stiffness, tension and reciprocal metric variation supplied. Geometry of a regular surface requires a·b greater than −1.
- **words** — Prepared cyclic words of equal size with unit first directions, second speeds at most one, zero summed link vector and a synchronous local shift. Yield assigned at encounters. Integer axial alphabet or specified regular rational examples.
- **normal-modes** — Induced thin-line action under uniform external conditions. Allow a conserved temporal phase component and small out-of-plane perturbations about an exact circular motion. Fixed external background, no self interaction.
- **line** — Prescribed thin loop at constant external field, positive tension and compact phase stiffness. World-sheet action uses the local Minkowski metric, no self field. Pure winding, circular radial dynamics and infinitesimal test signals on the induced cone for the clock.
- **radial** — Prepared three-dimensional Euclidean shells, steady radial volume flux, fixed volume per ordinary quantum and external time.
- **action-source** — Set c_s=c. Matter follows the relativistic probe action in a smooth field. Resolved sources use the same variation for the field and the energy exchange. Ignore singular self interactions.
- **inventory** — Local isotropic scalar shortage and polar vector flux use a single field and first derivatives. Smooth dependence on an open set of freely variable data, dimension at least two, unit weak static response.
- **slope-match** — Scalar coefficients obey the two indicated lower-order matches. In the sign test the two quadratic terms vary independently over nonnegative values.
- **cavity** — Stationary ideal guide of fixed coordinate cross section, two Dirichlet ends and longitudinal scalar modes linearized in a prescribed stationary field. Equal integrated length on either side of the center. Ignore the guide’s own field.
- **ray-clock** — Straight rays of common local speed c between uniformly translating supports. Equal echo times, reciprocal transverse comparisons and reversal symmetry. A fixed amount of free action per circuit for the matter completion.
- **units** — Positive clock and length factors A,B normalize to one at U=0. Same relative field and matter action in local coordinates on each uniform offset. Static and temporal quadratic coefficients K_s,K_t in three spatial dimensions.
- **offset** — Uniform scalar offsets add in U=κP/c² and their differentiable effects on A,B compose multiplicatively. Local isotropic matter action starts with rest energy mc² and kinetic mass m. For the reciprocal branch K_s=1 exactly.
- **moving-region** — Nonnegative impulses in a fixed-width region translating at constant nonzero sub-wave speed along one grid axis. Either specified infinite 3-D undamped recurrence with step 1/2, speed one, from rest.
- **parity** — At integer center the even and odd longitudinal sectors have equal mass and equal second moments. Nonnegative unit mass on lattice sites.
- **clean-motion** — Exact fractional translation of the mean sampled Fourier profile, nonnegative weights with finite second moments. Quiet start on the unbounded undamped grids. Speed below one third of a cell per update for the example.
- **shots** — One independent unit mark per step. The example launches repeat phase and velocity with unbounded causal route lengths. Quadratic wave energy in the specified units.
- **quadratic-sheet** — A polynomial in a third variable with separately polynomial coefficients over a commutative domain. It vanishes at two distinct roots of the stated quadratic over a product of infinite sets. At (1,1) the leading coefficient is nonzero and 1 is a root.
- **translated-grid** — Infinite undamped 7- or 19-point cubic recurrence from rest, wave speed one and step 1/2. Prescribed spatially finite forcing repeated with translation by p cells on one axis every N steps. Nonzero cycle sum, 0 < 2|p| < N.
- **orbits** — Frozen A19, B19 and A7 walk snapshots, measured vector with stated interpolation. Independent velocity and unit external response, no back reaction, one strength calibration.
- **aliases** — Uniformly translating longitudinal profiles sampled on the undamped 19-point grid. Compare axial components at specified trailing sites and times.
- **motion-grid** — Two prescribed steady translations with fixed smooth ramps and finite times, 19-point evolution. Compare continuum fields of a continuous line to sampled losses. No back reaction.
- **translation** — Prescribed source moving uniformly at speed |v| < c_s. No incoming field. Compare the current at a fixed meter. For the steady solution use eternal motion and the decreasing branch.
- **wait** — Fixed symmetric clamped graph, quiet undamped recurrence, positive incident weights. Hop times are independent of the next direction. A finite remaining stage count uses the common waiting law after an adapted stop.
- **arrival** — Positive normalized compact distribution of terminal displacements and times in an otherwise undamped retarded medium. Compare leading scalar pulse at infinity in six orthogonal signed directions.
- **wave-action** — Undamped field from rest with constant quadratic wave coefficient ρ and coupling ρsP. Fixed smooth translated profiles, fixed charges and inertial masses. Vanishing net boundary terms.
- **capture** — Ordinary material capture and isotropic ejection with equal mass rate ρQ. Use a common linear response and central relative motion. For the speed bound take d zero, |j| ≤ c and g = 9.8 m/s².
- **evolution-runs** — Specified histories A and B of the local staggered grid, finite steps before reflected signals, mean terminal rates and link readings. Calibrate once at distance 24.
- **reciprocal** — Slow nonoverlapping spherical sources, inertial mass M, acceleration coefficient κ and active rate per inertia Q/M. No extra steady momentum flux in the pair test.
- **constituents** — Positive normal matter. A nonnegative linear combination of fixed proton and neutron counts is the only active charge. Bulk nominal composition with specified sensitivity perturbations.
- **convolution** — Fixed commuting shifts and translation-invariant weights. Coordinate increments are additive. Use the matched first moment at actual lattice sites.
- **meter** — A linear one-link difference meter on exactly the stated neighborhood. Require zero transverse response to every point impulse power.
- **fourier-grid** — Infinite unit cubic lattice with a single unit point loss, the specified 7- and 19-point operators and link gradient. Numerical quadrature and an expansion near zero wave number.
- **clamped** — Finite fixed weighted network. The potential vanishes on a nonempty boundary reachable from every interior vertex. All listed link weights are positive.
- **walk** — Symmetric conductance. Marks start off the boundary and stop before hitting it with finite mean steps. After a decision to continue the next neighbor is sampled in proportion to incident conductance. One loss at termination.
- **cubic** — An externally supplied unit cubic lattice with equal weights under permutations and independent sign changes. Terminal displacements may be restricted to one radius.
- **exterior** — Prepared unbounded three-dimensional Euclidean medium. Nonnegative compact spherical net losses for the exterior test, no other loss, stationary fields vanishing at infinity and zero initial circulation.
- **acceleration** — Probe has independent velocity. Its acceleration depends only on the local accumulated shortage and current, is rotation covariant and adds for independent sources. The sign and common coefficient require further assumptions.
- **pulse** — Undamped quiet continuum and an outgoing signal, smooth time-dependent point input, three dimensions, away from the singular center.
- **transport** — On a fixed medium the rate of normalized shortage equals outward divergence plus loss. Change of current responds linearly to the shortage gradient with optional uniform damping.
- **staggered** — Update site shortage and weighted bond current on alternating half steps with centered damping and fixed coefficients.
- **pair** — Two fixed positive sources in Euclidean space. Smooth steady current directed strictly inward on the outer sphere and toward its own center on each core sphere. Continuous positive density and no net production at stagnation points.
- **tracer** — Set the velocity of a probe equal to a single steady local flow velocity.
- **radial-loss** — The inward volume flux q per solid angle satisfies q > 0 and 0 ≤ r q′ ≤ q in the tested interval. Nonnegative core loss and nonincreasing nonnegative loss per radial interval suffice.
- **copies** — Independent identical sources at fixed geometry multiply the selected flux and derivative by source number.
- **emitter** — Count ordinary, core and excited sites together. Launch, replacement, conversion, merger and transfer have the signed increments in the supplied emitter ledger.
- **tip** — Use the prepared graph G_n from n at least eleven and only the single move selected by the local triangle and degree test.
- **weight-cap** — Each distinct birth weighs at least the reciprocal degree of each compatible parent. All erasures and all slides on a current minimum weigh at most a fixed cap after a common rescaling. Other births can weigh more.
- **birth-only** — Sample uniformly among distinct splits with the usual sharing and boundary moves. No erasures.
- **fan** — At a chord use all pieces of the fan with multiplicity, discarding triangles and circuits with a common hub. No feedback.
- **exposure** — Embed the graph jump chain in auxiliary continuous exposure with independent exponential holds at the current total vote rate. No physical time identification.
- **perimeter** — Track a simple rim of at least four sites without chord or common hub. Insert on subdivisions, slide across a new rim triangle and contract on erasure. Stop on failure.
- **broadcast** — A diagnostic bit passes among every participant including the common neighbor and all neighbors of an erased site.
- **loops** — Binary link sums vanish on triangles. Identify assignments agreeing on all closed walks. Carry old distinctions only when every intermediate move is consistent.
- **strip** — Start at a bare triangle and retain both boundary actions under face protection. Observe a prospectively chosen boundary subdivision.
- **faces** — A distinct change is allowed exactly when every common neighbor on the subdivided edge is the shared site on the smaller graph.
- **distinct** — Give every distinct next adjacency on live identities the same weight. Use one fixed fresh identity for all candidate births.
- **graph** — Finite connected simple graph, with no coordinates.
- **successful** — Each counted event adds or removes one site. Both event types are available.
- **oriented** — Choose the acting end of the sampled link with equal probability.
- **accepted** — Each sampled split or contraction takes effect. No rejected attempts.
- **uniform** — Each existing link has the same conditional probability of selection.
- **inherit** — Old marks stay with the parent and follow the survivor on contraction.
- **hops** — Shortest-path distance counts links of unit cost.
- **tree** — A tree with uniform subdivision or leaf insertion and uniform edge contraction as specified.
- **transfer** — Transfer a selected neighbor to the child, optionally sharing one other according to the rule.
- **sharing** — Share a second neighbor uniformly when one is available.
- **rewrite** — A split retains, transfers or shares each old link. A contraction removes duplicates.
- **schedule** — Condition on a fixed feasible sequence of event types.
- **pure** — Only splits, starting with minimum degree two, for the degree limit.
- **triangle** — Use the stated triangle tracking and substitution policy.
- **same-sampler** — Select the same link distribution for both event types, with a uniform parent orientation on splits.
- **ledger** — Preselect the region. Credit births to the parent and charge half a merger to each old endpoint.
- **contact** — One link nominated before each event, with one tick on its selection.
- **loss** — Tick on actual loss or coalescence of a preselected contact. Outside contractions preserve adjacency.
- **fresh** — Choose an incident link uniformly anew before the next event.
- **transfer-clock** — Follow a nominated contact. Count actual loss with distinct surviving ends. Renew on coalescence too.
- **off-path** — Distinct watched contacts start off the marked path. Stop at their first loss.
- **relay** — A passive bit passes to both selected endpoints and their child, or to the survivor.
- **common-stop** — Use a common stopping time of finite expected exposure for the mean difference.
- **single-start** — A single site can split without a link. Use the stated probe and clock initialization.
- **fit** — Coefficients, finite interval and selection rules are those of the frozen numerical protocol.
- **inverse** — Only accept directed mergers that a legal transfer with sharing can undo.
- **reject** — Count an invalid proposal as a zero change without redrawing.
- **unmarked** — Forget all vertex labels and observer records. Sum probabilities across equally shaped target graphs.
- **paired-moves** — Use the matched-neighbor or uniform legal-move probabilities, including their respective boundary action.
- **uncapped** — Do not reject splits at an artificial population ceiling.
- **move-support** — Every transfer with sharing, leaf fallback, singleton boundary move and legal inverse has positive probability below any stated ceiling.
- **unit-weight** — Each site has at least degree in birth weight and at most its exact inverse count in death weight. Use the stated pair and singleton laws.
- **ordinary** — On connected graphs of at least three sites allow exactly the splits with sharing and their directed inverses.
- **additive** — Allow any symmetric function of the two endpoint degrees summed over links, plus fixed multiples of triangle and bridge counts.
- **flux** — On a neutral graph seek an antisymmetric static link field with divergence 4 minus degree at each site.
- **arrows** — Keep a two-outgoing orientation on the neutral graph. Require directed path replacement and exact local recovery of arrows.
- **parent-draw** — Given a splitting parent, choose its transferred neighbor uniformly before sharing.
- **identity** — Credit a split to its parent and charge the whole loss to the removed site.
- **two-channels** — The local instrument can identify two unit-weight directed transfer channels before a step. It is silent at one site.
- **fair** — Propose a split or a contraction with equal probability, independently of the choice of oriented link.
- **size** — At least three sites for the bound. Two sites have the singleton boundary exception.

## Lean declarations

- **L-001** — `Universe.successful_gain`
- **L-018** — `Universe.Graph.recovery_iff`
- **L-019** — `Universe.Graph.directions_pos`, `Universe.Graph.fraction_bound`, `Universe.Graph.drift_bound`, `Universe.Graph.fair_gain`, `Universe.sharp`, `Universe.pair_exception`
- **L-020** — `Universe.Population.mean_bound`, `Universe.Population.lower_tail`, `Universe.Population.eight_per_site`, `Universe.Population.budget_bound`
- **L-023** — `Universe.Graph.incident_other`, `Universe.Graph.incident_bound`, `Universe.Graph.balance`, `Universe.Graph.local_bounds`, `Universe.local_sharp`
- **L-027** — `Universe.cycle_obstruction`
- **L-028** — `Universe.Graph.channels`, `Universe.sampling_gains`
- **L-030** — `Universe.Graph.spare`
- **L-031** — `Universe.Clock.tick_bound`, `Universe.Clock.boundary`, `Universe.Clock.stopped`
- **L-033** — `Universe.Graph.birth_bound`, `Universe.Graph.split_floor`
- **L-035** — `Universe.Turnover.bound`, `Universe.Turnover.three`, `Universe.Turnover.visit`
- **L-037** — `Universe.Ceiling.gap`, `Universe.Ceiling.obstruction`
- **L-039** — `Universe.Charge.separate`, `Universe.Charge.unique`, `Universe.Charge.fallback`
- **L-046** — `Universe.Graph.distinct_bound`, `Universe.Graph.distinct_floor`, `Universe.Graph.distinct_ratio`, `Universe.Graph.distinct_connected_bound`, `Universe.Graph.distinct_connected_floor`, `Universe.Graph.distinct_counterexample`, `Universe.Graph.distinct_connected_sharp`
- **L-047** — `Universe.TwoSteps.block_probs`, `Universe.TwoSteps.mean_bound`, `Universe.TwoSteps.tail`, `Universe.TwoSteps.budget`
- **L-052** — `Universe.Descendants.census`, `Universe.Descendants.clock`, `Universe.Descendants.depth`, `Universe.Descendants.spend`, `Universe.Descendants.ticks`, `Universe.Descendants.generations`, `Universe.Descendants.boundary`
- **L-053** — `Universe.Unbounded.discount`, `Universe.Unbounded.charge`, `Universe.Unbounded.drift`, `Universe.Unbounded.cauchy`, `Universe.Unbounded.waiting`
- **L-057** — `Universe.Faces.keep`, `Universe.Faces.surplus`, `Universe.Faces.step`, `Universe.Faces.elapsed`, `Universe.Faces.returning`
- **L-061** — `Universe.Strip.next`, `Universe.Strip.finite`, `Universe.Strip.exposure`
- **L-069** — `Universe.Core.end_step`, `Universe.Core.optimal`, `Universe.Core.risk`, `Universe.Core.run_length`
- **L-071** — `Universe.Relay.ends`, `Universe.Relay.discount`, `Universe.Relay.initial`, `Universe.Relay.decay`, `Universe.Relay.example_bound`
- **L-076** — `Universe.Return.certificate`, `Universe.Return.transform`
- **L-081** — `Universe.Parts.valid`, `Universe.Parts.trivial`, `Universe.Parts.extend`, `Universe.Parts.witness`
- **L-084** — `Universe.Perimeter.exposure`, `Universe.Perimeter.return_price`, `Universe.Perimeter.increments`, `Universe.Perimeter.necessary`, `Universe.Perimeter.compare`, `Universe.Perimeter.risk`
- **L-087** — `Universe.Alarm.rates`, `Universe.Alarm.closure`, `Universe.Alarm.cost`, `Universe.Alarm.discount`, `Universe.Alarm.large`, `Universe.Alarm.remote`
- **L-091** — `Universe.Lifetime.fraction`, `Universe.Lifetime.packing`, `Universe.Lifetime.window`, `Universe.Lifetime.ratio`, `Universe.Lifetime.repeat_bound`, `Universe.Lifetime.renewal`
- **L-095** — `Universe.Footprint.charges`, `Universe.Footprint.gain`, `Universe.Footprint.bare`, `Universe.Footprint.price`, `Universe.Footprint.ticks`
- **L-098** — `Universe.Reselect.ratio`, `Universe.Reselect.power`, `Universe.Reselect.jump`, `Universe.Reselect.gain`, `Universe.Reselect.average`
- **L-100** — `Universe.Ball.read`, `Universe.Ball.ends`
- **L-105** — `Universe.Weights.opportunity`, `Universe.Weights.price`, `Universe.Weights.changed`, `Universe.Weights.budget`, `Universe.Weights.interior`
- **L-109** — `Universe.Emitter.balance`, `Universe.Emitter.closed`, `Universe.Emitter.steady`, `Universe.Emitter.one_merge`
- **L-110** — `Universe.Radial.drops`, `Universe.Radial.spread`, `Universe.Radial.calibration`, `Universe.Radial.mass_error`
- **L-113** — `Universe.Current.difference`, `Universe.Current.history`, `Universe.Current.consistent`, `Universe.Current.reduction`, `Universe.Current.edge_work`
- **L-118** — `Universe.Stopped.nonpositive`, `Universe.Stopped.unique`, `Universe.Stopped.terminal_field`, `Universe.Stopped.difference`
- **L-121** — `Universe.Direction.switch`, `Universe.Direction.radial`, `Universe.Direction.direction`
- **L-124** — `Universe.Reciprocity.universal`, `Universe.Reciprocity.reference`, `Universe.Reciprocity.contrast`, `Universe.Reciprocity.equal_counts`
- **L-128** — `Universe.Arrival.total`, `Universe.Arrival.point`
- **L-130** — `Universe.Waiting.localize`, `Universe.Waiting.adjacent`
- **L-137** — `Universe.Sheet.plus`, `Universe.Sheet.times`, `Universe.Sheet.identity`, `Universe.Sheet.plane`, `Universe.Sheet.reduce`, `Universe.Sheet.obstruction`
- **L-139** — `Universe.Width.sector`, `Universe.Width.parity`, `Universe.Width.aggregates`
- **L-143** — `Universe.Shell.scales`, `Universe.Shell.unchangedSpace`, `Universe.Shell.sameSpeed`, `Universe.Shell.fixed`
- **L-148** — `Universe.Ledger.matchSlope`, `Universe.Ledger.equalSlope`, `Universe.Ledger.conformal`, `Universe.Ledger.allowed`, `Universe.Ledger.equalPowers`
- **L-150** — `Universe.Loop.minimum`, `Universe.Loop.minimumBound`, `Universe.Loop.virial`, `Universe.Loop.integrated`, `Universe.Loop.balanced`
- **L-153** — `Universe.Crossings.add`, `Universe.Crossings.scale`, `Universe.Crossings.cross`, `Universe.Crossings.closed`, `Universe.Crossings.rates`
- **L-158** — `Universe.Divisor.reduction`, `Universe.Divisor.congruences`, `Universe.Divisor.multiple`, `Universe.Divisor.minimum`, `Universe.Divisor.exampleEight`
- **L-163** — `Universe.Site.strength`, `Universe.Site.storage`, `Universe.Site.capacity`, `Universe.Site.inlet`
- **L-168** — `Universe.Binding.residual`, `Universe.Binding.mass`, `Universe.Binding.shell`, `Universe.Binding.source`
- **L-170** — `Universe.Inertia.mono`, `Universe.Inertia.strict`, `Universe.Inertia.forceFlat`
- **L-178** — `Universe.Shift.coefficients`, `Universe.Shift.binding`, `Universe.Shift.repaired`, `Universe.Shift.staticChoice`, `Universe.Shift.stableCost`
- **L-180** — `Universe.Tide.partialMatch`, `Universe.Tide.unique`, `Universe.Tide.reciprocal`, `Universe.Tide.common`
- **L-182** — `Universe.WaveWork.onCone`, `Universe.WaveWork.positive`, `Universe.WaveWork.notConserved`
- **L-184** — `Universe.Cloud.ten`, `Universe.Cloud.uniform`, `Universe.Cloud.incompatible`
