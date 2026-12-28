# U-003a.02 · Measure local sources and changing neighborhoods

## Protocol before simulation

Use the [exact balance](balance.md) on graphs grown from a single
site. There is no established matter candidate. This is an instrument
and mechanism check on temporary regions. It cannot measure the
consumption of a material body.

Use the uniform 95% model and only the already tested [redundancy
weight](../u002/feedback.md) as an alternative. Reuse the [same
detection procedure](../u002/support.md) at 8,192 sites. Take the
first matched pair in each graph. Mark role 0 of each triangle,
so one is on a supported edge and the other has the same degree
on an isolated triangle. Retain the two centers even after the
triangles disappear. Track each center through contraction and
retain it on its original parent at a split. No perturbation. This
is a comparison to an ordinary site of similar degree. There is no
literal empty space in this graph.

Stop on first arrival at 32,768 sites. Use 1,024 development graphs
per arm with IDs 8,192–9,215, and 1,024 confirmation graphs with
IDs 9,216–10,239. Keep the graph, detector and probe choices fixed
by the earlier streams. For every event record the following totals
by center and radius 0 through 3.

- Count births at the split parent and half a disappearance at each
  endpoint of a merge. Separate events crossing the old ball boundary.
- Count entries and departures from changed membership independently.
  Recompute the ball around the updated center. Verify the balance in
  half-site units at every update and cumulatively. Reconstruct each
  shell by subtracting neighboring balls. Radius zero is a control
  with one site throughout.
- Keep initial and final ball counts and compare local creation with
  accumulation. Measure the frequency of net loss in the ball count
  despite positive cumulative local creation.

### Predictions and decisions

For births $B$ and assigned merger equivalents $D$ in a pre-event
shell, the [source law](balance.md) predicts a zero mean for
$B-p(B+D)$. Check this residual for each nonoverlapping shell,
arm, center class and cohort. Flag deviations above four standard
errors across independent graphs. Report $B/(B+D)$ from aggregate
counts. Test positive net production via the mean of $B-D$ minus
three standard errors. A sign failure requires investigation.

We expect departures to cancel most local creation at small radii.
Predict that at radius one the **mean** accumulation is below half
the mean local net source for both arms and classes. Require the
mean of $0.5(B-D)-\Delta N$ minus three standard errors to exceed
zero. Show paired supported-minus-isolated differences. These are
finite diagnostics, not velocities. A shell count alone is inadequate
for inferring inward flow. Use independent full recomputation on a
small history to check any incremental optimization before production.

## Reproduction

[The local ledger](shells.cpp) updates a ball when at least one
endpoint lies inside the old outer radius. Otherwise every old
short path stays intact. The new child cannot get inside by projection,
and any route to a merged site must first reach one of its old
endpoints. Skipping that event is exact. A separate validation mode
checks all live-site distances up to the cutoff against an independent
full breadth-first search **after every event**. It passed on eight
histories per arm from 512 through 2,048 sites, IDs 3200–3207.

The raw CSVs store cumulative counts for each ball. Fields ending in
`2` use half-site units. Crossing fields count selected links with one
endpoint on either side of the old boundary, separately for split
and merge events. [Analysis](analyze_shells.py) converts units, checks
the cumulative balances and matched schedules, differences the nested
counts and uses graph-level standard errors. Use GCC 13.3, OpenMP,
Python 3.12.3 and NumPy 2.4.2 on CPU.

~~~bash
set -euo pipefail
mountpoint -q /data
out=/data/universe/experiments/U-003a.02
src=experiments/u003
bin=$(mktemp -d)
mkdir -p "$out"
g++ -std=c++17 -O3 -fopenmp "$src/shells.cpp" -o "$bin/shells"
for arm in uniform weighted; do
    OMP_NUM_THREADS=8 "$bin/shells" 3200 3208 "$arm" check > "$out/check-$arm.csv"
done
for cohort in development confirmation; do
    first=8192
    if [[ "$cohort" = confirmation ]]; then first=9216; fi
    dir="$out/$cohort"
    mkdir -p "$dir"
    for arm in uniform weighted; do
        OMP_NUM_THREADS=26 "$bin/shells" "$first" "$((first+1024))" "$arm" > "$dir/$arm.csv"
    done
    python3 "$src/analyze_shells.py" "$dir" "$first"
done
~~~

## Result

**Boundary changes cancelled most local creation.** Across both arms
and cohorts every event and cumulative balance closed. All shells
had positive mean net production even after subtracting three standard
errors. The largest absolute residual divided by its standard error
was 2.64 in development and 2.19 in confirmation. The predictions
for radius one held in every cell. No local sink was detected.

These are means from the confirmation cohort. Each row covers 1,024
histories from 8,192 to 32,768 sites. Changes and fluxes are in site
equivalents. The last column counts runs with both a positive net
source and a decrease in the ball count, divided by all runs.

| Rule | Center | Radius | Births minus losses | Entries | Departures | Count change | Shrunk despite creation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Uniform | Supported | 1 | 12.82 | 1.08 | 11.10 | 2.80 | 1.56% |
| Uniform | Isolated | 1 | 12.75 | 1.03 | 10.98 | 2.79 | 0.49% |
| Weighted | Supported | 1 | 13.12 | 0.98 | 11.32 | 2.78 | 0.68% |
| Weighted | Isolated | 1 | 13.49 | 1.20 | 11.62 | 3.07 | 0.98% |
| Uniform | Supported | 3 | 88.45 | 11.29 | 75.83 | 23.91 | 14.26% |
| Uniform | Isolated | 3 | 96.50 | 12.17 | 85.02 | 23.64 | 16.50% |
| Weighted | Supported | 3 | 87.91 | 10.36 | 75.37 | 22.90 | 14.06% |
| Weighted | Isolated | 3 | 97.72 | 12.30 | 85.87 | 24.16 | 17.29% |

For radius one in confirmation the mean of half the source minus
the actual count change ranged from 3.58 to 3.78 sites, with standard
errors of 0.095–0.110. At radius zero the ball remained one site.
Individual entries and departures here include changes in distance
to a moving center. They are not evidence of a velocity field.

### An exploratory difference

Under uniform updates, the supported center had 8.91 ± 2.36 fewer
net births within three hops in development and 8.05 ± 2.21 fewer
in confirmation. Yet the paired difference in **count change** in
confirmation was only +0.26 ± 1.38. The weighted source contrasts
were −1.69 ± 2.02 and −9.82 ± 2.10, respectively.

We did not match initial ball size. In the uniform case, supported
centers had 5.53 and 5.41 fewer sites within three hops at the start
in the two cohorts despite equal center degrees. This suggests testing
the integrated exposure to sites and links before attributing any
difference to a change in local dynamics. The radius was selected
after inspection. Use fresh graphs for a prediction.
