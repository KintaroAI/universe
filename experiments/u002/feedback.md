# U-002b.01 · Does slowing changes on redundant links stabilize a pattern?

## Protocol before feedback runs

[Uniform sampling](support.md#result) gave no reliable protection to a
triangle sharing one edge with other triangles. Change just **one**
assumption. A direct link with $c_e$ common neighbors has one direct
and $c_e$ two-hop routes between its endpoints. Give the link selection
weight $w_e=1/(1+c_e)$, the same for splits and mergers. This tests
a local slowing mechanism. It is an added rule. It has no fitted
coefficient, supplied coordinates or knowledge of the detector.

Draw the event type with the original 95% split probability. Propose
a uniform edge. Accept it if a uniform integer from 0 through $c_e$
is zero. Otherwise repeat the edge draw **without** resampling the
event type. Orient accepted splits uniformly. The resulting edge
probability is $w_e/Z$ where $Z=\sum_f w_f$. A rejected proposal
changes no graph or measurement counter. Keeping event types fixed
preserves the population process.

### Exact prediction

Write $e=ij$ for an edge in a tracked triangle. Its two orientations
can switch a corner with conditional probabilities $1/(k_i-1)$ and
$1/(k_j-1)$ on a split. Thus, for a fixed triangle and for a switching
triangle respectively, the next-event loss probabilities are

$$
\sum_{e\in T}\frac{w_e}{Z}, \qquad
\sum_{ij\in T}\frac{w_{ij}}{Z}
\left[1-\frac{p}{2}\left(\frac{1}{k_i-1}+\frac{1}{k_j-1}\right)\right].
$$

For degree-matched triangles in the same graph all the bracketed
terms agree. Each isolated edge has weight 1/2. One supported edge
has weight at most 1/3. The instantaneous advantage is **put in**
by the new rate and cannot count as evidence of self-maintenance.

### Test and ablation

Run from one site with the new rule before and after detection.
Remove the weight for a matched, independently repeated uniform arm.
Use the [same detectors, damage and three decision thresholds](support.md)
at 8,192 sites, 32 pairs per graph, 1,024 graph histories per arm
per cohort. Use IDs 4,096–5,119 and 5,120–6,143. Pair event types by
ID, so the population paths are identical. The accepted sites and
eventual matched triangles can differ. Keep matching within worlds.
If fewer matches are available record the shortfall. Treat a lack of
any matches as a failed feasibility test.

We predict improved switching survival at 16× for initially supported
versus isolated triangles under weighting. We do **not** predict that
all three tests will pass. A pattern advantage attributable to the
new rule needs all three outcomes to improve within the weighted arm
and each supported-minus-isolated difference to exceed its uniform
counterpart by three paired standard errors in both cohorts. Report
the two comparisons separately. Preserve null and negative effects.
Check one-step weighted choices by sampling on a graph with several
common-neighbor counts, including zero. Compare with exact probabilities
before production. Also repeat the independent tracking check under
the changed dynamics. A failure would bound what can be achieved just
by suppressing updates. It would leave other structures and feedback
rules open.

## Verification and reproduction

The [sampler check](check_sampler.cpp) takes one million split and
one million merge samples on identical copies of a 14-site graph with
19 links, including links with zero, one and two common neighbors.
The largest deviations from the exact weighted probabilities were
2.68 and 2.11 binomial standard errors, respectively. Both were below
the check's five-standard-error limit. The graph tests replayed 32,792
events including both earlier samplers under sanitizers. Weighted
tracking agreed with direct inspection of the actual edges at every
event in validation IDs 3010–3013. Uniform outcomes on those IDs
also reproduced the earlier code exactly.

Use the [U-002a.02 setup](support.md#reproduction-and-checks) and
run from the repository root. Graphs use exactly the same streams
as the earlier test with fresh IDs. The code does not change the
probability of a split after rejecting a link. The [analysis](analyze_feedback.py)
estimates changes in contrasts paired by trial ID.

~~~bash
set -euo pipefail
mountpoint -q /data
out=/data/universe/experiments/U-002b.01
src=experiments/u002
bin=$(mktemp -d)
g++ -std=c++17 -O3 "$src/check_sampler.cpp" -o "$bin/sampler"
"$bin/sampler"
g++ -std=c++17 -O3 -fopenmp "$src/track.cpp" -o "$bin/track"
g++ -std=c++17 -O3 -fopenmp -DCHECK_TRACKS "$src/track.cpp" -o "$bin/check"
OMP_NUM_THREADS=4 "$bin/check" 3010 3014 weighted > "$bin/check.csv"
OMP_NUM_THREADS=4 "$bin/track" 3010 3014 weighted | cmp - "$bin/check.csv"
export OMP_NUM_THREADS=28
for cohort in development confirmation; do
    first=4096
    if [[ "$cohort" = confirmation ]]; then first=5120; fi
    dir="$out/$cohort"
    mkdir -p "$dir"
    "$bin/track" "$first" "$((first+1024))" > "$dir/uniform.csv"
    "$bin/track" "$first" "$((first+1024))" weighted > "$dir/weighted.csv"
    python3 "$src/analyze_feedback.py" "$dir" "$first"
done
~~~

## Result

**Longer survival replicated. A joint advantage in turnover and
repair did not.** Every arm in both cohorts supplied 32 pairs in
each of 1,024 graphs. No shuffled control triggered a flag. Code
was frozen at `e8fc386` before confirmation. The change in the last
column compares the within-graph contrast to the corresponding
uniform contrast, paired by growth schedule. Units are percentage
points, and uncertainties are one graph-level standard error.

| Outcome | Cohort | Weighted supported | Weighted isolated | Difference ± SE | Change from uniform ± SE |
| --- | --- | ---: | ---: | ---: | ---: |
| Survival at 16× | Development | 10.089% | 8.771% | +1.318 ± 0.226 | +1.416 ± 0.266 |
| Survival at 16× | Confirmation | 10.101% | 8.814% | +1.288 ± 0.222 | +1.251 ± 0.269 |
| Turnover by 64× | Development | 0.229% | 0.247% | −0.018 ± 0.037 | −0.067 ± 0.057 |
| Turnover by 64× | Confirmation | 0.192% | 0.165% | +0.027 ± 0.033 | +0.110 ± 0.056 |
| Repair by 4× | Development | 3.742% | 3.497% | +0.244 ± 0.145 | +0.107 ± 0.197 |
| Repair by 4× | Confirmation | 3.961% | 3.360% | +0.601 ± 0.147 | +0.665 ± 0.197 |

The repair contrast cleared both thresholds in confirmation alone.
Turnover did not clear either threshold in either cohort. The
uniform arm again passed none of the three tests. The weighted
arm also increased **fixed** 16× survival. For example, in
confirmation 4.477% of supported triangles survived without a
switch, compared with 3.793% of isolated ones. Reducing the chance
of a link being touched can preserve its old constituents. That
does not explain how a pattern would renew itself.

**Decision.** Keep the uniform graph as the simpler reference.
Retain the feedback law as a positive control for lifetime only.
With no verified persistent object, test the [local site balance](../u003/balance.md)
before deciding what can be said about consumption.
