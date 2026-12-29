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
