# U-005a.08 · Can a sender measure distance with an echo?

## Protocol before trials

Return to [a graph grown from one site](../u001/origin.md). Use
transfer with sharing at 95% and 80%. At 127 sites draw a uniform
sender, then draw one uniform target in each occupied shell of
initial radius 1, 2, 4 and 6. Report missing shells explicitly.
The sender chooses a uniform neighbor and starts a renewing
[contact clock](contact.md). The graph then continues unchanged.

Send one [diagnostic bit](relay.md) from the sender. At a target's
first receipt, start a separate reply bit **only at the target**.
Its earliest transmission is on the next event. Target and sender
marks follow the usual convention. Once a reply has reached the
sender, stop timing that exchange. Count the tick on the receipt
event. If sender and target coincide before or on return, log that
as coalescence, separate from an echo between distinct sites.
A merger with another carrier can convey a reply. Log this route
too. Keep all incomplete exchanges through $H=3$ as in U-005a.07.
Stop early only if all present targets have resolved. Treat a
$2^{19}$ event cap with open exchanges as an incomplete run.

### Tests

1. On a frozen path of 15 sites, take sender 0 and receivers at
   1, 2, 4 and 6. Transfer a bit on each uniformly sampled link,
   without changing the graph. Count activations of the sender's
   sole link, as an instrument calibration. Each directed advance
   has mean waiting time 14 samples. Thus a round trip from $d$
   takes $28d$ samples on average and the sender counts $2d$
   activations, **including** the returning event. Check both
   means within five standard errors. Use a 4,096-sample safety
   cap and count incomplete cases. This frozen activation clock
   is only an analogue of contact loss.
2. For the evolving graphs report eligible, received, merged,
   distinct echo and unresolved counts, including zero-tick echoes.
   At 95% predict that one-way reception exceeds the tree value
   0.11801 at four hops but **fewer than half** of four-hop
   senders get a distinct reply by $H=3$. Require each contrast
   to exceed three graph standard errors in both cohorts.
3. As a deliberately simple candidate ruler test half the mean
   sender ticks among distinct completed echoes against initial
   hops. Require at least 90% distinct completion, at least 128
   distinct echoes, and fractional error plus three standard
   errors below 20% at every tested radius in both cohorts.
   Predict failure. Report unobserved and coalesced trials
   separately, with no extrapolation to uncapped travel times.
   The population of completed replies can be biased toward
   short waits. An incomplete comparison cannot refute every
   possible echo clock.

Use 8,192 independent graphs per rate per cohort with IDs 0–8,191
and 8,192–16,383. Use [standard keys](../u001/dynamics.md#reproduction)
(56, percent, ID, channel) with channels 0, 4, 8 and 9 for event,
site, target and clock draws. Frozen percent 0 uses channel 4.
Targets within a graph are correlated. Compute errors across
graphs at a given distance. Check all first receipt and reply
events against a second propagation implementation on small runs.

## Results

**Four-hop messages arrived often, but most replies did not make
it back in the observation window.** At 95% the one-way fraction
was $0.6371\pm0.0053$ in development and $0.6310\pm0.0053$ in
confirmation. Only $0.0237\pm0.0017$ and $0.0253\pm0.0017$,
respectively, gave a distinct reply by exposure three. Both
directional tests passed. No event limit was hit.

### Confirmation counts

The first fraction is the eligible count out of 8,192 graphs.
Arrivals include those that subsequently return or coalesce.
Coalesced, distinct and open partition the eligible cases. The
parentheses after distinct give the subset returned through a
merger with a third party. Zero counts completed distinct replies
for which the sender saw no clock tick.

| Split | Hops | Eligible | Arrivals | Coalesced | Distinct (via merge) | Open | Zero | Half mean ticks ± SE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 80% | 1 | 8,192 | 8,182 | 1,558 | 6,350 (900) | 284 | 1,456 | 0.718 ± 0.008 |
| 80% | 2 | 8,192 | 8,088 | 436 | 6,099 (1,041) | 1,657 | 901 | 0.975 ± 0.009 |
| 80% | 4 | 8,192 | 7,565 | 55 | 3,135 (562) | 5,002 | 256 | 1.240 ± 0.014 |
| 80% | 6 | 7,735 | 6,038 | 12 | 1,001 (189) | 6,722 | 61 | 1.331 ± 0.026 |
| 95% | 1 | 8,192 | 8,172 | 363 | 7,344 (260) | 485 | 1,622 | 0.746 ± 0.007 |
| 95% | 2 | 8,192 | 7,808 | 27 | 3,879 (177) | 4,286 | 458 | 1.038 ± 0.012 |
| 95% | 4 | 8,192 | 5,169 | 0 | 207 (11) | 7,985 | 26 | 1.181 ± 0.059 |
| 95% | 6 | 8,162 | 1,860 | 0 | 2 (0) | 8,160 | 0 | 1.250 ± 0.250 |

Only two distinct replies contribute to the last estimate. The
ruler failed at every tested distance in both cohorts. At six
hops there were 453 and 32 missing shells in development at 80%
and 95% respectively, 457 and 30 in confirmation. No other shells
were missing. Open exchanges can still complete later. The table
cannot determine whether a late reply is possible in each case.

### Calibration and limits

On the frozen path each of the $2d$ successive required links
has a geometric waiting time with success probability $1/14$.
Summing the expected waits gives $28d$ events. The sender link
is sampled at rate $1/14$ at every step up to return, so its
expected count is $2d$. Both cohorts passed both checks at all
distances without hitting the cap. At four hops the confirmation
means were $112.58\pm0.43$ events and $8.047\pm0.039$ activations.

A sender on a branched graph can watch a link other than the one
that carries the reply. Thus zero clock ticks need not imply
instantaneous propagation. A finite observation window also selects
the faster returns. This test rules out using the simple completed
mean as a calibrated distance here. It establishes no light speed.

### Reproduction

[Simulation](echo.cpp) and [analysis](analyze_echo.py) at `8841392`.
Same CPU environment as [U-005a.07](relay.md#reproduction).
The first 32 graphs at each rate in each cohort also propagated
each message separately with [Relay](relay.hpp), checking receipt,
reply and actual contact loss at each event. All checks passed.
NAS `experiments/U-005a.08/`. The numeric zero in `receipt` or
`end` indicates absence. Unobserved clock readings have value −1.

~~~bash
set -euo pipefail
mountpoint -q /data
src=experiments/u005
out=/data/universe/experiments/U-005a.08
bin=$(mktemp -d)
mkdir -p "$out"
g++ -std=c++17 -O3 -fopenmp "$src/echo.cpp" -o "$bin/echo_test"
export OMP_NUM_THREADS=40
"$bin/echo_test" 0 > "$out/development.csv"
"$bin/echo_test" 8192 > "$out/confirmation.csv"
python3 "$src/analyze_echo.py" "$out/development.csv" 0
python3 "$src/analyze_echo.py" "$out/confirmation.csv" 8192
~~~
