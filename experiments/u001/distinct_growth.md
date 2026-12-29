# U-001g.15 · Are the duplicate choices visible in expansion?

## Protocol before sampling

Compare [complete choices](balanced_growth.md) to the
[parent-free rule](distinct_moves.md) from the identical
singleton. Draw the previous complete instruction, rejecting
half the copies of each doubled result before it takes effect.
Redraw the entire proposal after a rejection. Keep those
draws outside the count of changes. Both ways of arriving
at an identical outcome have the same acceptance probability.
Thus the discarded parent label, when ambiguous, is a fair
choice conditional on the immediate outcome. No past label
enters a later probability.

At 127 sites mark all live identities. Continue to 4,096,
16,384, 65,536, 262,144 and 1,048,576. Keep two observations.

- Use **only pairs of original identities still present**
  at the measured crossing. Divide their summed distance by
  their summed initial distance. Report the surviving fraction
  too. This avoids guessing a parent. It conditions on survival
  and changes the sample between crossings.
- As an explicit transport convention follow the drawn
  parent on removal, as in the complete control. Use all
  8,001 original pairs including coincidences. Also report
  distances among 256 current sites, independently of marks.
  Keep the [same radius test](scale.md#dimension).

### Checks and budgets

Use complete-choice keys, `(60, ID, 0/4/8)`, an independent
thinning draw `(60, ID, 16)` and the [earlier probe keys](balanced_growth.md).
Use integer rejection sampling and the cap of eight times
the final size in changes. Every graph must arrive with
at least two surviving marks. Keep any failures and withhold
a pass. Compare every duplicate test to grouped transitions
on small states. Require both GPUs to match the CPU on IDs
3060–3061 through 65,536. Compare the complete control with
an earlier validation history before production. Keep these
IDs out of the results.

For production use IDs 17000–17063, then 17064–17127. Use
one observation per graph or paired difference per ID and
report standard errors over IDs. Check each prediction in
both cohorts, counting a miss in either as failure. Keep
the original [95.17% prediction](starts.md) for both arms.

1. Expect the complete control to pass and the distinct arm
   to miss .9517 ± .0005 in realized fraction at the final
   crossing. For a pass require absolute error plus three
   errors of the mean inside the band. For a clear miss
   require absolute error minus three errors outside it.
   Compare the sign to the two conditional split probabilities
   on each *same* final graph, using the exact census.
2. Expect growth by either mark convention, using a final
   ratio above one by three errors. For each arm expect the
   difference in means between conventions to fit within
   5% of its inherited mean, including three errors of the
   within-graph contrast. Test the old inherited multiplier
   1.486 ± .03 for the last quadrupling and keep both
   outcomes. Compare inherited and current distances between
   dynamics using that same 5% test relative to complete.
3. Expect no qualifying three-radius interval and no common
   scale across separations. Test that the inherited ratio
   for adjacent sites exceeds that for sites initially 8–15
   hops apart by more than three errors on graphs with both
   bins. Require both bins in at least 90% of the graphs.
   No threshold here establishes asymptotic behavior.
