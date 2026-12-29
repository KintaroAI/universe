# U-001e.06 · Does diffusion recover a three-dimensional interval?

## Protocol before trials

[The new inverse graphs](balanced_growth.md) and
[the neutral preparation](ordinary.md) failed the radius
screen. Check the independent [return-probability measurement](diffusion.md)
without changing its criteria. The walk is a probe on a
frozen graph. Its step count is an instrument setting.

Use four arms, original inverse (code 61), matched neighbor
(62), uniform legal from one site (63) and ordinary uniform
from the complete graph on five sites (64). Use existing
history streams and the same cap of eight times final size.
On each graph at 65,536, 262,144 and 1,048,576 use $2^{23}$
lazy walks of 4,096 steps per size with the earlier Philox
key using arm code instead of percent. Use existing
`(7, code, ID, 8, n)` probe keys for 256 current probes.
Use IDs 7400–7431 and 7432–7463. Verify all controls and
CPU reproduction on both cards. Compare validation IDs
3030 and 3031 on both devices before production. Any arrival
failure or CPU discrepancy blocks interpretation.

- Keep the same thresholds for $d_s(t)=-2\log_2(P_{2t}/P_t)$.
  Require three adjacent powers of two starting at $t\ge16$
  with $|d_s-3|+2\,\mathrm{SE}\le .2$, $P_{2t}\ge10/n$ and at
  least 2,000 returns at $2t$. Require the same interval
  in both cohorts and at both largest sizes. Predict failure
  in all four arms. Keep every scale and the radius results.
- At a million predict larger $P_{64}$ for uniform legal
  than for original inverse. The motivation is the previously
  observed larger typical separation and smaller maximum
  degree. Require a difference over three paired graph SE.
  Neither property alone guarantees the sign. Predict the
  neutral and full uniform $P_{64}$ agree to 5%, including
  three paired SE in the absolute difference, relative to
  the full mean. Preserve failures and report mean current
  distances. One positive comparison would be specific to
  this size and walk. No walk controls graph growth.
