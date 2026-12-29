# U-005a.23 · Can a late observer recover a single bit?

## Protocol before tests

The [rank study](loop_read.md) allowed arbitrary memory
and asked what one source could have compared since the
start. Try a single zero or one on each link and at most
two indicators at each site per probe. Require the answer
to use just local updates. Test whether a late observer
on the same record can still read the bit.

Grow from one by unrestricted distinct changes. After
first reaching 63, watch for the first split of $vx$
with a common neighbor $z$ but sharing a different
neighbor $y$ of $v$ **not** linked to $x$. At the child
$w$, assign a single one to $wx$, zeros elsewhere. The
four-cycle through $v,w,x,z$ should have sum one and all
triangles zero. Compare a control with only zeros. This
places a passive test value on an existing feature. No
additional sign evolves in the graph-only model.

After each change update the sign by the earlier rule.
A new inconsistent triangle on erasure counts as loss,
including for sources that read the value earlier.
Start a zero message on $w$, with handoff to the drawn
survivor as needed. Keep two yes/no flags for which
parities have arrived at each site. Following the
[local rule](loop_read.md), a receipt of both parities
at that record reads the nonzero bit. Run selected and
broadcast probes on identical histories. At 64 times
detection size start a **fresh** pair at the same record
with all flags reset. Never use the earlier probes to
answer the late question.

1. Establish the detection test, consistency update and
   gauge independence. Check against the zero control,
   a second labeling with random vertex flips, a square
   with a known return and an erasure with known loss.
   Test on IDs 3212–3219. Repeat checks on IDs 3220–3251
   after freezing. Graph keys as in U-005a.22. Use key
   `(77, ID)` for the random vertex flips on controls.
2. Reserve IDs 58000–59023 and 59024–60047. Cap detection
   at 512 changes from one, then allow eight times the
   final target in further changes. Require all arrivals.
   Measure after size multiples 4, 16, 64 and 256.
   Denominators include every start. Record losses and
   count them as zero readout. No selection on survival.
3. Require final retention over 75%, early broadcast
   readout over 50% at 256 and an advantage over selected
   at that size. Test whether early broadcast by multiple
   four beats late broadcast by 256, each with one
   quadrupling to communicate. Predict a positive gap,
   and late broadcast readout below 10%. Use three paired
   standard errors of the mean for each difference in
   each cohort. Preserve failures. A size quadrupling is
   a growth interval and need not be equal observer time.

## Local construction

The post-event endpoints $v,x$ have a common neighbor
besides the new site. Call one such neighbor $z$.
The child has exactly three neighbors $v,x,y$. Since
neither $v$ nor $y$ is linked to $x$, no triangle
contains $wx$. Putting one on $wx$ realizes a valid
assignment. It has nonzero sum on $v,w,x,z,v$.
Changing the vertex gauges cannot change this sum.
The test needs only the changed links and a common
neighbor query. Starting it after the 63-site crossing
uses external timing.

Store the one bit per link, subdivide by assigning zero
on the parent link, the old value on the transferred
link and the original parent-to-third value on the
shared link. For an erasure take the two-link sum for
the restored link and check every common neighbor for
a violation. [Transport of old classes](../u002/holes.md)
then guarantees survival of a nonzero observable until
the first inconsistency. No global linear solve is needed.
The loss flag in the analysis is an external diagnostic.

Represent the sets of received parities by two flags.
Shifting by one exchanges the flags and merging routes
takes a union. Use the [same costs](loop_read.md#an-exact-finite-observer-calculation)
on each actual event. The record keeps at least one
arrival including its waiting path. In the zero control
every path agrees. A vertex flip at the beginning or
end toggles every arrival together. Internal flips
cancel. A return of both flags is therefore invariant.
A fresh probe at the later start can only rediscover
a bit also available to the continuing probe. The
continuing probe has at least one arrival at that
start. Extending that same arrival along the two new
routes preserves their difference.

[Controls](loop_bit.cpp) passed from both constructed
squares, then on eight histories in .093 s. The zero
and randomly flipped checks compare at every change.
Registration and timing precede confirmation. The probes
add passive link data, two flags per site per instrument
and a carried source. They have no effects on the graph.

## Results

In confirmation **973 of 1,024 signs survived**. By
broadcast the continuing probe read 969 successfully.
A fresh probe launched from the very same record after
64-fold growth read only four in the next quadrupling.
A launch at creation had read 407 in its first quadrupling.
The old sign was still present in all four late successes.
These are size-matched intervals. The launch sites may
have very different opportunities for contact.

Each group contains 1,024 histories. Columns count the
unchanged source identity, surviving sign, its successful
readout by the early selected and broadcast probes and
the two late probes. Losses remain in every denominator.

| First ID | Multiple | Original | Live | Early E | Early B | Late E | Late B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 58000 | 4 | 938 | 967 | 45 | 403 | — | — |
| 58000 | 16 | 923 | 966 | 264 | 842 | — | — |
| 58000 | 64 | 917 | 966 | 526 | 939 | — | — |
| 58000 | 256 | 915 | 966 | 718 | 961 | 0 | 1 |
| 59024 | 4 | 935 | 976 | 45 | 407 | — | — |
| 59024 | 16 | 920 | 974 | 277 | 826 | — | — |
| 59024 | 64 | 917 | 973 | 535 | 944 | — | — |
| 59024 | 256 | 915 | 973 | 724 | 969 | 0 | 4 |

The paired first-quadrupling differences were 39.26 ± 1.53
and 39.36 ± 1.55 percentage points. The early broadcast
advantages over selected links at 256 were 23.73 ± 1.33
and 23.93 ± 1.33 points. All forecasts passed. Mean
detection size was about 65 in both cohorts with range
62–73 overall. After first reaching 63 a world can shrink.
No trial missed a deadline. This is a test of passive
sign transport, with the bit set by the experiment.

### Reproduction

[Code](loop_bit.cpp) and [analysis](analyze_loop_bit.py)
at `32676e3`. g++-12, Python 3.12.3. Integer histories,
float64 summaries. The 32 withheld checks passed with
random flips and zero labels on every change, and
the smaller instrument gave identical measurements.
Production took .90 and .88 s with 18,929,708 and
18,929,310 changes, 944,790 and 944,975 erasures,
6,089,743 and 6,091,579 redraws. NAS
`experiments/U-005a.23/`. From `experiments/u005` run

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-005a.23
mkdir -p "$w"/{bin,validation}
g++-12 -std=c++17 -Wall -Wextra -O3 -fopenmp -Werror loop_bit.cpp -o "$w/bin/loop_bit"
OMP_NUM_THREADS=4 "$w/bin/loop_bit" 3212 3220 test > "$w/validation/small.csv"
OMP_NUM_THREADS=8 "$w/bin/loop_bit" 3220 3252 test > "$w/validation/held.csv"
OMP_NUM_THREADS=4 "$w/bin/loop_bit" 3220 3252 > "$w/validation/bare.csv"
cmp "$w/validation/held.csv" "$w/validation/bare.csv"
for first in 58000 59024; do
  time OMP_NUM_THREADS=36 "$w/bin/loop_bit" "$first" "$((first+1024))" > "$w/$first.csv"
  python3 analyze_loop_bit.py "$w/$first.csv" "$first" 1024
done
~~~
