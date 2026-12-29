# U-005a.14 · Can an echo compare these four geometries?

## Protocol before trials

The [single-sender experiment](fair_echo.md) failed on original
inverse graphs. Compare receipt and distinct replies at a
**common population** under original, matched, uniform legal and
neutral ordinary choices. Keep the [same passive bit](echo.md).
A selected shared neighbor does not receive the message.
Changing the deadline changes which effects are being tested.
No clock is assumed to advance at the same rate per quadrupling
in different arms.

- Use existing graph keys, one-site preparations for the first
  three arms and the five-site neutral preparation for the last.
  Mark a uniform sender at the first crossing of 127 and one
  target per available shell of 1, 2, 4 or 6 hops. Placement
  and renewal keys are `(67, ID, 12)` and `(67, ID, 16)`.
  Use 4,096 independent graphs per arm, IDs 8000–12095 then
  12096–16191. Keep the first 1,024 per cohort as a nested
  extension. Stop after all eligible exchanges resolve or
  first arrival at 16,384, extended to 65,536 for the subset.
  Report any cap of eight times the target since initialization.
  Compare all completed histories through their common prefix.
  Use validation IDs 3040–3043 to check with independent
  one-bit relays and explicit link losses. Retain all missing
  shells, coalescences and incomplete cases.
- Record raw transfers K, contact losses A and the
  [normalized fractional clock](branch_clock.md) W. Use W=K
  under the first two samplers. Under uniform and neutral
  credit $2/(a c_v)$ on a watched transfer by $v$, where
  $c_v$ is the number of complete choices for that orientation
  and $a$ is the number of possible acting ends (one or two).
  Under mandatory sharing a leaf cannot initiate a split,
  so a link to a leaf has $a=1$. The other end can always
  act on a connected graph of at least three sites. A
  transfer preserves both old endpoint degrees.
- Predict the [earlier ruler test](echo.md#tests) fails for
  W in every arm. Apply it separately at both horizons. At
  each initial distance require at least 128 distinct
  returns with at least 90% distinct completion, and the
  absolute error in half the mean completed reading plus
  three standard errors below 20% of distance. Show K as
  a comparison. Also retain zero-clock distinct replies.
  Withhold a pass if any cap binds.
- At four hops and the primary horizon predict receipt in
  the original arm exceeds receipt in uniform by more than
  three paired graph errors. The latter has larger typical
  separations at a million and less normalized clock exposure
  per quadrupling, but raw link rates need not have that order.
  Test differences only when both matching shells exist.
  Predict uniform and neutral receipt probabilities agree to
  within .05 including three paired standard errors. Direction
  and magnitude comparisons must replicate in both cohorts.
  Conditional times of completed replies can suffer selection
  bias. A statistical ruler failure does not determine a
  causal speed limit.

## Reproduction

CPU tests used g++-12 and OpenMP. [The shared exchange code](exchange.hpp)
uses integer message and clock operations except W in float64.
Both horizons and all four arms on the validation IDs agreed
exactly with independent relays and explicit contact-loss checks.
Rebuilding U-005a.12 reproduced its earlier four validation
histories at both exposures byte for byte. The [population
driver](size_echo.cpp) and [analysis](analyze_size_echo.py)
use the arm codes in [U-001e.06](../u001/inverse_diffusion.md).
The H column here is the stopping population. Analyze with
Python 3.12.3 and NumPy 2.4.2 in `experiments/u005`.
NAS `experiments/U-005a.14/` contains all records.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-005a.14
b=$w/bin
v=$w/validation
mkdir -p "$v" "$b"
g++-12 -std=c++17 -O3 -Wall -Wextra -fopenmp size_echo.cpp -o "$b/size_echo"
export OMP_NUM_THREADS=4
for arm in 61 62 63 64; do
  for n in 16384 65536; do
    "$b/size_echo" "$arm" 3040 4 "$n" audit > "$v/$arm-3040-$n.csv"
    "$b/size_echo" "$arm" 3040 4 "$n" | cmp - "$v/$arm-3040-$n.csv"
  done
done
python3 analyze_size_echo.py "$v" 3040
export OMP_NUM_THREADS=40
for first in 8000 12096; do
  for arm in 61 62 63 64; do
    "$b/size_echo" "$arm" "$first" 4096 16384 > "$w/$arm-$first-16384.csv"
    "$b/size_echo" "$arm" "$first" 1024 65536 > "$w/$arm-$first-65536.csv"
  done
  python3 analyze_size_echo.py "$w" "$first"
done
~~~

## Results

**One-way receipt remained far easier than a distinct reply.**
No radius passed the ruler screen in either cohort, at either
horizon, for K or W. Every prefix check passed and no cap
bound. A watched transfer initiated by end $v$ has $c_v$
channels. Weighting each by $2/(a c_v)$ gives $2/a$ per
active end, hence two units in total. This includes links
with one inactive end in the neutral model. Equal conditional
units do not give a reliable round-trip distance.

At four hops, all shells existed and no sender joined the
target. These entries are requests received / distinct
replies returned. The first horizon has 4,096 observations
per row and the extension uses the first 1,024 only. Zero
counts refer to distinct replies at the primary horizon with
both K and W still at zero.

| First ID | Arm | At 16,384 | Zero | At 65,536 |
| --- | --- | ---: | ---: | ---: |
| 8000 | Original | 3,057 / 235 | 16 | 896 / 128 |
| 12096 | Original | 3,027 / 230 | 19 | 899 / 127 |
| 8000 | Matched | 1,921 / 19 | 2 | 603 / 16 |
| 12096 | Matched | 1,932 / 30 | 1 | 664 / 17 |
| 8000 | Uniform | 2,228 / 34 | 0 | 674 / 19 |
| 12096 | Uniform | 2,220 / 39 | 6 | 676 / 20 |
| 8000 | Neutral | 2,166 / 30 | 2 | 651 / 14 |
| 12096 | Neutral | 2,228 / 39 | 0 | 683 / 24 |

Both comparisons passed. Original minus uniform receipt
was .2024 ± .0103 and .1970 ± .0104 at 16,384. Neutral
minus uniform was −.0151 ± .0111 and +.0020 ± .0111, so
both three-error scores were below .05. Uncertainty is one
paired standard error per independent graph. This experiment
compares the full growth and message histories, including
their different initial shell populations.

Even the extended one-hop confirmation test had mean half-W
readings .731 ± .021, .745 ± .020, .197 ± .006 and .199 ± .006
in table order, all below .8 despite more than 90% distinct
completion. At six hops only the original had more than
one reply in either cohort. The only missing shells were
at six hops. Counts in arm order were 13, 10, 4, 29 and
16, 5, 3, 29 at the primary horizon, and 2, 1, 0, 9 and
4, 1, 2, 12 in the corresponding extensions.

Frozen code `050f78f`. Including reruns of the common prefixes,
development used 926,591,219 attempts, 658,319,188 changes
and 60,936,359 internal redraws in 24.91 s. Confirmation
used 927,048,092 attempts, 658,584,212 changes and
60,937,485 redraws in 31.18 s. Per-arm summaries retain all
eligible denominators, coalescences, censored cases and
ruler tests.
