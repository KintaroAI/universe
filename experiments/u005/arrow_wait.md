# U-005a.16 · How long does a site stay unable to receive?

## Protocol before trials

[The frozen path test](arrow_paths.md) found a small set of
sites with no incoming arrow. A site at degree two can point
outward but cannot receive a directed message. Follow the
**same identities** through time. Ask when the first incoming
link appears. This is only a necessary condition for receiving
a message from a distant sender.

1. Predict that such a site cannot be erased before receiving
   an arrow, and that only becoming the shared neighbor
   of a split can provide it. When an adjacent parent of
   degree $k$ splits, predict probability $1/k$ of this
   event. Derive the survival bound in terms of the sum of
   these probabilities up to first entry. Check the local
   case by re-expanding the six-site counterexample.
2. Use the same mixed dynamics, seed, keys and cap as
   [the frozen test](arrow_paths.md). Select **all** sites
   at degree two on first reaching 16,384, then follow
   first entry through the next three population quadruplings.
   On the validation IDs 3050–3051 through 65,536, independently
   check every exposure and status against the pre-event
   graph. Any mismatch, early removal or cap blocks a pass.
3. Use fresh IDs 7700–7763 and 7764–7827, with no sampling of
   sites after the initial selection. Record empty graphs
   and use equal weight per nonempty history. At each crossing
   report graph means and standard errors for the fraction
   still waiting and the difference between fraction entered
   and accumulated probability per initial site. Flag a
   difference beyond four errors for audit. Stop the clock
   permanently at first entry, even if an arrow is later lost.
4. Expect 20–80% still waiting at the first crossing and
   1–25% by the last. Require three graph standard errors
   inside both bounds in both cohorts. These broad forecasts
   assume an order-one chance per quadrupling. A failure
   rules out the corresponding finite forecast. Any remaining
   waiters preclude universal receipt by the deadline. Use
   population only as a measurement horizon. No statement
   about eventual receipt follows from finite censoring.

## Local law and bound

An inverse erases only a degree-three child. The shared
neighbor of an inverse loses an incoming arrow, which
requires at least one already present. Elsewhere, replacing
a directed link by a path, or suppressing the intermediate
child, preserves the incoming counts of surviving endpoints.
A degree-two site therefore survives with no incoming link
until the first split that shares it. The [six-site witness](check_arrow_paths.py)
has exactly this return route. Re-expanding at 1 with transfer
0 and sharing 5 gives $6\to5$.

Fix such a site $x$. Reveal that an adjacent parent of
degree $k$ splits, before revealing the ordered choices.
Among $k(k-1)$ choices exactly $k-1$ share $x$. Give that
opportunity weight $p=1/k$, including the successful one.
All other events have weight zero, as do all later events
for that identity. The indicator of entry minus cumulative
weight $H$ has mean zero at any bounded stopping time, by
conditioning one opportunity at a time.

If $W$ indicates still waiting, $W\exp(H)$ starts at one
and has nonincreasing conditional expectation, since
$(1-p)\exp(p)\le1$. Stop at the first crossing of $H\ge a$
or a finite deadline. The probability of reaching exposure
$a$ while still waiting is at most $\exp(-a)$. Taking
increasing deadlines keeps the bound. One still needs
an argument about accumulated exposure to conclude eventual
entry.

**Additional deduction after the trials.** If an adjacent
parent chooses $x$ in either role, exactly half the choices
share it, the other half transfer it. The probability of
seeing $j$ such transfers before entry is at most $2^{-j}$,
by the same conditioning, even if the next opportunity may
never come. This concerns splits at the other endpoint only.
A general contact clock includes other ways of losing a link.

## Results

**Most sites gained a first arrow. A substantial minority
were still waiting after 64-fold growth.** All 128 histories
contributed. Values are graph means ± one standard error.
The residual is the fraction that entered minus mean
accumulated weight over all initially selected identities.

| First ID | Population | Waiting / selected | Mean still waiting | Residual |
| --- | ---: | ---: | ---: | ---: |
| 7700 | 65,536 | 1,317 / 2,887 | 45.26% ± 1.02% | −.0076 ± .0134 |
| 7700 | 262,144 | 646 / 2,887 | 22.16% ± .79% | −.0067 ± .0154 |
| 7700 | 1,048,576 | 313 / 2,887 | 10.72% ± .53% | −.0006 ± .0162 |
| 7764 | 65,536 | 1,277 / 2,794 | 45.73% ± .92% | +.0123 ± .0121 |
| 7764 | 262,144 | 644 / 2,794 | 23.10% ± .80% | +.0081 ± .0143 |
| 7764 | 1,048,576 | 360 / 2,794 | 12.98% ± .59% | −.0079 ± .0147 |

Both forecast bands passed in both cohorts. No residual
triggered an audit. Every waiting site was still present.
These percentages describe the initially isolated group,
about .27% of the graph at selection. They measure neither
the population-wide failure rate nor the chance of a reply.

## Reproduction

[The CPU implementation](arrow_wait.cpp) reconstructs the
split parent's former neighbors by replacing its new child
with the transferred neighbor. Validation used a second copy
of the history and scanned every watched identity on the
pre-event graph. All statuses and sums agreed exactly on
both validation IDs, which are excluded from production.
The [summary](analyze_arrow_wait.py) uses 64-bit floating
point, with integer counts. Use the [same environment](arrow_paths.md#reproduction)
from `experiments/u005`.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-005a.16
mkdir -p "$w"/{bin,validation}
python3 check_arrow_paths.py
g++-12 -std=c++17 -O3 -fopenmp -Wall -Wextra -Werror arrow_wait.cpp -o "$w/bin/arrow_wait"
OMP_NUM_THREADS=2 "$w/bin/arrow_wait" 3050 3052 16 > "$w/validation/cpu.csv"
python3 analyze_arrow_wait.py "$w/validation/cpu.csv" 3050 2 16
for first in 7700 7764; do
  time OMP_NUM_THREADS=32 "$w/bin/arrow_wait" "$first" "$((first+64))" 20 > "$w/$first.csv"
  python3 analyze_arrow_wait.py "$w/$first.csv" "$first" 64 20
done
~~~

Code `dc25a5c`. CPU times before analysis were 15.07 and
15.23 s. Total moves were 72,775,116 and 72,778,656 with
15,764,340 and 15,760,696 redraws. NAS `experiments/U-005a.16/`.
