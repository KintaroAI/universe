# U-005a.02 · How much expansion does a single observer see?

The [contact experiment](contact.md#results) used an average over 256
observers. A single local observer might have to wait far longer.
Seek an exact answer first on the simplest expanding control.

## Prediction before verification

Use transfer **without sharing**, uniform edge contraction and a
finite tree. Mark a pair at distance $d_0>0$. Watch $k\ge1$ distinct
contacts, all on edges outside the marked path. Follow all marks
through contractions. Stop at the **first** disappearance of any
watched contact. Measure the probe distance $D$ at that instant.
One observer is the case $k=1$. No retuning or clock reset occurs.

Let $\alpha=2p-1\ge0$. We predict that immediately before any event

$$
\mathbb E[\Delta d\mid G]=\alpha d\,\mathbb E[\Delta A\mid G],
$$

where $A$ is one watched contact counter. This relates two conditional
means. It does not condition on a tick actually occurring.

More strongly, we predict a dependence on **which stopping rule the
observer uses**. At the first of $k$ ticks we expect

$$
\mathbb E[D]=\frac{k d_0}{k-\alpha}\quad(k>\alpha),\qquad
\mathbb E[D^r]<\infty\ \Longleftrightarrow\ k>r\alpha
$$

for positive integers $r$. Thus a single contact at 95% splitting
should give a finite mean of $10d_0$ with infinite variance. At
100% splitting its mean should diverge. The formulas require the
tree and off-path contacts. They are not predictions for the
transfer-with-sharing graphs used in U-005a.01.

### Falsification and controls

1. Test the predictions on actual graph rewrites with a finite cutoff.
   Use a path and binary tree on 15 vertices. Mark pairs (0,4) and
   (3,5) respectively, both separated by four edges. Watch the edges
   from sites 9 through $8+k$ to their original parents, with $k=1,4$.
   Use $p=0.60,0.80,0.95,1$. Stop on first tick or after 256 updates.
   Keep all unfinished trajectories. Compare the mean of the
   following **bounded-horizon** score to four, within five standard
   errors for each cell. For an unfinished run use its current
   distance. For a finished run use $(1-\alpha/k)D$.
2. Compare the exact finite-horizon probability of no tick in pure
   splitting with simulation. Test the stronger claim about moments
   by proof and check its finite barrier version with exact rational
   arithmetic on the reduced chain. Simulations at finite cutoff
   cannot establish divergence.
3. Use 16,384 independent trials per cell in development and again
   in confirmation. Use keys (51, shape, percent, k, ID, channel),
   channels 0 and 4 from the [standard generator](../u001/dynamics.md#reproduction).
   IDs 0–16,383 and 16,384–32,767. Require observed unfinished counts
   in the pure-split controls within five binomial standard deviations
   or five counts, whichever is larger. Preserve any failed check.
   Use no clock-reading data from U-005a.01 to fit this control.

## Proof for arbitrary finite trees

### Two rates and the first tick

While there is an edge, [L-002 and L-011](../../LAWS.md) give
$\mathbb E[\Delta d\mid G]=\alpha d/m$ and
$\mathbb E[\Delta A\mid G]=1/m$. The ratio is exactly proportional
to separation. It is crucial to specify the averaging. **At** a tick
of an off-path contact the probe distance does not change at all.
The growth is accumulated while the observer waits.

Subdividing or contracting another tree link preserves every
unselected link as a distinct contact. A watched link that was
outside the path stays outside it until selected. One way to see
this is to remove the watched link. The two probe markers were
on the same side and remain on the same side through every other
operation. A tree has only one path between the markers.

Given that no tick has yet occurred, one of $m$ edges is selected.
The $k$ watched links stop the process. The $d$ path links cause
a change of $+1$ or $-1$. All other links preserve $d$ and the
contact set. A tick occurs almost surely because at step $t$ there
are at most $m_0+t$ edges. The conditional hazard is at least
$k/(m_0+t)$ and the sum of these lower bounds diverges.

Thus we can skip events that affect neither observable. At the next
relevant event the three probabilities, in order of tick, increase
and decrease, are

$$
\frac{k}{k+d},\qquad\frac{pd}{k+d},\qquad\frac{(1-p)d}{k+d}.
$$

At $d=0$ the final distance is zero. The rest of the tree has
dropped out of the law. Only its being a tree was needed.

### Why a finite mean can have infinite variance

Let $\tau$ count the event at which the first tick occurs. After
$t$ updates define the unfinished and completed contributions

$$
L_r(t)=\mathbb E[d_t^r\,\mathbf1_{\tau>t}],\qquad
H_r(t)=\mathbb E[D^r\,\mathbf1_{\tau\le t}].
$$

At an unfinished state, the next contribution to $H_r$ has
conditional mean $k d^r/m$. The same amount leaves $L_r$. Path
events also change $L_r$ by the conditional mean

$$
\frac{1}{m}\left[r\alpha d^r+
\sum_{j=2}^r {r\choose j}\eta_j d^{r+1-j}\right],\qquad
\eta_j=\begin{cases}1&j\text{ even}\\\alpha&j\text{ odd.}\end{cases}
$$

This is the binomial expansion of the two possible distance changes
weighted by their probabilities. Summing, with no unbounded stopping
assumption, gives an exact finite-time identity

$$
k L_r(t)+(k-r\alpha)H_r(t)=k d_0^r+
\sum_{j=2}^r {r\choose j}\eta_j H_{r+1-j}(t).
$$

- If $k\le r\alpha$, then $L_r(t)\ge d_0^r$. Each next increment
  of $H_r$ is at least $k d_0^r/(m_0+t)$ in expectation, so the
  terminal moment diverges.
- If $k>r\alpha$, all the lower moments on the right are bounded
  by induction, starting from an empty sum at $r=1$. Therefore
  $H_r$ is bounded and increases to a finite limit. The identity
  implies $L_r$ has a limit too. A positive limit would again force
  a divergent sum for $H_r$, so the limit must be zero.

This proves the threshold. In particular,

$$
\mathbb E[D]=\frac{k d_0}{k-\alpha},\qquad
\mathbb E[D^2]=\frac{k d_0^2+\mathbb E[D]}{k-2\alpha}
$$

when the respective denominators are positive. For $k=1$ the variance
diverges from $p=3/4$ up to $p<1$. At $p=1$ even the mean diverges.
Indeed for a single clock with pure splitting,

$$
\Pr(D\ge L)=\prod_{d=d_0}^{L-1}\frac{d}{d+1}=\frac{d_0}{L}.
$$

The first tick is finite with probability one. Rare waits can still
dominate averages. Increasing $k$ stops at the earliest of several
ticks, a different measurement from averaging several readings.

### Exact finite barriers

As an independent check, stop also when separation first reaches
$L>d_0$. A barrier hit contributes $L^r$ to the unfinished moment,
so the identity holds with $L_r=L^r\Pr(\text{barrier first})$ and
$H_r$ counting only ticks before that barrier. Bounded separation
makes this limit legitimate. [Rational elimination](check_first_tick.py)
solves the three-outcome chain's finite system directly for the barrier
probability and six completed moments. Its results agreed in all 288
cases across six barriers, four rates and two contact counts.

For example, take $d_0=4$, $p=0.95$ and one clock. Only 1.00026%
of paths reach 256 before the first tick. Yet the contribution to
the mean from ticks before reaching that barrier is only **14.393
of 40**. The remaining histories account for about 64% of the mean.

## Full graph results

All 16 cells in each cohort passed the finite-time score and pure
split checks. The largest absolute standardized score residuals
were 2.04 and 2.24. Pure-split unfinished counts differed from the
prediction by at most 1.38 and 0.24 standard errors respectively.
For pure splits the graph has $14+t$ edges after $t$ updates, so
the no-tick probability through 256 updates is
$\prod_{t=0}^{255}(1-k/(14+t))$.

At 95% in confirmation the effect of discarding slow observers
was substantial. The third column conditions on seeing a tick
within the budget. The last gives the exact mean without a cutoff.

| Start | Contacts | Completed-only mean | Unfinished / 16,384 | Score ± SE | Unbounded mean |
| --- | ---: | ---: | ---: | ---: | ---: |
| Path | 1 | 11.57 | 607 | 3.849 ± 0.117 | 40 |
| Tree | 1 | 11.26 | 629 | 3.930 ± 0.119 | 40 |
| Path | 4 | 5.16 | 0 | 4.001 ± 0.013 | 5.161 |
| Tree | 4 | 5.14 | 0 | 3.983 ± 0.013 | 5.161 |

The finite runs test identities at the cutoff. The proof establishes
the divergent moments. No observation here permits assigning an
infinite variance to the model with loops.

### Reproduction

[Full graph code](first_tick.cpp) with GCC 13.3 and OpenMP on CPU.
[Trial analysis](analyze_first_tick.py) uses Python 3.12.3 and NumPy
2.4.2. Exact elimination uses the standard library. Code frozen at
`d668e92` before confirmation. Raw outputs are stored by cohort.

~~~bash
set -euo pipefail
mountpoint -q /data
src=experiments/u005
out=/data/universe/experiments/U-005a.02
bin=$(mktemp -d)
mkdir -p "$out"
python3 "$src/check_first_tick.py" | tee "$out/rational.txt"
g++ -std=c++17 -O3 -fopenmp "$src/first_tick.cpp" -o "$bin/first_tick"
export OMP_NUM_THREADS=28
"$bin/first_tick" 0 > "$out/development.csv"
"$bin/first_tick" 16384 > "$out/confirmation.csv"
python3 "$src/analyze_first_tick.py" "$out/development.csv" 0
python3 "$src/analyze_first_tick.py" "$out/confirmation.csv" 16384
~~~
