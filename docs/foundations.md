# Open questions about the foundations

[Research objective](../README.md) · [Plan](../RESEARCH_PLAN.md) · [Current step](../AGENTS.md#current-step)

## 1. What is a quantum of space?

**Open.** The number of distinct quanta, the volume they occupy together
and their connections can change at different stages of a split. Keep
these quantities separate. The ball and thread pictures suggest tests
without requiring an external space to put them in.

### When does volume change?

Imagine following one quantum through a split and a subsequent merge.
Use its initial volume as one unit where volume is defined.

| Possibility | During the split | During the merge |
| --- | --- | --- |
| Instantaneous change | One unit becomes two at the moment the count changes. | Two units become one at the moment of merger. |
| Gradual deformation | A single connected body grows from one unit toward two before separating. | The combined volume falls from two units toward one over a transition. |
| Shared volume | Two distinguishable descendants initially occupy the same region. Its total volume stays one. | The descendants can recombine without the region shrinking. |
| Emergent volume | A point has no assigned volume. Local relations change. | Infer any change of volume from the behavior of surrounding observers. |

The first three rows describe possible behavior. The last describes what
we put into the model. A model of points could still produce gradual
growth or shared volume when viewed at a larger scale.

**A discriminating test.** Place two passive probes on opposite sides
of a changing region. Compare the number of quanta, the probes’ separation
and the travel time of a signal between them before, during and after a
split. Repeat for a merge and for an undisturbed region. A change detected
while the count is still one would give the intermediate stage measurable
consequences. Observing only the endpoints could miss it completely.
Test signal speed separately before interpreting a delay as a change of
distance. Inferring volume also requires a geometry.

### Can a thread look like space?

Distinguish neighbors along a one-dimensional thread from neighbors as
measured by an observer. Merely bending a drawing of a chain leaves the
number of links along it unchanged. Specify what bending or pressure changes
in the model, such as link lengths or which segments can interact. Compare
with the same chain without that change. If a simulation supplies positions
in three dimensions to decide which segments touch, it has assumed that
geometry.

For the proposed connection to matter, define what prevents a knot from
unwinding or passing through itself. Then test whether localized patterns
persist through splits, mergers and perturbations. A cycle in a graph
alone does not specify a knot.

### Can distant quanta remain related?

Two quanta could be close along the thread yet far apart by an observer’s
ruler. If every thread link also carries ordinary signals in one hop,
explain how a signal-based ruler could still report a large distance.

Keep quantum entanglement as a separate hypothesis. A shared origin can
give two descendants matching records. For U-008, compare correlations
across independently chosen detector settings with a shared-randomness
control. Document whether a hidden connection can transmit the setting
during a trial. That would change the assumptions of a
[Bell test](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/entanglement-in-action/chsh-game).

The point model also leaves open local or nonlocal relations and a whole
history specified at once, as in a block universe. The order in which
software evaluates the model does not settle those questions.

## 2. How much must exist at the beginning?

**Aim to start with one quantum.** Explore simpler, prepared starting
conditions first so we know what behavior to look for. A model might
sustain a structure once supplied and still be unable to produce it.
Test those abilities separately.

For example, use a regular grid to check the dimension measurement.
Then start with paths and branched trees to see what geometry the rules
can generate. Once there is a reproducible result, remove the initial
structure in stages, down to a linked pair and finally one quantum.
Compare at the same system size with the same rules and parameters.

If the single quantum gets stuck, record the first unavailable operation.
Keep investigating the simplest working start and use it to identify
what the one-quantum model would have to generate on its own.

## 3. What does a clock measure?

**Working hypothesis.** How much space an atom can consume per microscopic
tick may be fundamental. Time as an observer experiences and measures it
may emerge from interactions. We have no independent way to count those
microscopic ticks yet. Whether they are local or synchronized remains open.

Keep three counts distinct. The simulator orders updates. A proposed
microscopic rule might give an atom opportunities to consume space.
An observer counts cycles of a repeatable interaction, such as a signal
returning to its source. One software update need not correspond to one
opportunity or one clock cycle.

### A consequence for the hourglass

Suppose a model specifies $K$ microscopic ticks during which a formation
consumes a total amount $C$ and a nearby clock completes $N$ cycles.
For positive counts,

$$
\frac{C}{N}=\frac{C/K}{N/K}.
$$

If consumption per microscopic tick stays fixed while the clock completes
half as many cycles over the same number of ticks, consumption per clock
cycle doubles. A claim of constant flow must say which denominator it uses.
This example assumes actual consumption stays fixed. A fixed capacity alone
would still allow actual consumption to vary with the supply of space.

### A test without access to microscopic ticks

Have two clocks count different repeatable interactions between the same
two meetings. Calibrate their cycle ratio side by side. Let one follow a
different path and compare their accumulated counts when they meet again.
Repeat with the clock mechanisms exchanged between paths. A difference
that follows the path across clock types is evidence for a common timing
effect. A difference that follows one mechanism calls for a test of that
clock's sensitivity to its surroundings.

This comparison needs no access to $K$. If both clocks change rate by the
same factor, their ratio alone cannot reveal that factor. To distinguish a
microscopic tick from a choice of units, look for a prediction that changes
an observable ratio.

## 4. Is randomness fundamental?

**Open.** Start with simple probabilities when a model needs a choice.
Use a seeded generator so we can replay a run, then test fresh seeds.
This modeling choice leaves open whether the underlying physics is
random or a complete microscopic state would determine its future.

If the distinction matters for a result, compare the stochastic rule
with a deterministic local rule. Specify which information determines
the next event, including the selection of its location. Look for a
prediction that differs, such as correlations between successive events
even when their overall frequencies agree.

### Branching histories

Splitting a quantum changes one configuration of space. A separate idea
for U-008 is that a binary measurement could lead to two histories, one
for each outcome. Specify how an observer acquires a record and how the
model predicts outcome frequencies before adding this mechanism.

Recombining similar histories would require a further rule. Consider two
histories in which a detector has reset but a notebook still contains
different results. Which records survive a merger, and what would a
second observer read? A proposed connection to the Mandela effect remains
speculative. It would need an independently testable prediction that
distinguishes it from shared errors in recall.
