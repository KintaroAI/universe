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
