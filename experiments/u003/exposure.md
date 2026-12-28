# U-003a.03 · Why do matched centers see different numbers of births?

## Frozen prediction after the exploratory comparison

At radius three the [previous test](shells.md#an-exploratory-difference)
showed a difference in local production even though all links were
equally likely to update. Test only the original **uniform** sampler.
Retain the same start, degree match, detection, 95% split rate and
population horizons. Use **4,096** new histories per cohort, IDs
12,288–16,383 and 16,384–20,479. Reserve the latter for confirmation.

Compute the predictable exposure from the graph **before each draw**.
At a ball $A$ with $m$ edges in the entire graph, the fraction of
incident edge ends in the ball is

$$
u(A)=\frac{1}{2m}\sum_{i\in A} k_i.
$$

Sum $u$ over the observed interval, including events elsewhere, to
obtain $U$. Each term is the conditional mean of the expected local
activity for either event type. By [L-010](balance.md) the predicted
compensator for the signed local source is $0.90 U$. For a random
stopping time with finite expected duration the centered residual
still has zero mean. This follows by summing conditional expectations
multiplied by the pre-event indicator that the experiment is still
running. At 95% the population walk has a positive drift and a finite
mean time to a fixed upper level.

For radius three, require fewer initial sites, lower integrated
exposure and lower net production at the supported center than at
its matched control, each with a paired difference more than three
standard errors below zero in both cohorts. Flag any paired mean
residual $S-0.90 U$ further than four standard errors from zero.
Also report the residual standard error. Passing cannot prove
equivalence or explain which aspect of the starting neighborhood
changed exposure. Check cumulative exposures against a full
recomputation at every step on the small histories before production.
No fitted coefficient, new dynamics or further radius selection.

## Reproduction

[The exposure calculation](exposure.cpp) sums the pre-event fractions
in double precision, using the same integer graph engine and seeds
as [U-003a.02](shells.md). It also retains a fourth layer around the
radius-three ball. An event just outside the boundary can change
the degree of a vertex inside. Skipping it would bias exposure.
The smaller verification histories compared the pre-event degree sum
and radius-three count to a full search before every draw. They all
agreed. The extracted [ball search](ball.hpp) also gave identical
earlier ledger outputs on the small uniform controls.

Run on CPU with GCC 13.3, Python 3.12.3 and NumPy 2.4.2. The
[report](analyze_exposure.py) subtracts the two regions within each
graph before computing standard errors.

~~~bash
set -euo pipefail
mountpoint -q /data
out=/data/universe/experiments/U-003a.03
src=experiments/u003
bin=$(mktemp -d)
mkdir -p "$out"
g++ -std=c++17 -O3 -fopenmp "$src/exposure.cpp" -o "$bin/exposure"
OMP_NUM_THREADS=8 "$bin/exposure" 3200 3208 check > "$out/check.csv"
export OMP_NUM_THREADS=28
"$bin/exposure" 12288 16384 > "$out/development.csv"
python3 "$src/analyze_exposure.py" "$out/development.csv" 12288
"$bin/exposure" 16384 20480 > "$out/confirmation.csv"
python3 "$src/analyze_exposure.py" "$out/confirmation.csv" 16384
~~~

## Result

**The difference replicated and the pre-event prediction accounted
for it within measurement error.** On fresh graphs supported centers
had fewer initial sites, less exposure and less net creation within
three hops. The predicted difference was $0.90(-10.2205)=-9.1985$
in confirmation. The measured difference was −9.1246.

| Quantity | Supported | Isolated | Paired difference ± SE |
| --- | ---: | ---: | ---: |
| Initial ball count | 45.69 | 50.61 | −4.92 ± 0.58 |
| Exposure | 99.85 | 110.07 | −10.22 ± 1.32 |
| Local net source | 89.96 | 99.09 | −9.12 ± 1.21 |
| Residual | 0.100 | 0.026 | +0.074 ± 0.226 |

The development differences in the same order were −5.03 ± 0.59,
−10.14 ± 1.33, −8.99 ± 1.22 and +0.133 ± 0.226. All directional
thresholds passed. Neither residual was flagged. The analysis was
frozen before confirmation at `47515fc`.

Matching the degree of one center leaves different numbers of
nearby sites and incident links available for interaction. That
alone makes raw event counts poor evidence of a change in a local
law. No independent propensity to consume was needed to predict
the aggregate difference. These are growing regions around transient
patterns. The data cannot identify a gravitational source.
