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
