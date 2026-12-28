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

## Two analytic results

### Delivery has a lower bound

The [relay path argument](relay.md#one-event) applies on the
split half of all attempts. A first link advances the closest
carrier and a common internal link can delay it. A contraction
advances the closest carrier exactly when the link belongs to the
union of nearest routes. Its two possible orientations enter
with weight $a_e$ instead of one. Therefore

$$
2m\Pr(\Delta d=1)=S_i\le d-1,\qquad
2m\Pr(\Delta d=-1)=B+A_U\ge1 .
$$

The two inequalities compare to the [pure-splitting tree](signal.md#eventual-delivery)
after multiplying both tree rates by the same constant. To make
the argument finite, stop on delivery or at distance $L>d$.
Its tree delivery function
$F_L(d)=\sum_{j=d-1}^{L-2}(1/j!)\big/\sum_{j=0}^{L-2}(1/j!)$
for $1\le d\le L$ equals one at 1 and zero at $L$. Set
$F_L(0)=1$. The ratio of successive differences makes its drift
zero on the pure tree. The inequalities above can only increase
its conditional mean.

Stopping is almost sure at each finite barrier. At attempt $t$
the probability of a decrease is at least $1/[2(m_0+2t)]$
while still running. The divergent sum forces another change,
and at a change the probability of decreasing is at least $1/L$.
A block of at most $L$ consecutive decreases therefore has a
uniformly positive chance to deliver before the barrier. Apply
the drift bound at bounded stops, then take the limit since
$F_L$ stays between zero and one. Letting $L$ increase gives

$$
\Pr(\text{eventual receipt from }d)
\ \ge\ 1-e^{-1}\sum_{j=0}^{d-2}1/j!.
$$

The right side is one at one link and about 0.08030 at four.
This lower bound supplies neither an arrival deadline nor a
round-trip guarantee. [Exact checks](check_fair_echo.py) agreed
on 55,702 carrier and target configurations across 771 graphs.
There were 2,019,763 link and split checks. The original
[unrestricted checks](check_relay.py) passed again.

### An arbitrarily long zero-tick round trip

Take a path with sites $0,1,\ldots,d+1$. It can be built from
the singleton by splitting leaves, then labeling in path order.
Send from 1 to $d+1$ and watch $01$. In order, split at
$1,2,\ldots,d$, each time transferring its next old neighbor
to the new child. The request reaches the next marked site at
each step. The old route has become a walk of $2d$ links via
the new children. It avoids $01$.

Starting at the receiver, split along those $2d$ links in reverse
order, transferring the next endpoint. At each event the bit
moves to the next old endpoint. Only the selected link disappears,
so every remaining step is available. Sharing cannot send the
bit ahead under this relay. After exactly $3d$ attempts the
distinct echo has returned. Contact $01$ has never changed.
Both K and A read zero. Each finite sequence has positive
probability under the proposal rule and the uniform watch can
select this contact. The explicit construction passed for all
$d=1,\ldots,64$.

This rules out any strict finite bound on initial hops per
single sender tick for these instruments. It gives no bound on
the frequency of such histories. There were $3d$ causal events
even though this watch recorded none.

## Numerical results

**Receipt was common. The return rarely completed at four hops.**
At exposure three, the two cohorts gave four-hop receipt
$0.7264\pm0.0049$ and $0.7272\pm0.0049$. Distinct echoes occurred
in $0.0472\pm0.0023$ and $0.0468\pm0.0023$. Both directional
predictions passed. The ruler failed for both instruments at
every radius at both horizons in both cohorts.

### Confirmation

Eligible counts exclude missing initial shells. Joined, distinct
and open partition eligible exchanges. Zero counts are among
distinct replies only. The last two columns give half the
completed reading with one standard error.

| $H_K$ | Hops | Eligible | Received | Joined | Distinct | Open | Zero K | Zero A | K/2 | A/2 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 1 | 8,192 | 8,178 | 607 | 7,210 | 375 | 1,715 | 1,621 | .705 ± .007 | .750 ± .007 |
| 3 | 2 | 8,192 | 7,928 | 33 | 4,679 | 3,480 | 702 | 618 | .990 ± .011 | 1.073 ± .012 |
| 3 | 4 | 8,192 | 5,957 | 0 | 383 | 7,809 | 31 | 24 | 1.196 ± .041 | 1.308 ± .043 |
| 3 | 6 | 8,165 | 2,650 | 0 | 11 | 8,154 | 0 | 0 | 1.500 ± .323 | 1.500 ± .323 |
| 5 | 1 | 1,024 | 1,024 | 90 | 933 | 1 | 195 | 184 | .741 ± .021 | .792 ± .022 |
| 5 | 2 | 1,024 | 1,021 | 3 | 862 | 159 | 100 | 81 | 1.259 ± .033 | 1.361 ± .034 |
| 5 | 4 | 1,024 | 977 | 0 | 189 | 835 | 8 | 7 | 1.672 ± .071 | 1.817 ± .078 |
| 5 | 6 | 1,021 | 718 | 0 | 13 | 1,008 | 0 | 0 | 2.000 ± .272 | 2.231 ± .292 |

Only the first 1,024 histories per cohort were extended. In
development 33 of 387 distinct four-hop echoes at three also
had zero K readings. Six-hop shells were absent in 22 and
27 histories at three and one and three of their extensions.
There were no other missing shells or cap hits. Extending
the deadline admits slower completions. The selected subset
cannot estimate the unrestricted mean travel time.

The 48 CPU workers took 3.36 and 3.30 s at three, then 39.77
and 40.13 s at five. Attempts including preparation were
290,290,555 and 290,036,291 at three, of which 175,987,606 and
175,817,626 were accepted. The two longer replays made
845,521,886 and 841,497,571 attempts, accepting 512,421,959
and 510,000,829. These include their short prefixes.
Frozen programs `8206d9c`.
