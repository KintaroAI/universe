# U-003b.01 · When can an outward emission make a net sink?

[Proton proposal](https://kintaroai.com/blog/2026/02/06/universe-2.0-concept/) · [Original flow calculation](../../docs/derivations.md#two-different-meanings-of-constant-flow) · [Inverse plan](../../RESEARCH_PLAN.md#inverse-problem--a-proton-as-input)

## Protocol before calculation

Assume a core that returns to its initial state after each cycle.
It launches a disturbance. A completed collision can remove a
quantum of ordinary space. The sum of all ordinary and excited
quanta is the count of interest. Count the core too. A change of
state or of location by itself changes no count. Later tests may
replace count by another volume measure.

Hold background splits and merges balanced. Subtract crossings
when measuring what was created or consumed inside a control
surface. Use arbitrary finite histories before taking long-time
averages. No stochastic assumptions or physical clock yet.

Compare four ways to do this with splits and merges.

- A split adds one excited quantum. A later merge with ordinary
  space returns one ordinary quantum.
- A core emits an excitation of an existing quantum and is reset
  without a split. A merge with ordinary space removes the excitation.
- A new quantum can continue after merging with an ordinary quantum.
  A later merge ends the disturbance.
- The core emits an ordinary member of itself and has to replace it.
  Test replacement by capture and replacement by a split separately.

Predict that each extra merge beyond the splits gives one net
loss. One split followed by one merge should be neutral at large
radius. Incoming ordinary and outgoing excitation fluxes can cancel
on an inner surface. A repeated first-order catalyst which never
terminates should violate a bounded throughput condition if it
continues consuming a fixed amount per unit distance forever.

Check exact small histories and a ledger under arbitrary partitions
of a trajectory into regions. Use a nonreturning core and a
disturbance still in flight as negative controls for closing a cycle.
Reserve two-shell recrossings, loss of the last disturbance to the
exterior, simultaneous overlapping incomplete cycles and an
accelerated reset for a separate check. Reject the account on any
unexplained unit. V-027 will check the finite accounting in Lean.
The ledger is necessary for a count sink. It predicts no acceleration.

## The sign depends on how the proton emits

Let $O,E,K$ count ordinary, excited and core quanta in one
region. Set $N=O+E+K$. Use $I$ for the signed number entering,
$B$ for splits and $D$ for merges over the same interval.

$$
\Delta N=I+B-D,\qquad
-\Delta O=D-B-I+\Delta E+\Delta K .
$$

This is bookkeeping. Each birth adds one, each merger removes
one, and internal conversions cancel. An excitation has no
independent count if it is just a mark on existing space. For a
closed region ($I=0$) with the same core and excited inventories
at both ends, **consumption requires more mergers than splits**.
If the inventory instead stays fixed by outside supply, then
$I=D-B$. Divide by elapsed time only after choosing a clock.

Here is what one completed emission costs in a closed region.
An entry $E+O\to O$ denotes a merger. The surviving site is
ordinary.

| Launch and reset | Fate | Splits | Merges | Ordinary loss |
| --- | --- | ---: | ---: | ---: |
| Create one extra $E$ by splitting | $E+O\to O$ | 1 | 1 | 0 |
| Excite one $O$ without splitting | $E+O\to O$ | 0 | 1 | 1 |
| Create one extra $E$ | $E+O\to E$ then $E+O\to O$ | 1 | 2 | 1 |
| Send a core member, capture an $O$ to restore it | $E+O\to O$ | 0 | 1 | 1 |
| Send a core member, split to restore it | $E+O\to O$ | 1 | 1 | 0 |

A vanishing core could temporarily imitate consumption. Every
emission with no replacement spends a member. Conversely,
exciting an ordinary site without ever merging decreases $O$
while increasing $E$ by the same amount. Both violate the reset
conditions. Returning the count of a core is weaker than
restoring its geometry and dynamics. A detector of an excitation
and a rule that can propagate it must also be supplied.

### Where is the inward current?

Consider the second row with $J$ launches per unit external
time. Let $P(r)$ be the probability of termination inside
radius $r$, $P(\infty)=1$. Take steady outward routes with no
recrossings for this example. Steady here means stationary
mean inventories with a reservoir outside the measured shells.

- A disturbance can pass to the next ordinary site while
  returning the old one to normal. It then transports **no
  sites** on a hop. An ordinary site is lost where the terminal
  merger occurs. Total inward rate through the sphere is $JP(r)$.
- A physical excited site can travel out and disappear on
  merging. The center must replace $J$ ordinary sites per time.
  The ordinary material current inward is $J$. Excited material
  current outward is $J[1-P(r)]$. Their difference is again
  $JP(r)$.

An exchange of marks changes the two state counts in neighboring
shells, even if neither site crosses. Measure actual crossings.
The choice affects tracer motion in the cloud. Far outside a
finite cloud both examples have the same ordinary inward rate.
A newly split site with only a terminal merger would give
$J[P(r)-1]$ for the net inward rate, zero in the exterior.

Repeated contacts at constant mean number per path length,
unattenuated to infinity, make the expected consumption **per
launch** infinite. A steady supply of such launches requires a
cumulative loss growing at least linearly with distance along
straight rays. A finite age, finite domain, termination or
decreasing contact rate matters. There is no general bound on
a per-launch budget from the two elementary events alone.

### Checks and limits

[Lean](../../verification/Universe/Emitter.lean) proves the finite
signed ledger for every word over the listed events, including
arbitrary boundary transfers, the two reset implications and
the necessity of zero splits for one-merge net consumption on
a closed cycle. Nonnegative inventories, required partners,
transport, cycle feasibility and physical volume are outside
the proof.

[The identity replay](check_emission.py) moves sites on four
cells, or passes marks with all sites fixed. All 48 initial
and 384 reserved closed histories and 64 overlapping histories
passed. There were 6,480 and 80,640 event and region checks
respectively, excluding extra controls. Every nonempty subset
was tested at every event. Recrossings, escape, early core
replacement and both open-cycle controls gave their predicted
balances. No seeds or data files are needed.

~~~sh
python3 experiments/u003/check_emission.py small
python3 experiments/u003/check_emission.py reserve
.venv/bin/python tools/verify.py
~~~

Carry forward the least costly account in the table with a
distributed loss. Pass a disturbance without creating a new
site, then merge locally once. Keep the one-split two-merge
alternative because the original proposal leaves both
interpretations open. [Test motion next](../u004/advection.md).
