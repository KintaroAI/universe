# U-005a.11 · Can a local clock ignore rejected proposals?

## Protocol before measurements

[The inverse rule](../u001/fair.md) permits equal proposal rates
and unequal rates of contact loss. [L-023](../u003/local.md)
bounds an average over fresh neighbors. An observer who keeps
watching the same neighbor might see something different.

### Instrument and prediction

Choose one adjacent pair before each attempt and follow both
through external contractions. Keep the same pair until contact
loss. Record **A** for either kind of loss. Record **K** only
when the link was transferred, observable as a disappearance
while its two marks remain distinct. Record coalescence separately
as **M**. Renew on both kinds of loss. Thus $A=K+M$. The observer
must distinguish loss of adjacency from coincidence. Nobody counts
rejected attempts.

For a nominated link $e$, let $a_e$ be the fraction of its two
legal contraction directions. Under fair inverse proposals,
predict conditional tick rates per attempt

$$
\mathbb E[\Delta K]=1/(2m),\qquad
\mathbb E[\Delta M]=a_e/(2m).
$$

K should give equal **mean** readings over a shared bounded
interval for any two choices of link based on the past. A need
not. Test whether K also permits a short forecast of expansion.
Both its fluctuations and the need to compare records from many
places matter to the physical interpretation.

### Trial design

- Start with [the same inverse process](../u001/fair.md) on fresh
  IDs 448–511 and 512–575. Place all 127 old marks as before.
  At 16,384 sites sample 256 current centers uniformly without
  replacement with key (63,ID,8). Each keeps **three** watches.
  Choose neighbors uniformly, uniformly among those minimizing
  $a_e$, or uniformly among those maximizing $a_e$. Break ties
  with keys (63,ID,9,center index,policy), policies 0,1,2.
  Reassess eligibility only on renewal. Follow the same center
  through contractions in all policies. No selection on future
  behavior or on surviving sites.
- Stop to measure when the mean K of the uniform watches first
  reaches 0.5, 1, 1.5 and 2. Include overshoot. Keep all centers
  including duplicates. Comparison across sites uses an external
  record reader. Stop early at a singleton, $2^{21}$ sites or
  $2^{23}$ total attempts. Count any incomplete history as a
  failure to furnish the instrument. Preserve partial results.
- In each cohort require mean A for high minus low eligibility
  greater than zero by three paired trial standard errors at the
  last reading. Flag K if the analogous difference is more than
  four standard errors from zero. Check K similarly for the top
  versus bottom 64 **initial** degrees on uniform watches, breaking
  ties by sampled index. Compare the mean K with the accumulated
  diagnostic exposure $\sum 1/(2m)$ at the same stop. Record the
  fraction of individual watches that never tick on K.
- For IDs 3004 and 3005 require the same results using CPU and
  both GPUs. On the CPU explicitly check contact membership
  after the first 4,096 attempts following clock placement,
  including rejections. Require the detector to distinguish
  transfer, coalescence and no loss exactly.

### Expansion forecast

The [preexisting measurement](../u001/locations.md#same-state-test)
of $(S-A_U)/D$ was about 0.32 on late graphs. From L-021 the
ratio of the conditional means of $\Delta D/D$ and $\Delta K$
is exactly this coefficient. Holding it constant is a new
approximation. With $D$ the sum of all old distances predict

$$
D/D_0\simeq\exp(0.32\,\bar K).
$$

Here $D_0$ is taken when the clocks start. For each reading in
each cohort require absolute mean relative error of prediction
plus three standard errors below 5%. Use actual ensemble ticks
including overshoot. Also test replacing 0.32 by each graph's
own initial coefficient with no ensemble calibration. For that
second forecast require the same mean test and independently a
median absolute per-history error below 10%. Preserve failures at
each reading. A useful fit cannot by itself establish physical
time, synchronization or a common scale factor.
