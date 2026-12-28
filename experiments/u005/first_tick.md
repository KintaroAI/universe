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
