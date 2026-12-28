# V-001 · Formal verification pilot

## Scope set before the full proof

Check [L-019](../experiments/u001/bias.md) and the part of
[L-018](../experiments/u001/inverse.md) it needs. The original
solver demonstration checked arithmetic **assuming** the merger
bound and one three-neighbor lemma. Here the target is a proof
for arbitrary finite connected simple graphs on at least three
sites. Use the specified split, directed merger proposal, uniform
edge orientation, fair coin and no redraw. Keep count drift per
attempt separate from per accepted event.

1. Express recovery at a directed link using the neighborhood of
   the contracted vertex and the links restored by a split. Check
   the local test and prove the global fraction bound in Lean.
   Include a sharp example and the two-site exception. Check the
   fair-coin inequality with exact arithmetic.
2. Independently challenge the arithmetic with Z3 and SymPy,
   including an inadmissible change of denominator. Require the
   two-site control to contradict the unrestricted lower bound.
3. Replay the existing direct enumeration through six sites. It is
   a separate check of the graph interpretation. No stochastic
   trajectories, seeds, or fits are needed.
4. Reject unfinished proofs, unexpected axioms and stale claims
   in the register. Label any partial formalization explicitly.
   A proof cannot certify the match to the simulator or the world
   without independent work on those questions.

Keep U-001g.04 reserved for the next timed experiment.

## Result

**Three law statements checked in Lean.** Eight named declarations
passed their contracts and axiom audits with Lean 4.37.1. Python
3.12.3 used [pinned solver versions](requirements.txt). The
[reproduction procedure](README.md#run-the-checks) needs no stored
simulation data.

- **L-001.** [Successful gain](Universe/Drift.lean) reduces the
  expectation to $2p-1$ for rational $p$ when every proposal succeeds.
- **L-018.** [Neighborhood reconstruction](Universe/Graph.lean)
  characterizes an ordinary inverse by the two possible degree cases.
  In one, the removed site has degree two and the survivor is a leaf.
  In the other, the removed site has degree three and the endpoints
  share exactly one neighbor. The proof uses complete adjacency rows
  for the two sites. Other links are unchanged by definition.
- **L-019.** [Counting proposals](Universe/Bound.lean) proves the
  graph-wide bound, including the three-site path where the bound
  fails for the center alone. The [gain proof](Universe/Drift.lean)
  uses the split reconstruction relation itself and proves positivity
  of the denominator. The general inequality uses rational weights.
  The [prism and pair](Universe/Examples.lean) attain respectively
  $1/6$ and zero expected gain under the boundary convention.

The [independent controls](checks.py) confirm a change of denominator
matters. On the prism there are 12 legal mergers out of 18 directed
proposals. At a fair coin the expected change is $1/6$ per attempt,
but $1/5$ per accepted event. The extra two-site counterexample
defeats the bound without the size condition. The negative control
for L-010 finds that a common sampler rules out negative expected
sources above half splitting, while distinct samplers can allow them.

The direct replay reproduced 27,475 connected labeled graphs,
436,988 directed proposals and 87,200 recoveries. These finite
cases check the interpretation of the graph operations. The
arbitrary-size conclusion comes from the proof. The enumeration
of alternative histories in U-001g.02 remains separate.

## Failure checks

A clean Linux installation reproduced the build, all registered
theorem audits, symbolic controls and exhaustive counts. Three
separate edits in a disposable checkout tested the checks themselves.

| Deliberate change | Detection |
| --- | --- |
| Replace the proof of the fair bound by a new axiom. | The transitive axiom audit rejected the new assumption. |
| Weaken the conclusion to nonnegative drift. | The independent contract still required at least one sixth. Lean rejected the type mismatch. |
| Edit the generated evidence index alone. | The registry check refused the stale file. |

These controls check the verification process. They cannot detect a
scientifically wrong definition that both a proof and its contract
share. Independent implementation checks and counterexamples remain
part of the research cycle.
