# U-005a.07 · Do alternative paths help a signal?

## Protocol before checking graphs with loops

Keep the [passive copying rule](signal.md#selected-edge-relay).
Change only whether a splitting site shares a second neighbor.
Do not assume that the bit travels across that second link.
A message still spreads only via the selected edge and its child.

### General prediction

For any nonempty set of carriers outside the target, let $d$ be
their minimum hop distance to it. Use every shortest path of
length $d$ from any carrier to the target. Let $M$ count their
union of links, $B$ their distinct first links and $S_i$ the
[L-006 split weight](../u001/drift.md) on common links **excluding**
first links. Count continuations over the entire union. Without
sharing, $S_i$ simply counts those common internal links, including
the last link if $d>1$ and it is unavoidable. We predict

$$
m\Pr(\Delta d=+1)=p S_i,\qquad
m\Pr(\Delta d=-1)=p B+(1-p)M.
$$

Compare both coefficients and the merge count independently
on all connected labeled graphs of two through five vertices,
all nonempty carrier sets and outside targets. A single unexpected
change or coefficient refutes the proposed reduction.

If correct, these inequalities should imply that **tree delivery
is a lower bound** for eventual delivery at the same initial
distance under either rule. Seek a proof, including for a finite
separation barrier. This does not imply equality.

### Finite test

Start each graph on the same size-15 path or binary tree as
[U-005a.06](signal.md). Use sender 7 and the same target rule for
distances 2, 4 and 6 simultaneously. Use transfer alone, then
transfer with sharing, with paired event uniforms. Compare at
$p=0.80,0.95,1$. Each run uses a single bit. Follow all targets
even through mergers. Record first reception via a merge separately.

Measure delivery by $H=1,2,3$ where $H$ adds $1/m$ just before
each event. Count the first event taking $H$ to or beyond the
specified value. This is a diagnostic based on expected contact
ticks, unavailable to an individual observer. It avoids comparing
equal event counts at very different link populations. A cap of
$2^{18}$ attempts is a failed horizon. Count failures and do not
drop them.

At 95% and four hops predict that the **observed fraction already
delivered** under sharing by $H=3$ exceeds the exact *eventual*
tree probability by at least three trial standard errors on each
shape in both cohorts. Require the advantage over matched transfer
also to exceed three paired standard errors. Verify that the
transfer-only fraction stays below the eventual tree probability
within five standard errors or five counts. Report results at the
other distances, earlier readings and other rates. Test how much
of the main effect survives excluding receipts on a merger.

Use 8,192 IDs per cohort, 0–8,191 and 8,192–16,383. Keys
(55, shape, percent, ID, channel) with the same shape and channels
as the first signal test. Pair trial IDs across rules. Preserve
results if the numerical prediction fails. A larger finite delivery
fraction than the entire tree ceiling would show an effect of
sharing that a longer wait in that tree could never reproduce.
