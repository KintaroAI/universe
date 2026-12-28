# U-001g.09 · What does balancing the moves change?

## Protocol before growth trials

The [unmarked shape test](balance.md) admits two balanced
probability measures without a fitted rate. Compare both with the
original fair inverse control. Remove the size ceiling, recording
first passages only. The singleton is the same initial condition.
Each arm places its own 127 live markers and retains coincidences.

1. **Inverse.** Reproduce [the original](fair.md). Choose a fair
   proposal and an oriented link. On a split transfer the second
   end and share a uniform other neighbor when possible. Accept
   any exactly invertible merger.
2. **Matched.** Use the same proposals. On a legal contraction
   with more than one possible sharing choice, pick one uniformly
   and require it to match the unique common neighbor. Reject any
   mismatch. Keep every null step in the attempted count. This
   preserves a [transfer tick's](../u005/transfer_clock.md) rate.
3. **Uniform.** From all complete legal moves choose one uniformly.
   This removes the split coin and idle steps. A degree-$k$
   parent has $k\max(1,k-1)$ complete split choices. To sample
   them exactly, draw from all split choices plus all directed
   contractions and repeat on an illegal contraction. Count
   computational redraws separately. One accepted sample is
   one update. On a singleton the only choice is the split.

### Observables

Use 64 fresh IDs 576–639 and 64 confirmation IDs 640–703.
Keep the [channels](fair.md#analysis-choices-and-u-001g05-replication)
(60,ID,0/4/8) and add channel 12 for the matched-neighbor test.
Use the same keys across arms. The uniform arm draws the type
by exact integer weights, then a parent by weight and two
distinct neighbors in order, or a uniform ordered link for
contraction. The random streams no longer specify a common
event schedule. At each first arrival at 127, 4,096, 16,384,
65,536, 262,144 and 1,048,576 use the old marker matrix and 256
uniform current probes, or all sites at 127. Cap at 8,388,608
model steps. Report every incomplete arrival.

- Predict all arrivals and surviving cycles. For each arm and
  cohort require the mean ratio of total old distances relative
  to 127 and the change factor over the preceding quadrupling
  both above one by three standard errors at each of the last
  two crossings. Expect no widening range passing the
  [old dimension screen](scale.md#dimension).
- Test how specific [L-022](fair_scale.md) is. Predict a late
  multiplier within 0.05 of 1.32 for matched and original, with
  absolute mean error plus three trial standard errors. For the
  uniform arm report this test without making the same prediction.
  At the final crossing compare old distance growth for adjacent
  versus 8–15 hop initial bins. Predict a positive difference
  by three paired standard errors wherever both exist.
- For uniform legal moves a nominated contact $uv$ has transfer
  probability $(c_u+c_v)/Z$ per step. For the other two arms it
  is $1/(2m)$ per proposal. Measure the coefficient of variation
  across links, using the population standard deviation. Predict
  a mean above 0.25 by three standard errors under the uniform
  arm at the largest size. Report maxima, split fractions,
  current distances, cycles and coincidences. Include costs of
  sampling and timekeeping in the comparison.
- Check the weighted sampler against direct state counts after
  every event in small graphs. Verify both recovery and the
  sharing choice. Reproduce the original generator on validation
  IDs 3000 and 3001 through 65,536. Check each new output against
  a CPU replay and both GPUs before production. Do not use
  confirmation outcomes to set thresholds.
