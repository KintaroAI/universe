# U-001g.09 · What does balancing the moves change?

## Protocol before growth trials

The [unmarked shape test](balance.md) admits two balanced
probability measures without a fitted rate. Compare both with the
original fair inverse control. Remove the size ceiling, recording
first passages only. The singleton is the same initial condition.
Each arm places its own 127 live markers and retains coincidences.

1. **Inverse.** Reproduce [the original](fair.md). Choose a fair
   proposal and an oriented link. On a split transfer the second
   end and share a uniform other neighbor when possible. Accept
   any exactly invertible merger.
2. **Matched.** Use the same proposals. On a legal contraction
   with more than one possible sharing choice, pick one uniformly
   and require it to match the unique common neighbor. Reject any
   mismatch. Keep every null step in the attempted count. This
   preserves a [transfer tick's](../u005/transfer_clock.md) rate.
3. **Uniform.** From all complete legal moves choose one uniformly.
   This removes the split coin and idle steps. A degree-$k$
   parent has $k\max(1,k-1)$ complete split choices. To sample
   them exactly, draw from all split choices plus all directed
   contractions and repeat on an illegal contraction. Count
   computational redraws separately. One accepted sample is
   one update. On a singleton the only choice is the split.

### Observables

Use 64 fresh IDs 576–639 and 64 confirmation IDs 640–703.
Keep the [channels](fair.md#analysis-choices-and-u-001g05-replication)
(60,ID,0/4/8) and add channel 12 for the matched-neighbor test.
Use the same keys across arms. The uniform arm draws the type
by exact integer weights, then a parent by weight and two
distinct neighbors in order, or a uniform ordered link for
contraction. The random streams no longer specify a common
event schedule. At each first arrival at 127, 4,096, 16,384,
65,536, 262,144 and 1,048,576 use the old marker matrix and 256
uniform current probes, or all sites at 127. Cap at 8,388,608
model steps. Report every incomplete arrival.

- Predict all arrivals and surviving cycles. For each arm and
  cohort require the mean ratio of total old distances relative
  to 127 and the change factor over the preceding quadrupling
  both above one by three standard errors at each of the last
  two crossings. Expect no widening range passing the
  [old dimension screen](scale.md#dimension).
- Test how specific [L-022](fair_scale.md) is. Predict a late
  multiplier within 0.05 of 1.32 for matched and original, with
  absolute mean error plus three trial standard errors. For the
  uniform arm report this test without making the same prediction.
  At the final crossing compare old distance growth for adjacent
  versus 8–15 hop initial bins. Predict a positive difference
  by three paired standard errors wherever both exist.
- For uniform legal moves a nominated contact $uv$ has transfer
  probability $(c_u+c_v)/Z$ per step. For the other two arms it
  is $1/(2m)$ per proposal. Measure the coefficient of variation
  across links, using the population standard deviation. Predict
  a mean above 0.25 by three standard errors under the uniform
  arm at the largest size. Report maxima, split fractions,
  current distances, cycles and coincidences. Include costs of
  sampling and timekeeping in the comparison.
- Check the weighted sampler against direct state counts after
  every event in small graphs. Verify both recovery and the
  sharing choice. Reproduce the original generator on validation
  IDs 3000 and 3001 through 65,536. Check each new output against
  a CPU replay and both GPUs before production. Do not use
  confirmation outcomes to set thresholds.

## Controls and reproduction

The [weighted sampler](balanced.hpp) maintains a Fenwick tree
indexed by permanent birth ID. A split of a non-singleton
preserves the parent's and transferred neighbor's degrees.
Only the new child and possible shared neighbor change the sum
of branch weights. An ordinary inverse changes these same
entries in reverse. Handle the pair separately. Using 64-bit
integers avoids an overflow in the sum of degree products.

If $B$ splits and $C$ contractions are legal, draw a split with
probability $B/(B+2m)$, then a parent in proportion to its number
of choices, then the transferred and shared neighbors uniformly
without replacement. Otherwise draw a uniform directed merger.
Every complete split and every possible directed merger then
has the same weight $1/(B+2m)$. Repeating the whole procedure
on an illegal direction leaves equal probabilities $1/(B+C)$
for all legal choices. The missing mass is paid in redraws.

The [state tests](test_balanced.cpp) checked 10,132 states,
3,604,510 split indices, 1,128,788 incident directions and 224
returns to one. They also checked a sum exceeding 32 bits. The
32,792 earlier updates and 55,064 recovery checks passed again.
Both GPUs matched the complete CPU outputs on two validation
IDs, taking 1.09 s on the 3090, 0.95 s on the 4090 and 3.56 s
on the CPU. Stats, marker matrices and ball files also reproduced
the original inverse run exactly. Both cards had already matched
the [million-site fixture](fair_scale.md#computing-checks).

Use [the existing toolchain](fair.md#reproduction). From
`experiments/u001` with fresh NAS output `experiments/U-001g.09/`
the [simulation](balanced_growth.cu) and [analysis](analyze_balanced_growth.py)
reproduce the trial tables as follows.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-001g.09
b=$w/bin
v=$w/validation
mkdir -p "$b" "$v"/{cpu,3090,4090}
for test in test_network test_fair test_balanced; do
  g++-12 -std=c++17 -O3 -Wall -Wextra "$test.cpp" -o "$b/$test"
  "$b/$test"
done
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
  balanced_growth.cu -o "$b/balanced_growth"
OMP_NUM_THREADS=2 "$b/balanced_growth" 3000 3002 16 "$v/cpu" cpu
for card in 3090 4090; do
  export CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
    awk -F, -v card="$card" '$2 ~ card {print $1}')
  OMP_NUM_THREADS=2 "$b/balanced_growth" 3000 3002 16 "$v/$card" gpu
  diff -rq "$v/cpu" "$v/$card"
done
for first in 576 640; do
  time bash run_fair.sh "$b/balanced_growth" "$w/$first" "$first" 64 20
  python3 analyze_balanced_growth.py "$w/$first" "$first" 64 20
done
~~~

## Results

**Both balanced rules grew old distances.** All 384 histories
crossed all six sizes and retained cycles at every large
crossing. No fitted rate entered either new arm. The uniform
legal rule produced approximately **95.17% splits** on its own,
close to the earlier trial setting of 95%. This is an empirical
fraction of graph changes. It is explained conditionally by
the number of available choices and has no measured physical
counterpart.

| First ID | Sampler | Accepted split fraction | Final ratio from 127 | Penultimate factor | Final factor |
| --- | --- | ---: | ---: | ---: | ---: |
| 576 | Original | .825009 ± .000038 | 6.043 ± .047 | 1.324 ± .004 | 1.316 ± .003 |
| 640 | Original | .825101 ± .000044 | 6.075 ± .041 | 1.318 ± .003 | 1.319 ± .003 |
| 576 | Matched | .933855 ± .000027 | 7.580 ± .051 | 1.358 ± .003 | 1.359 ± .003 |
| 640 | Matched | .933836 ± .000028 | 7.532 ± .043 | 1.366 ± .003 | 1.362 ± .003 |
| 576 | Uniform | .951651 ± .000029 | 12.709 ± .061 | 1.488 ± .002 | 1.488 ± .001 |
| 640 | Uniform | .951701 ± .000027 | 12.786 ± .061 | 1.486 ± .002 | 1.486 ± .001 |

Each cell is a mean and one standard error over 64 graphs.
Both growth tests passed. The 1.32 prediction for matching
**barely** passed. Absolute mean error plus three standard
errors was 0.04849 and 0.04988 against a tolerance of 0.05.
It would be unsafe to assume precisely the same exponent.
The 1.32 factor fails clearly for uniform moves. On the final
uniform graphs of confirmation the mean counts were 15,796,906
possible complete splits and 801,749 inverse moves. Choosing
one of these gives conditional birth probability $B/(B+C)$.
The counts evolve. A fixed coin cannot reproduce this dependence.

### Geometry and clock cost

At 1,048,576 sites in confirmation the following are means
over all histories. The adjacent and 8–15 columns divide final
old distances in the bin by initial distances in the same bin.
Current hops are between 256 uniformly selected live sites.

| Sampler | Adjacent | 8–15 | Current hops | Max degree | Coincident pairs | Link variation of K |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Original | 9.41 | 5.44 | 43.62 | 128.3 | .234% | 0 |
| Matched | 10.89 | 6.85 | 51.71 | 134.5 | .066% | 0 |
| Uniform | 25.11 | 10.41 | 68.90 | 82.2 | .050% | .508 |

All 128 graphs per arm contributed both bins. Every near-minus-far
contrast exceeded the three-error margin. In uniform confirmation
the difference was 14.701 ± .126. Transfer rates varied strongly
under uniform moves, with coefficients of variation .50690 ±
.00047 and .50794 ± .00065. Removing the event coin makes the
choice of a clock more consequential.

**No qualifying radius** in either cohort at any size. At
radii 4, 8 and 16, the uniform confirmation medians at a million
sites were 2.705, 3.114 and 3.357, with full interior coverage.
Only 63.5%, 67.4% and 55.8% were within half a unit of three.
The matched arm's median at 4 was 2.975 but only 60.7% met
that tolerance. A rule that grows faster need not have more
uniform geometry.

### Cost and decision

| First ID | Arm | Model steps | Accepted updates | Shared-neighbor mismatches | Internal redraws |
| --- | --- | ---: | ---: | ---: | ---: |
| 576 | Original | 170,354,109 | 103,241,416 | 0 | 0 |
| 640 | Original | 170,317,987 | 103,212,222 | 0 | 0 |
| 576 | Matched | 144,450,411 | 77,340,140 | 11,176,509 | 0 |
| 640 | Matched | 144,450,131 | 77,343,556 | 11,176,913 | 0 |
| 576 | Uniform | 74,292,812 | 74,292,812 | 0 | 15,185,851 |
| 640 | Uniform | 74,284,488 | 74,284,488 | 0 | 15,180,462 |

Mismatches are a subset of all rejections. Uniform redraws are
excluded from model steps. Both batches divided 30 / 34 IDs
between the RTX 3090 and 4090 and took 143.71 and 144.37 seconds
before analysis. Program `fbac42c`. Report development and
confirmation separately.

Keep the original inverse as a control. Matching has a symmetric
probability measure and a simple local transfer clock. Uniform
legal choices eliminate the event coin but require counting
branches to interpret that clock. [Check the local ledger](../u003/lineage.md)
and the cost of making a comparable clock. The repeated 95.17%
fraction is exploratory, deserving a separate forecast under
other preparations. A fitted correction to dimension would
need an independent motivation.
