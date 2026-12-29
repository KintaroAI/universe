# U-002a.06 · How much persistence does tracking the whole family buy?

## Protocol before trials

[L-055](../u005/unbounded.md) concerns eventual loss. Test
actual lifetimes and replacement frequencies at finite sizes.
Use [distinct changes](../u001/distinct_growth.md). Start
at one. At the first crossing of 1,024 sites choose 32
triangles uniformly without replacement from those present
using stream `(69, ID, 0)`. Accept overlap. If fewer occur,
use all and report the shortfall. Record the fraction of
worlds with none. A detector can be destroyed on its next
move. No further selection or planting.

For each triangle, compare a single [switching record](tracks.hpp)
using the fair latent parent to the [whole family](descendants.md).
Keep all possible histories of role changes. Exact duplicates
with equal future behavior can be combined for existence
claims. Record whether a descendant has switched all three
roles via splits and has no original corner. Also record
the less restrictive test of simply having no original
corner. Do not count the removal of a corner in a merger
as a split. Do not discard visits below the detection size.

1. Record survival and whether replacement ever occurred by
   first arrivals at 4,096, 16,384 and 65,536. Include every
   initial triangle in each denominator. The single track
   is a member of the whole family while alive. Require
   this pathwise inclusion. Predict a positive difference
   exceeding three graph standard errors for survival at
   16 times detection and for ever fully turning over by
   64 times detection. Expect **less than 10%** of whole
   families to turn over by that point, with a margin of
   three errors. The old 10% theorem applies to a different
   sampling and tracking convention.
2. On the same graph also test [the local restriction](face_rule.md)
   **only from detection onward**. Copy the entire sampler
   and random streams at detection. Before committing to this
   intervention, check that these graphs admit the restricted
   dynamics and that every subsequent state allows a vote.
   If a guarantee is unavailable keep this comparison off and
   log why. A separate comparison from initialization belongs
   to U-002b.03. Do not suppress failed or stuck histories.
3. Use excluded IDs 3070–3077 for implementation checks and
   timing. Compare direct inspection of graph outputs to the
   event tracker, including ambiguous erasures and splits.
   Use 512 worlds per cohort, IDs 28000–28511 and
   28512–29023. Keep the established cap of eight times
   the final size for distinct sampling from one. Withhold
   a pass if any crossing fails or a cohort lacks coverage
   in more than 5% of worlds. Use paired contrasts per world,
   sample standard deviations divided by the square root
   of world count, no pooling. No claim of permanent matter,
   recovery after damage, or physical time from these tests.

## Validation and intervention decision

The [activity proof](face_rule.md) guarantees a legal change
after every detection crossing, even on the unrestricted
graphs. Keep the intervention. Use the eight-times cap on
total steps through both periods. No change to the graph at
detection. Reject an entire proposal when the restriction
fails. The restricted branch reuses the state of each stream,
including the thinning stream.

[The global integer check](test_face.cpp) agreed with
[the local restriction](face.hpp) on 8,666 birth and 2,241
death proposals. It blocked 4,223 and 407 respectively.
Disabling the restriction reproduced the existing distinct
trajectory. The first validation build omitted the earlier
detector's inspection macro. Enabled it for the reference
build. [Actual output inspection](family.cpp) then matched
all indexed updates for 3070–3077 through 4,096 in both
copies. The full eight-ID timing to 65,536 was 4.92 s with
four CPU workers. The [analysis](analyze_family.py) checks
record counts and ledger identities before comparisons.
The family state consists of the ordered triple and three
bits recording switches. Only identical states for the
same initial sample are combined.
