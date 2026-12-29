# U-002a.10 · Is an expanding perimeter also expanding in space?

## Protocol before trajectories

A [surviving material circuit](circumference.md) must
leave every finite length. Outside shortcuts could
still keep all its members close together. Measure
their separation in the **whole** graph. Compare
compact and dispersed control sets in the same world.
Distinguish survival, membership change and distance.

### Start and measurements

Use the first eligible [birth after arming at 63](../u005/loop_bit.md)
on the unprotected distinct graph from one. This birth
can be recognized from the changed neighborhood. The
child $w$ has two linked neighbors and one isolated
neighbor $x$ in its neighborhood. Uniformly choose a
square $w,u,z,x$ in lexicographic order of the pair
$(u,z)$, with $u$ one of the two linked neighbors,
$z$ a common neighbor of $u,x$ other than $w$.
Use key (83, ID). The detector guarantees a choice.
All choices have a part witness at $w$. No sign is
needed to identify or move the circuit.

Keep a separate [old sign](../u005/loop_bit.md) from
the link $wx$ as a diagnostic, with no effect on the
circuit. Check that every surviving sign and circuit
on this shared history give odd sum on the circuit.
Choose one current member uniformly with (84, ID, age).
When the old sign is still live, measure shortest odd
return length $L$ at that site. Predict

$$
L\le 2D+1,\qquad 2D\le k ,
$$

where $D$ is the largest ordinary graph distance between
two current circuit members and $k$ the perimeter. Test
whether length alone ever forces a growing diameter
in arbitrary snapshots without any bound on shortcuts.

At size multipliers 1, 4, 16, 64, 256 and 1,024 record
the following.

- Survival of circuit, sign and both. Record the cause
  of the first failure of the track. While it continues,
  count extensions, slides, shortenings and replacements
  on erasure. Count whether all four starting identities
  are absent from the current rim. Separately test the
  stronger condition that **every** member was born after
  detection. Either condition can reverse.
- Measure $D$ and the mean distance of distinct members.
  Compare $D$ against two sets of **equal** current size
  sampled anew in the same graph. Sample uniform live
  sites without replacement (85, ID, age). Also choose a
  uniform start and take the first $k$ sites of a
  breadth-first search, randomizing ties (86, ID, age).
  These controls compare spatial spread, not lifetimes.
- Report first return to four after reaching eight
  or sixteen. These are joint finite events within
  the histories. No minimum number of returns required.
  Log losses before reaching these thresholds. Use the
  512-change detection and eight-times-target growth
  caps. Every world continues after loss and must hit
  every target.

### Tests

Check the explicit carrier and eligible circuit against
a separate slow replay, including changes away from
the rim. Confirm parity when intact. Require whole
CPU/GPU files identical over the reserved histories,
including all distances. Use 3622–3629 for checks
through age 64 and 3630–3633 for full-size timing.
Use separate CPU controls for the small fixtures.
If acceptable, freeze at least 128 histories per group
from 140000 with two consecutive groups before production.
No device dependence in graph or sampling streams.

Require over half the circuits alive and more surviving
signs than circuits at 1,024. Among live tracks there
expect under half with no founding member and a majority
of members on average born since detection. Require
at least half the original cohort available for
comparisons through both 256 and 1,024. Use one
observation per graph. Require three graph standard
errors in both groups for each prediction separately.

Predict that mean $D$ is larger than the compact
control but smaller than the uniform control at
1,024. Expect a growing $D$ from 256 to 1,024 yet
a falling ratio $2D/k$. Try the earlier
[distance](../u001/distinct_growth.md) multiplier
1.486 for each of $D$ and $k$. Use absolute mean
paired forecast error plus three errors below 10%
of the final mean. Compare only circuits active at
both launches. Neither universal size scaling nor a
local time law follows from these population windows.

## Exact relation and controls

A surviving old sign is odd on the original square.
On an insertion, summing on the two replacement links
gives the original value. A slide also removes a
triangle boundary, with sum zero. Erasures reverse this
calculation whenever the sign survives. This proves
oddness on the tracked circuit. It does not guarantee
that an odd circuit will keep its shape, or that losing
this one destroys the old sign.

From a member $h$ choose a shortest-path tree. Some
rim link must have a [discrepancy](../u005/return_length.md)
because the rim sum is odd. Its two tree depths are
at most $D$. Thus $L\le2D+1$. The other bound comes
from the two arcs available on the rim. There is no
uniform lower bound on $D$ tending to infinity as a
function of perimeter alone. Take the paired fans
of [the return bound](circumference.md#optimality-within-a-class-of-bounds).
Every rim member lies within two steps of the shared
endpoint. Thus $D\le4$ at arbitrary length. At each
shared endpoint the two neighboring rim sites belong
to distinct parts, verifying an unfilled rim.

[Explicit cycles](test_perimeter.cpp) passed 25 changes,
including a fatal shortening, all four update types
and their inverse checks. For eight histories through
age 64 the [tracker](perimeter.hpp) agreed after each
change with direct candidate generation and checking
every pair on the rim. All joint signs agreed. The
[distance program](perimeter_trials.cu) produced
identical files on CPU, RTX 3090 and RTX 4090. Times
were .23, .37 and .34 s. On the four full-size
timing histories both cards matched CPU again, in .47
and .40 s against .80 s. One of the four lost the rim
to a chord despite retaining the sign.

Freeze **1,024 worlds per group**, IDs 140000–141023
and 141024–142047. Use six workers per card and split
worlds by queue. The timing histories do not enter
any comparison. Preserve both control comparisons
even if they fall on the same side of the rim.

## Results

The distance prediction passed for the diameter and
failed for the perimeter. By age 1,024 almost all
sites on surviving circuits were new. Most still
included at least one of the four founders. Life
of a particular circuit was much less common than
retention of its old sign.

Here $k$ counts links along the circuit, $D$ counts
whole-graph links between its most separated members
and $L$ is the shortest odd return at the sampled rim
site among joint survivors. Lengths and all-new
membership are means over eligible worlds.

| Group | Age | Live | Sign | Both | $k$ | $D$ | $L$ | All new |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 140000 | 1 | 1,024 | 1,024 | 1,024 | 4 | 2 | 4 | 0% |
| | 4 | 947 | 967 | 940 | 6.92 | 3.20 | 6.33 | .11% |
| | 16 | 896 | 962 | 888 | 11.99 | 5.48 | 9.61 | 1.34% |
| | 64 | 813 | 962 | 805 | 20.86 | 8.95 | 14.39 | 5.41% |
| | 256 | 701 | 962 | 693 | 36.48 | 14.06 | 21.45 | 12.98% |
| | 1,024 | 538 | 962 | 534 | 61.14 | 20.75 | 30.57 | 22.49% |
| 141024 | 1 | 1,024 | 1,024 | 1,024 | 4 | 2 | 4 | 0% |
| | 4 | 954 | 969 | 947 | 6.96 | 3.20 | 6.31 | .21% |
| | 16 | 897 | 968 | 890 | 12.12 | 5.53 | 9.71 | 1.78% |
| | 64 | 799 | 968 | 792 | 20.98 | 9.04 | 14.49 | 5.13% |
| | 256 | 683 | 968 | 678 | 36.60 | 14.06 | 21.54 | 12.30% |
| | 1,024 | 537 | 968 | 534 | 63.09 | 21.04 | 31.31 | 19.55% |

The survival forecast of over half was inconclusive
in both groups. Raw survival was 52.54 ± 1.56 and
52.44 ± 1.56%, enough for the half-sample coverage
floor. Sign survival exceeded circuit survival by
41.41 ± 1.56 and 42.09 ± 1.56 points. All other
forecasts except the perimeter multiplier passed.
Errors below are one standard error over entire
histories. The last quadrupling uses identical final
survivors at both times. The table above includes
all circuits live at each row.

| Final or paired observation | 140000 | 141024 |
| --- | ---: | ---: |
| No original member | 22.86 ± 1.81% | 20.48 ± 1.74% |
| Mean fraction new | 97.43 ± .10% | 97.56 ± .10% |
| Diameter above compact control | 13.09 ± .22 | 13.23 ± .21 |
| Diameter below dispersed control | 36.38 ± .32 | 36.60 ± .33 |
| Increase in diameter | 7.23 ± .10 | 7.33 ± .10 |
| Fall in twice diameter / perimeter | .100 ± .003 | .103 ± .003 |
| Diameter prediction minus observed | −.65 ± .07 | −.67 ± .07 |
| Diameter forecast score | 4.15% | 4.17% |
| Perimeter prediction minus observed | −10.18 ± .37 | −10.63 ± .36 |
| Perimeter forecast score, failed | 18.46% | 18.57% |

Final mean pair distances on the rim were 10.35
and 10.52 links, compared with 3.96 and 4.00 in
compact sets and 32.12 and 32.25 in dispersed sets.
On final survivors, mean counts for insertion, slide,
shortening and replacement at erasure were 59.70,
21.83, 2.57 and 1.91 in the first group and 61.67,
22.57, 2.58 and 1.97 in the second.

**What ended the tracks?** Of 973 losses, 93 shrank
to a triangle and 880 acquired a chord. No hub-only
loss was observed. The separate counts were 49, 437
and 43, 443. Of the initial 1,024, 948 and 952 hit
length eight. The remaining 76 and 72 were lost.
At sixteen 865 and 876 hit, 154 and 144 died before
hitting, five and four remained below. No return to
four after either threshold occurred before the
deadline. These samples cannot prove permanent
silence or permanent survival.

The chord failures motivate an [indefinite survival
test](extinction.md). None of the comparisons identify
these circuits with matter.

### Reproduction

Frozen code `825a6c0`. CUDA 12.0, g++-12 and exact
integer distance sums. Python 3.12.3 standard library
summaries in double precision. NAS `experiments/U-002a.10/`.
Groups ran in 16.20 and 20.98 s. The RTX 3090 took 490
and 492 IDs, the RTX 4090 534 and 532. Changes numbered
75,591,258 and 75,636,702 including 3,734,317 and
3,737,071 erasures. Additional internal redraws numbered
24,201,259 and 24,211,747. All crossings and parity
checks passed. Use fresh directories from
`experiments/u002`.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-002a.10
b=$w/bin; v=$w/validation
mkdir -p "$b" "$v"
g++-12 -std=c++17 -Wall -Wextra -Werror -O3 test_perimeter.cpp -o "$b/test_perimeter"
"$b/test_perimeter"
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra perimeter_trials.cu -o "$b/perimeter_trials"
for opts in '3622 3630 12' '3630 3634 16'; do
  for card in cpu 3090 4090; do
    d="$v/$opts-$card"
    mkdir "$d"
    if [ "$card" = cpu ]; then
      OMP_NUM_THREADS=4 "$b/perimeter_trials" $opts "$d" cpu
    else
      uuid=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader | awk -F, -v c="$card" '$2 ~ c {print $1}')
      CUDA_VISIBLE_DEVICES=$uuid OMP_NUM_THREADS=4 "$b/perimeter_trials" $opts "$d" gpu
      diff -rq "$v/$opts-cpu" "$d"
    fi
  done
done
for first in 140000 141024; do
  OMP_NUM_THREADS=6 bash ../u001/run_fair.sh "$b/perimeter_trials" "$w/$first" "$first" 1024 16
  python3 analyze_perimeter_trials.py "$w/$first" "$first" 1024
done
~~~
