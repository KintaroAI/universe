# U-005a.12 · Is the transfer clock also a signal ruler?

## Protocol before testing

[K has the same conditional rate](transfer_clock.md) on every
nominated contact. Can one sender measure distance by counting
ticks to a reply? Keep the [passive relay and echo protocol](echo.md)
on fair inverse graphs. A rejection transmits nothing. Only
the selected ends and a child or survivor exchange the bit.
A shared neighbor receives nothing just by being shared.

### Exact questions

Let $d>0$ be the minimum distance from a carrier to the marked
receiver. Use the [relay counts](relay.md#general-prediction)
for all nearest routes. Let $B$ count their first links, $S_i$
the common split weight excluding first links, and $A_U$ the
sum of the [legal fractions](../u001/inverse_drift.md) on
their union. Predict

$$
2m\Pr(\Delta d=1)=S_i,\qquad
2m\Pr(\Delta d=-1)=B+A_U.
$$

Test every connected labeled graph of two through five sites,
every nonempty carrier set and outside target by enumeration.
Any discrepancy rejects this reduction. Try to bound eventual
one-way delivery from below by the pure-splitting tree probability.
Independently seek a path from any prescribed initial distance
to a distinct reply while the sender records **zero** ticks on
K. Test explicit split histories through distance 64. A success
would rule out a strict finite hop limit per tick of a single
such clock. It would leave statistical timing and propagation
per causal event open.

### Frozen numerical test

- Use the fair [proposal implementation](../u001/fair.hpp) with
  keys (64,ID,channel) for graph changes, channels 0,4,8. Use
  12 for sender and shell choices, 16 for the contact. Start
  from a singleton and place the sender at a uniformly chosen
  site at first arrival at 127. Sample a uniform target in each
  available shell at 1, 2, 4 and 6 hops. Track one uniform
  renewable contact at the sender. Count A and K including
  the receipt event. Keep exchanges that coalesce separate
  from distinct echoes. A reply starts at the target on first
  receipt and can travel from the following attempt.
- Use IDs 0–8,191 and 8,192–16,383. End after the first event
  taking diagnostic exposure $H_K=\sum 1/(2m)$ to three or
  when all exchanges resolve. Extend the first 1,024 IDs of
  each cohort to five on identical histories. Cap after
  $2^{23}$ attempts following placement and $2^{19}$ for
  preparation. Record all missing shells, unfinished cases
  and caps. Compare the two horizons on their common prefix.
  On held-out IDs 20000–20003 verify contact loss and all
  receipts against separate one-bit relays.
- In each cohort by three, predict at four hops that receipt
  exceeds the pure tree's **eventual** probability by three
  standard errors and fewer than half have a distinct echo by
  the same margin. Use one graph per independent observation
  at each radius. Predict some zero-K replies. For both
  horizons separately apply the [previous ruler test](echo.md#tests)
  to K and also show A. Require 90% distinct completion,
  128 distinct returns and fractional error plus three standard
  errors below 20% for half the mean completed reading at
  **all** four radii. Expect failure. Censoring can favor fast
  replies. No estimate of unlimited waits follows.

## Reproduction

Use Python 3.12.3, NumPy 2.4.2 and g++ 12 on CPU. The
[simulator](fair_echo.cpp) packs the five bits into one byte per
site. All receipts, contacts, updates and shell distances use
integer arithmetic. Use double precision for cumulative exposure
and [analysis](analyze_fair_echo.py). Each graph runs independently.
From `experiments/u005` in a fresh output directory run

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-005a.12
b=$w/bin
v=$w/validation
mkdir -p "$b" "$v"
python3 check_relay.py
python3 check_fair_echo.py
g++-12 -std=c++17 -O3 -Wall -Wextra -fopenmp fair_echo.cpp -o "$b/fair_echo"
export OMP_NUM_THREADS=48
for h in 3 5; do
  "$b/fair_echo" 20000 4 "$h" audit > "$v/20000-$h.csv"
  "$b/fair_echo" 20000 4 "$h" | cmp - "$v/20000-$h.csv"
done
python3 analyze_fair_echo.py "$v" 20000
for first in 0 8192; do
  time "$b/fair_echo" "$first" 8192 3 > "$w/$first-3.csv"
  time "$b/fair_echo" "$first" 1024 5 > "$w/$first-5.csv"
  python3 analyze_fair_echo.py "$w" "$first"
done
~~~

At both validation horizons the independent one-bit replays
and explicit contact-loss checks agreed on all exchanges. The
audited and plain outputs were byte identical. The common-prefix
check compared both directions of arrival, the sender's ticks
and the classification of every completed reply. NAS
`experiments/U-005a.12/` retains both windows and validation.
