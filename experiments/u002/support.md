# U-002a.02 · Does a neighboring triangle protect a pattern?

## Matched comparison

Use the [switching tracker](triangles.md) on graphs grown from one site
with the 95% uniform-edge rule and its isolated-site action. Plant no
patterns. Select triangles already present at a fixed population.

- A **supported** triangle has exactly one edge that also belongs to
  another triangle. That edge can belong to more than two triangles.
- An **isolated** triangle has no shared edge. It may touch other
  triangles at single vertices.
- Pair each supported triangle with a randomly selected isolated
  triangle in the same graph with the **identical three degrees**.
  This matches exact one-event risks, including each corner's
  switching probability. It leaves the surrounding geometry free
  to differ. Require all selected triples to be vertex-disjoint.
  Draw in shuffled order. Never condition selection on future events.

The target pattern is the tracked triangle. Support is a property of
its initial surroundings. Measure lifetime, complete replacement of
the three corner sites and recovery from a local disruption. We are
testing whether the extra neighboring route predicts better survival
after matching the immediate risk. No attraction, preferred behavior
or special lifetime enters the graph rule.

### Feasibility check before outcome measurement

On 64 new unseeded histories (IDs 0–63), enumerate available matches
at 2,048, 8,192 and 32,768 sites. Do not look at later persistence
or recovery. Choose the smallest size giving at least 32 vertex-disjoint
matched pairs in every trial, with a maximum sample of one pair per
256 sites. If none qualifies, report the shortfall and use the
largest feasible sample at the largest size. Do not loosen the degree
or support definition to obtain matches. Fix the subsequent test,
horizons, number of independent histories and thresholds before looking
at outcomes. Keep these feasibility IDs out of the tests.

Use the [standard generator](../u001/dynamics.md#reproduction) with
seed words (20, ID, channel) using 0 for events and 4 for sites.
Channel 10 with the extra size word selects and orders matches.
Use integer rejection sampling throughout.

### Feasibility result and frozen outcome design

[Scouting](scout.cpp) found the requested maximum on every graph.
At 8,192 sites there were on average 1,134 isolated and 2,304
supported triangles. All 64 histories supplied 32 disjoint matches.
So choose 8,192 and 32 pairs per graph. Report any unmatched quota
in later trials, and keep the actual number sampled in the denominator.

Use 1,024 development graphs (IDs 64–1,087) and 1,024 confirmation
graphs (IDs 1,088–2,111). Each graph is an independent sample unit.
Keep rare failures and do not replace trial IDs. [Selection](matches.hpp)
aligns all three degrees, randomizing ties. Roles 0 and 1 lie on the
supported edge. Randomly choose which end is 0. Role 2 is opposite it.

**Unperturbed branch.** Continue the same world with the same rules
until 64 times the detection population. Record survival at 4, 16 and
64 times the population using both fixed and switching trackers.
Complete turnover requires that all three roles have switched at
least once, none of the starting vertex IDs remain in the triple,
and the triangle has been continuously present. Count the first such
event before loss or the last horizon. Record survival **with** turnover
at the last horizon separately. A switch replaces a vertex by a child.
No merger counts as a switch. This is a limited operational definition.
Lineage can persist.

**Perturbed branch.** From a copy of the graph at detection, subdivide
the edge between roles 0 and 2 on each selected triangle without
sharing, adding one vertex per triple. Both arms therefore lose an
edge with **no additional triangle on it**. The initial missing link
has two two-hop routes in both arms, one through corner 1 and one
through the inserted site. Breaking the supported edge instead would
give the supported group an extra immediate repair route by design.
No selected triangles share vertices. This is an external test
intervention. Apply the ordinary dynamics again, measuring recovery
by four times the detection size. Use fixed markers following mergers
for this branch. Require all three marked sites distinct and linked
again at some instant. Count any coalescence before repair as failure.

**Prediction and decision.** We predict that matched initial degrees
will account for most of the apparent protection. To qualify as
a more persistent candidate, support must improve **all three**
outcomes, with paired mean difference exceeding three standard errors
across graphs and the same decision on confirmation IDs.

1. Switching survival through 16 times the detection population.
2. Complete turnover by 64 times that population.
3. Recovery from the matched perturbation by four times that population.

A large number of surviving triangles with no turnover cannot pass
on its own. Keep all negative and partial effects. Record fixed
survival as a diagnostic for the tracker advantage. Randomly swap
the two labels within each matched pair for a negative control using
an independent stream (20, ID, 11). Flag any of the three shuffled
contrasts outside four standard errors. An apparent positive result
would need checks of age, surrounding structure and simultaneous
damage before a causal interpretation.

## Reproduction and checks

From the repository root with GCC 13.3, OpenMP, Python 3.12.3 and
NumPy 2.4.2. CPU runs use integer graph operations and double-precision
statistical analysis. [Tracking](track.cpp) indexes sites that have
ever carried a role. For validation a second tracker checks every
selected triple after every event by querying the actual links, without
skipping untouched sites. IDs 3010–3013 gave identical histories for
the tests and identical saved outcomes with the index on its own.
[Analysis](analyze_tracks.py) checks aligned degrees, nonincreasing
survival, nesting and trial IDs. Output contains one row per selected
triangle and aggregate files with graph-level uncertainty.

~~~bash
set -euo pipefail
mountpoint -q /data
out=/data/universe/experiments/U-002a.02
src=experiments/u002
bin=$(mktemp -d)
mkdir -p "$out"
g++ -std=c++17 -O3 -fopenmp "$src/scout.cpp" -o "$bin/scout"
g++ -std=c++17 -O3 -fopenmp -DCHECK_TRACKS "$src/track.cpp" -o "$bin/reference"
g++ -std=c++17 -O3 -fopenmp "$src/track.cpp" -o "$bin/track"
OMP_NUM_THREADS=12 "$bin/scout" > "$out/scout.csv"
OMP_NUM_THREADS=4 "$bin/reference" 3010 3014 > "$bin/reference.csv"
OMP_NUM_THREADS=4 "$bin/track" 3010 3014 | cmp - "$bin/reference.csv"
export OMP_NUM_THREADS=28
"$bin/track" 64 1088 > "$out/development.csv"
python3 "$src/analyze_tracks.py" "$out/development.csv" 64
"$bin/track" 1088 2112 > "$out/confirmation.csv"
python3 "$src/analyze_tracks.py" "$out/confirmation.csv" 1088
~~~

## Result

**No replicated protection from one shared edge.** Each cohort had
1,024 independent graphs and 32,768 matched pairs. All graphs supplied
32 matches. No shuffled contrast raised a flag. Code was frozen before
confirmation at `73c0e89`. The three primary tests failed in both cohorts.

| Confirmation outcome | Supported | Isolated | Difference ± SE in percentage points |
| --- | ---: | ---: | ---: |
| Switching survival at 16× | 3.388% | 3.311% | +0.076 ± 0.138 |
| Complete turnover by 64× | 0.342% | 0.269% | +0.073 ± 0.045 |
| Recovery by 4× | 3.018% | 3.259% | −0.241 ± 0.134 |

Development differences were −0.043, −0.049 and −0.003 percentage
points respectively. The direction of the turnover contrast changed
on fresh graphs. This test cannot resolve effects arbitrarily close
to zero.

**Turnover can occur.** Across the 131,072 tracked triangles, 398
completed all three switches and shed their starting sites before
loss or the 64× horizon. Only **39** were still present with that
turnover at 64×. A long-lived triangle can also retain an old corner.
In confirmation 337 tracks survived to 64× with switching allowed,
but only 16 of them had completed turnover. Fixed survival at 16×
was about 1% in both groups, versus about 3.3% with switching.

**Limits.** A detected triangle has ancestral continuity by definition.
Initial age and the surrounding graph beyond the three degrees are
unmatched. The perturbation tests recovery of the same three markers,
and simultaneous damage can interact. We have found no evidence here
that this minimal pattern is a self-maintaining object. Keep this
matched test for a change to the local event rate.
