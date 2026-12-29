# U-002b.07 · Can adjusting the rates keep a measurement local?

## Protocol before tests

Earlier [local changes](face_rule.md) could
protect a formation at the cost of a special
starting state or a fixed hub. Before tuning
feedback, ask which adjustments **cannot**
retain a small, continually renewed reading
of the same old distinction.

Use the same legal graph changes. Give each
distinct vote a nonnegative weight, chosen
using the entire past if desired. Normalize
by total weight $Z$. Test conditions that
allow any suppression of erasures, even
suppressing all of them. Use arbitrary initial
connected graphs with at least one detectable
old sign, and permit measurement on any member
of a fixed list of consistent old assignments,
discarding lost assignments without adding
new ones. Stop on losing all access or when
[near-optimal membership](reselect.md) $h$
exceeds an arbitrary fixed $M\ge4$.

1. At every step allow a common rescaling of
   all weights to meet these bounds. At every
   birth require weight at least $1/d$ for
   **each** compatible acting endpoint of degree
   $d$. Require all slides on minimum circuits
   and all erasures to have weight at most a
   fixed integer $B\ge1$. An action affecting
   several circuits gets one weight. No upper
   bound on other births. Assume a finite positive
   total and use one fresh identity for candidate
   births.
2. Count the number of changes to the **entire
   set of minimum detecting circuits** as sets of
   links on permanent identities. Count a slide
   replacing a corner even if the length stays
   unchanged. Predict finite expected count to
   the stop, regardless of whether the stop ever
   happens. Thus if $h$ remains bounded and some
   sign survives indefinitely, the entire set of
   shortest circuits must eventually stop changing
   almost surely. This would rule out continued
   turnover even when any chosen external clock
   can run down. No claim about turnover on longer
   circuits.
3. Predict actual exit almost surely in two
   subclasses. Allow any bounded erasure weights
   in both. First take all births at weight one.
   Then take birth weights no higher than the
   sum of reciprocal degrees of compatible
   parents, retaining the lower bounds. Test the
   relation with [exposure](../u005/unbounded.md).
4. Check a rational drift proof in Lean (V-026)
   and enumerate extremal weights separately for
   **each** vote. Check through five labeled sites
   and reserve six-site shapes, the shared junction
   example and a deliberately ineligible rule
   suppressing every insertion at zero weight.
   Use $B=1,3$ in exact tests and no random seeds.
   Keep any negative example even if the upper
   bound on expected changes can be repaired.
