# U-002a.04 · Does a neighboring triangle help under inverse moves?

## Design before scouting

Repeat [the earlier unplanted comparison](support.md) with the
original, matched and uniform [inverse rules](../u001/balanced_growth.md).
The [replacement bound](inverse_turnover.md) constrains absolute
rates but leaves a comparison between environments open.

Measure lifetime, turnover and repair using the same definitions.
A supported triangle has exactly one edge also lying on another
triangle. An isolated control has none. Match all three degrees
within each graph. Add one restriction before sampling. Both
ends of the supported edge must have degree **at least four**.
Neither can then be erased along that edge in either group.
Every other edge has just one common neighbor in both groups.
Thus all directed internal merger eligibilities, survival hazards
and individual switch probabilities agree before the first move,
including matched-neighbor weights. Check them on every pair.
No labels or preferences affect unperturbed events.

### Feasibility

On IDs 896–959 from the same graph streams count matches at
8,192 sites in all three arms. Require 32 disjoint pairs per
graph for the original sample size per world. If fewer occur
retain the achieved sample with no relaxation. Use
`(66, ID, 10, 8192)` for selection. Exclude scouts from outcomes.
Freeze the trial allocation after checking feasibility and
CPU costs on separate validation histories.

### Prediction

Expect no repeatable advantage across all three outcomes.
Use the earlier strict criterion. Only a positive supported
minus isolated difference exceeding three graph standard
errors in each of the following tests, in both cohorts for a
given sampler, qualifies that structure for further study.

1. Switching survival through $16\times$ the detection size.
2. Full turnover before loss by $64\times$ detection size.
3. Repair by $4\times$ detection size after subdividing each
   selected edge from role 0 to 2, as in the earlier experiment.
   Require all three roles remain distinct.

Also measure the fraction still alive with complete turnover
at $64\times$. Stop instruments at first passage to the target
size. Keep tracks on all intervening smaller graphs. Apply
a cap of eight times the final size from initialization. Report
any failure to arrive and withhold a pass. Randomly swap labels
within each matched pair with stream `(66, ID, 11)`, and flag
any absolute primary sham difference beyond four standard
errors. Use one paired mean per graph. Effects may be specific
to this selection, marker policy and simultaneous damage.
