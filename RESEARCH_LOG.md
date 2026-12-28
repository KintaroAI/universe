# Research log

Each entry records a decision, including failures and inconclusive runs.
Entries below are in chronological order. Append corrections with a link to
the original entry so a later reader can reconstruct what changed.

## Entry format

Use one ID per attempt, for example `U-001c.01`. A rerun with a new rule,
fit window or decision threshold gets a new ID. A faithful reproduction
can cite the original protocol. Link longer data and calculations from
the experiment directory.

~~~text
## YYYY-MM-DD · ID · Short question
Outcome — supported / ruled out / inconclusive / invalid / unexpected
Prediction and test — prior protocol, assumptions changed, control, failure criterion
Reproduce — code revision or stable path, command, environment, parameters and seeds
Evidence — effect and uncertainty or counterexample, artifacts, failed cases
Interpretation — scope, competing explanations, effect on any registered law
Decision — advance, revise, repeat or retire, and the next discriminating test
~~~

## 2026-12-28 · U-001a.01 · Does node growth imply expansion?

**Mixed outcome.** The pilot ruled out node growth as a sufficient condition
for increasing old distances. It supported the predicted distance changes
under two specific tree rules. This entry reconstructs the pilot from
commit `1e7ff1a`. The .01 identifier was assigned afterward.

**Reproduce.** Run `python3 experiments/u001/geometry.py` with Python 3.12.3.
The [pilot](experiments/u001/README.md) specifies the 63-node tree, all
1,953 original marker pairs, 60 events, split probabilities 0.5, 0.6 and
1, and 1,024 paired schedules per probability. Trial $i$ has event seed
$2i$ and site seed $2i+1$ for $0\leq i<1024$.

**Evidence.** At $p=0.6$ both rules produced 75.104 nodes on average.
Mean final-to-initial distance ratios were $0.7007\pm0.0027$ for adding
a leaf and $1.1934\pm0.0062$ for inserting on a link. Errors are standard
errors across trials. The conditional predictions averaged over schedules
were 0.7012 and 1.1952. With only splits, leaf attachment left all old
distances unchanged. A repeat on the same machine reproduced all six
[reported rows](experiments/u001/README.md#results) at displayed precision.

**Decision.** Keep both rules as controls. Both preserve trees, and
neither establishes three-dimensional geometry. Check whether the proposed
addition of loops is sufficient to separate old markers.
