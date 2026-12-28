# U-001f.02 · What geometry grows from one site?

## Protocol before growing graphs from one site

Use the [isolated-site convention](beginning.md). Keep both 80% and
95%, transfer with sharing, uniform edge choices, independent event
types and markers fixed at their parents. Measure at **the same sizes**
as [U-001e.01](scale.md). Run five starts per ID and probability.

1. **One** starts from a singleton and permits the isolated split.
2. **Pair** starts connected and permits the same isolated split.
3. **Bare** starts connected with the original absorbing boundary.
   Count collapsed and late arrivals. Show subsequent geometry only
   conditional on arrival. Do not replace failed IDs.
4. **Path** and **tree** start at the prepared size of 127. They
   supply the original elongated and branched controls.

Each small start has 512 attempts to reach 127. Record the time,
returns to one and success. At first arrival compact live IDs in birth
order. Place one marker at every site and measure the exact initial
distance matrix. Use no supplied graph for the three small starts.
At 127, start fresh event, site and probe streams matched across all
starts within a trial. Reset the measurement counter. Keep the original
$4\times 2^{20}$ update budget and five size targets after marking.

Use IDs 256–287 for development and 288–319 for confirmation. Stream
keys for first arrival are (start code, 127, percent, ID, channel).
Codes 3, 4, 5 denote one, pair, bare. Channels 0 and 4 give events
and sites. After marking, use code 6 for all starts, the same channels
and probe channel 8 followed by the target. Use independent CPU search
to verify initial matrices and compare the GPU measurements to the
CPU at small sizes before production.

### Decisions

We predict that one and pair will both produce expanding controls
at 95%, and a negative late gain at 80%. Check their mean gain and
the original growth criteria with three trial standard errors. Compare
the final mean ratios for one and pair. Flag a paired difference over
four standard errors for investigation. A failure to flag a difference
does not establish statistical equivalence. Compare mean distances
between current probes to detect differences hidden by normalization.

Apply the previous dimension and saturation thresholds to each start
separately. We predict no qualifying range of three consecutive radii
at the largest size. Report failed starts and summarize the bare pair
separately. The small first-passage samples here check implementation.
Use the independent, much larger U-001f.01 cohorts for arrival probabilities.
If a growing graph from one site survives, use it for limited tests
of persistent local patterns. Claims about three-dimensional gravity
remain conditional on a suitable geometry.

## Reproduction

Use [the U-001e environment](scale.md#reproduction). With the same
two GPUs and trial assignment, run from the repository root into a new
directory on the NAS. The [driver](run_scale.sh) includes CPU controls.

~~~sh
mountpoint -q /data && bash experiments/u001/run_scale.sh /data/universe/experiments/U-001f.02 origin
~~~

[Graph evolution](origin.cu) records arrival counts even for failures.
It assigns compact marker numbers in live birth order without changing
the link array. A CPU search computes each initial matrix and compares
it to the GPU result. [Analysis](analyze_origin.py) independently
reconstructs adjacency from the unit entries and checks the whole
matrix with the Floyd–Warshall recurrence. It also checks matched
event counts at all targets. There is no predefined reflection center
on the generated graphs.

Validation IDs 3072–3073 gave identical outputs on CPU, RTX 3090
and RTX 4090 through 65,536 sites. One bare start collapsed, as
allowed by the protocol. All 19 successful initial matrices passed.
The [common output code](scale_log.cuh) reproduced the earlier
U-001e control files after extraction.

## Results

**One site can generate the expanding graph with the extra boundary
rule. It does not generate a stable three-dimensional regime.** The
unchanged 95% control expanded on every class of successful start.
The 80% control contracted over the last interval in every class.
This includes graphs that were given no geometry at the start.

The confirmation cohort had 32 runs per row. The first distance
column is the mean over markers placed on arrival at 127 sites. The
ratio compares those same pairs at $2^{20}$ sites to their initial
distances. Gain is the change in ratio since $2^{18}$. Uncertainty
on the ratio is one standard error across **successful graphs**.
The last column samples new pairs at the final size.

| Start | Split | Reached 127 | Initial hops | Final ratio ± SE | Gain | Current probe hops |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| One | 80% | 32 | 4.32 | 0.558 ± 0.019 | −0.164 | 10.47 |
| Pair | 80% | 32 | 4.39 | 0.588 ± 0.019 | −0.119 | 10.58 |
| Bare pair | 80% | 23 | 4.42 | 0.568 ± 0.025 | −0.120 | 10.75 |
| Path | 80% | 32 | 42.67 | 0.889 ± 0.018 | −0.114 | 43.88 |
| Tree | 80% | 32 | 8.35 | 1.340 ± 0.038 | −0.142 | 17.34 |
| One | 95% | 32 | 5.02 | 5.425 ± 0.058 | +1.231 | 40.32 |
| Pair | 95% | 32 | 4.83 | 5.384 ± 0.059 | +1.211 | 39.21 |
| Bare pair | 95% | 30 | 5.02 | 5.467 ± 0.068 | +1.214 | 40.53 |
| Path | 95% | 32 | 42.67 | 5.053 ± 0.053 | +1.120 | 225.34 |
| Tree | 95% | 32 | 8.35 | 7.171 ± 0.069 | +1.642 | 67.08 |

The development cohort gave ratios 0.609 ± 0.023 and 5.510 ± 0.060
for one, and 0.583 ± 0.021 and 5.503 ± 0.063 for the repaired pair.
It lost 10 bare pairs at 80% and two at 95%. Confirmation lost nine
and two. Of 640 attempted trials, 617 reached the marking size and
all 617 reached every subsequent target. Neither cohort flagged
a difference between the repaired starts. Their paired differences
on confirmation were −0.030 ± 0.022 and +0.042 ± 0.088.

### What did the preparation supply?

At 95%, a million-site graph from one site has a mean probe distance
of 40.32 ± 0.53 hops. An initial path produces 225.34 hops under the
same event schedules. Prepared geometry supplied a long axis that
survived a growth factor of more than 8,000 in the site count.
The clear growth of original distances does not require that axis.

Neither cohort yielded even one qualifying radius on **any** start
or size. At 95% on the largest single-origin graph ensemble, the
interior slope medians at radii 2, 4 and 8 were 2.406, 3.260 and
3.984. At radius 4 only 49.5% were within half a unit of three.
At 80%, 13.4% of original pairs had coalesced, compared with 0.23%
at 95%. Both graphs have about one independent cycle per site.
Cycles alone do not distinguish these outcomes.

**Decision.** Use the one-site 95% uniform-edge model as an expanding
graph control for [pattern tracking](../u002/triangles.md). Keep the
isolated split in its assumption list. The model has no established
spatial dimension, physical time, or volume per site. An independent
[walk test](diffusion.md) checks transport on the frozen geometry.
