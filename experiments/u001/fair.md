# U-001g.04 · Do fair proposals expand old distances?

## Next experiment

The [acceptance bound](bias.md) removes the need for a split-biased
coin to increase site count. The [pilot](README.md) warns that sites
can multiply as old markers approach one another. Test both effects
on the same history. This is a proposed experiment. No results have
been collected yet.

### Three matched runs

Start on one site. At the first arrival at 127 sites mark them all.
Follow the fixed-parent convention, including all 8,001 original
pairs even if some coincide. Use uniform oriented edge selection and
transfer with sharing. At one site a proposed split adds one link
and a proposed merger does nothing. Run these arms.

1. **Fair inverse.** Propose a split or a merger with equal chance.
   On a merger absorb the second endpoint into the first if
   [L-018](inverse.md) permits it. Otherwise do nothing. Never
   resample a rejected proposal.
2. **Fair unrestricted.** Keep the same coin. Accept every
   contraction on a nonempty edge set.
3. **95% reference.** Use the earlier 95% split rate and unrestricted
   contractions. This is the established expanding control.

Use the [standard generator](dynamics.md#reproduction) keyed by
(60, ID, channel) with channels 0, 4 and 8 for event type, oriented
edges and choice of shared neighbor. Each attempt consumes one
uniform integer in 0–99 for type in every arm. Keep channels
separate and pair by ID. Independent IDs 0–63 for development and
64–127 for confirmation. Test both orientations of the unrestricted
merger before using the existing optimized survivor convention.
The restricted acceptance decision must precede any swap.

### Decision and controls

- Use $2^{19}$ attempted events or first arrival at 65,536 sites,
  whichever comes first. Save first arrivals at 127, 4,096,
  16,384 and 65,536. Report the full crossing counts and final
  sizes of nonarrivals. The unrestricted fair arm is a control for
  rejection and may never reach the large targets in this budget.
  On a separate replay at 16,384 attempts compare population across
  all arms without conditioning on reaching a target.
- Check each accepted inverse on small graphs by restoring the split.
  On large ones verify the L-019 count balance for attempted splits,
  accepted mergers and rejections. Check a CPU reference against
  both GPUs for exact distances and ball counts. Preserve the
  [previous dimension criteria](scale.md). Record maximum degree,
  cycle rank, coincident fraction and distance bins.
- Predict at least 95% of fair inverse runs reach the final size in
  each cohort and fewer than 5% of unrestricted fair runs do so.
  Predict that the mean ratio of summed distances relative to 127
  sites exceeds one by three trial standard errors for the inverse
  arm and 95% reference at both larger sizes. Require the same
  margin for the ratio from 16,384 to 65,536 and surviving cycles
  in every such run. Report the dimension outcome separately.

If only population grows, compute signed conditional distance
changes under the new acceptance test to locate the failure. If
expansion survives, repeat at a million sites and retest contact
clocks. A rejected contraction leaves its link present, so the
old one-contact rate need no longer apply. Do not carry L-011,
L-014 or L-017 into this arm without rederiving their assumptions.
