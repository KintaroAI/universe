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

## Distance law and delivery bound

**The tree is a worst case for eventual delivery in this class.**
The lower bound holds on every finite connected simple starting
graph with these updates. The initial carrier set need not even
be connected.

### One event

A contraction shortens distance by one exactly on the union
of shortest paths from the carrier set to the target. Contracted
carrier labels are simply the images of the old carriers. The
[L-006 path lifting argument](../u001/drift.md#result-and-proof)
also applies to the minimum over endpoint choices. Thus the
contraction count is $M\ge d$.

For a split incident to a carrier, both endpoints and the child
become carriers. The first step of any affected old shortest
path can be skipped. There is a decrease exactly when the link
is a first link of such a path. To see necessity, project the new
child back to the parent. Each new carrier maps to an old carrier
or one of its neighbors. A shorter route would have to start at
such a neighbor at old distance $d-1$ from the target. Adding the
selected link at its start makes an old shortest path. No decrease
can be larger than one. Identifying the child with its parent
in this argument works even when a second neighbor was shared.

All other splits leave the carrier labels fixed. No old distance
can fall. The minimum rises only when the selected link is on
every shortest path and no such path can be lifted at unchanged
length using the shared link. On an unavoidable link all the
eligible continuations count, including branches toward different
carriers. This gives exactly $S_i$. There are at most $d-1$ such
links, since first links are excluded. Hence

$$
m\Pr(+1)=pS_i\le p(d-1),\qquad
m\Pr(-1)=p B+(1-p)M\ge 1+(1-p)(d-1).
$$

### From local changes to eventual receipt

Take the [tree function $F_L$](signal.md#eventual-delivery). It
decreases with distance. The conditional change of this function
was zero on the tree away from the boundaries. Reducing the
probability of an increase in distance and raising that of a
decrease gives **nonnegative** expected change at every such
graph state. No assumption of independent paths is needed.

Stop on delivery or distance $L$. While waiting, a decrease
is always possible with probability at least $1/(m_0+2t)$
at event $t$ because each update adds at most two links. Thus
another change occurs almost surely. Given a change, its chance
of decreasing is at least $1/L$ within the barrier. A block of
at most $L$ decreases would force termination. The chance of such
a block stays bounded below by $L^{-L}$, so termination is almost
sure. Summing the conditional inequalities to a finite cutoff
and then taking the limit for the bounded score proves

$$
\Pr(\text{delivery before reaching }L)\ \ge\ F_L(d_0).
$$

Letting $L$ increase yields the tree lower bound on eventual
delivery. In particular for $p\le1/2$ delivery is certain under
either graph rule. For larger $p$ the inequality alone gives no
upper bound below one. The comparison is about probability before
a distance barrier or with unlimited waiting. It gives no fixed
event deadline.

[Independent enumeration](check_relay.py) agreed for 2,019,763
rewrites in 55,702 carrier and target configurations on all 771
graphs. Separate orientation and sharing weights used integer
units of one twelfth for every split choice.
