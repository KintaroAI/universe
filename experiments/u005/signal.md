# U-005a.06 · Can a local signal catch a receding target?

## Protocol before signal trials

So far, comparison across clocks has required an outside observer.
The graph rule specifies no message. Add a **passive diagnostic**
asking how far one bit could spread if it were copied at interactions.
This adds a memory and transmission rule. The bit cannot affect the
graph. It does not establish a physical signal, a universal speed
or a mechanism for storing information in the unmarked dynamics.

### Selected-edge relay

Start with one marked sender and an unmarked target. On an event,
if either end of the selected edge has the bit, give it to **both**
ends and the new child on a split, or to the survivor on a merger.
All other sites keep their state. Follow the target at its old
parent on a split and through any merger. A merger with a carrier
counts as delivery, so record how often it causes first receipt.
No signal crosses any other link during that update. Use uniform
edge selection. Begin on the transfer-only tree.

Let $d$ be the shortest distance from any carrier to the target.
For $d>0$, predict that the conditional probabilities of a one-hop
increase and decrease per graph event are respectively

$$
p(d-1)/m,\qquad [1+(1-p)(d-1)]/m.
$$

Predict that an initially adjacent target always receives the bit.
Beyond one hop, for $p>1/2$ we expect **nonzero probability of
permanent failure** on a tree even though every waiting step is
local. At pure splitting predict eventual receipt from $d_0=2$
with probability $1-e^{-1}$ and from $d_0=4$ with probability
$1-2.5/e$. At or below half splitting predict certain delivery.
Compare a frozen connected tree, where eventually every target
should receive the bit.

### Checks and decisions

- Independently enumerate every labeled tree of two through five
  sites, every nonempty connected set of carriers and every outside
  target. Compare all actual rewrites to the proposed changes.
  Include both orientations for each subdivision. A counterexample
  invalidates the reduction.
- Derive eventual receipt and the finite probability $F_L(d)$
  of delivery before first reaching separation $L=12$. Check
  $F_L$ independently by rational elimination. Test actual graph
  updates on paths and binary trees of size 15. Use sender 7 and
  the lowest numbered site at distance 1, 2, 3, 4 or 6. Set
  $p=0.50,0.80,0.95,1$. Stop on delivery, at $L$, or after
  1,024 events, whichever occurs first. Preserve unresolved runs.
  Give delivered trials score one and barrier hits zero. Score
  unresolved trials by $F_L(d)$ at cutoff. Require each score mean
  to agree with its initial $F_L$ within five standard errors or
  five counts, whichever is larger. Also report raw lower and upper
  bounds from treating unresolved runs as failures or successes.
  The infinite-time result must come from proof.
- Frozen control on the same starting trees, 64 uniform edge
  selections without graph changes, passing the bit along each
  selected edge. Compare arrival fractions with the binomial
  tail for at least $d_0$ successes with probability $1/14$.
  Require agreement within five binomial standard errors or five
  counts. This control has no geometry change and no barrier.
- Use 16,384 trials per cell in development, IDs 0–16,383, and
  again in confirmation, IDs 16,384–32,767. Use
  [standard generator keys](../u001/dynamics.md#reproduction)
  (54, shape, initial distance, percent, ID, channel), with shape
  0 for path and 1 for tree, channels 0 for events and 4 for sites.
  For the frozen case use percent 0. A finite delivery deficit in
  a graph with loops will need a separate test and proof.

## Tree result and proof

**A signal can fail forever even on a connected tree.** As soon
as splits outnumber contractions in probability, every initial
distance beyond one hop carries a nonzero chance of never receiving
the bit. This conclusion is specific to the relay and update rule.

### The reduction

On a tree the carriers remain connected. Any subdivision or
contraction inside the set keeps it connected. A relay to a new
site attaches it to that set. Before delivery, the target has a
unique path of length $d$ to the set. Exactly one of its links
touches a carrier. Selecting that link transmits one step toward
the target on either kind of event. Any other link of that path
adds one step if subdivided or removes one when contracted. Changes
elsewhere leave the distance alone, even if new sites outside
this path acquire the bit.

Thus among $m$ links the next distance change has probabilities

$$
\Pr(+1)=\frac{p(d-1)}{m},\qquad
\Pr(-1)=\frac{1+q(d-1)}{m},\qquad q=1-p.
$$

Every positive distance eventually changes, since after $t$ updates
the hazard of a change is at least $1/(m_0+t)$ while waiting.
In particular at distance one the only possible change delivers
the bit. The mean distance drift per mean watched-contact tick
before delivery is $(2p-1)(d-1)-1$. Its sign by itself does not
establish the probability of arrival.

### Eventual delivery

For $p>0$ let $F_L(d)$ denote arrival before distance $L>d$.
Boundary values are $F_L(0)=F_L(1)=1$ and $F_L(L)=0$. On
this finite interval a run ends almost surely, since a sequence
of at most $L$ decreases has probability bounded away from zero
when considering only changes. Conditioning on one change makes
successive drops of $F_L$ proportional to

$$
w_0=1,\qquad w_j=\prod_{i=1}^j \frac{1+q i}{p i}.
$$

Indeed, the upward rate times $F_L(d)-F_L(d+1)$ equals the
downward rate times $F_L(d-1)-F_L(d)$. Summing gives

$$
F_L(d)=\frac{\sum_{j=d-1}^{L-2}w_j}{\sum_{j=0}^{L-2}w_j}
\quad(1\le d\le L).
$$

Every successful delivery takes finitely many updates and reaches
a finite maximum separation beforehand. The increasing limit as
$L$ goes to infinity therefore counts exactly the successful runs.
For $p\le 1/2$ the denominator diverges, so the limiting probability
is one. At $p=0$ every change decreases separation.

For $1/2<p<1$, the power series $W(z)=\sum w_j z^j$ satisfies
$(p-qz)W'(z)=(1+q)W(z)$ with $W(0)=1$, by the weight recurrence.
Thus $W(1)=(1-q/p)^{-(1+1/q)}$. At $p=1$ we have $w_j=1/j!$
and $W(1)=e$. The probability of ever receiving the bit is

$$
F(d)=1-\frac{\sum_{j=0}^{d-2}w_j}{W(1)},\qquad d\ge1.
$$

| Split probability | 1 hop | 2 hops | 3 hops | 4 hops | 6 hops |
| --- | ---: | ---: | ---: | ---: | ---: |
| 50% | 1 | 1 | 1 | 1 | 1 |
| 80% | 1 | 0.82202 | 0.55505 | 0.32146 | 0.07813 |
| 95% | 1 | 0.67871 | 0.32360 | 0.11801 | 0.00886 |
| 100% | 1 | 0.63212 | 0.26424 | 0.08030 | 0.00366 |

The numbers are infinite-horizon predictions from the proof. A
frozen tree instead has a fixed chance $1/m$ at every event to
advance the nearest carrier one hop until delivery. It takes
$d_0$ advances and eventually succeeds with probability one.

## Checks and simulation

[Enumeration and rational elimination](check_signal.py) passed
on 145 labeled trees, 5,570 carrier and target configurations,
65,706 rewrites and 534 finite probabilities. Both cohorts of
819,200 [direct graph trials](signal.cpp) passed all 40 evolving
and 10 frozen tests. Largest deviations in the test units were
2.17 and 1.99 for evolving graphs, 1.43 and 1.75 for frozen ones.

The table shows confirmation at four hops. The score includes
unfinished runs at the derived finite-barrier value. The raw
range shows the two extreme ways of completing them. The last
column counts first receipts on a contraction out of all observed
receipts. Frozen trees never contract.

| Start | Splits | Predicted $F_{12}$ | Score ± SE | Raw range | By merger / delivered |
| --- | ---: | ---: | ---: | ---: | ---: |
| Path | 80% | 0.32126 | 0.3190 ± 0.0036 | 0.2968–0.3528 | 988 / 4,863 |
| Path | 95% | 0.11801 | 0.1182 ± 0.0025 | 0.1050–0.1425 | 78 / 1,721 |
| Tree | 95% | 0.11801 | 0.1178 ± 0.0025 | 0.1058–0.1434 | 91 / 1,734 |
| Path | 100% | 0.08030 | 0.0811 ± 0.0021 | 0.0725–0.1028 | 0 / 1,188 |
| Tree | 100% | 0.08030 | 0.0790 ± 0.0021 | 0.0698–0.0999 | 0 / 1,143 |

At four hops the frozen path delivered in 68.16% of runs within
64 samples, against 67.92% predicted. A nominally generous cutoff
in the evolving graph can still miss some arrivals. Even at one
hop, 198 pure-split path trials out of 16,384 had yet to deliver
by 1,024 events, despite the probability-one result.

### Reproduction

CPU, GCC 13.3, OpenMP, 40 workers. Python 3.12.3 and NumPy 2.4.2.
The code, derivation and [scoring](analyze_signal.py) were frozen
at `9df370a` before confirmation. The bit is implemented separately
in [relay.hpp](relay.hpp). Output under `experiments/U-005a.06/`.

~~~bash
set -euo pipefail
mountpoint -q /data
src=experiments/u005
out=/data/universe/experiments/U-005a.06
bin=$(mktemp -d)
mkdir -p "$out"
python3 "$src/check_signal.py" | tee "$out/check.txt"
g++ -std=c++17 -O3 -fopenmp "$src/signal.cpp" -o "$bin/signal"
export OMP_NUM_THREADS=40
"$bin/signal" 0 > "$out/development.csv"
"$bin/signal" 16384 > "$out/confirmation.csv"
python3 "$src/analyze_signal.py" "$out/development.csv" 0
python3 "$src/analyze_signal.py" "$out/confirmation.csv" 16384
~~~
