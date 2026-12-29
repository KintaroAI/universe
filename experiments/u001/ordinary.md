# U-001g.13 · Growth with an exact local conservation law

## Before simulation

The unrestricted [uniform legal model](balanced_growth.md)
has no conserved shape quantity, by [L-036](reachability.md).
The [interior moves](../u005/charge.md) alone have an exact
signed current. Keep only the ordinary relation

$$
\{vx,vy\}\to\{vw,wx,wy,vy\}
$$

where $w$ is new, $x\ne y$ and other links are untouched.
Choose uniformly from these complete directed moves and
their exact inverses. This removes both leaf exceptions.
A singleton and a pair are inert under this relation, so it
costs a supplied starting graph or a separate initialization.
Use three simple starts with different charge.

| Arm | Initial graph | $2n-m$ | Reason |
| --- | --- | ---: | --- |
| Full | Three-site path | 4 initially | Matched start, permit both exceptions |
| Path | Three-site path | 4 | Smallest active open graph |
| Triangle | Three-site cycle | 3 | Smallest closed route |
| Neutral | Complete graph on five sites | 0 | Smallest possible mean degree four |

### Predictions and tests

1. With $k$ neighbors a parent has $k(k-1)$ complete splits.
   Only degree three can be removed, in at most two directions.
   Thus $3C\le B$, hence at least $3/4$ conditional birth
   probability. At least one parent has degree two or more.
   Require constant $2n-m$ at **every move** of the three
   restricted arms. Verify the sampler against explicit actions
   and every ticket on small generated graphs. Check the
   one-site and two-site obstruction directly.
2. Use IDs 7100–7131 for development and 7132–7163 for confirmation
   with [unchanged event and probe keys](balanced_growth.md).
   Compare IDs 3020–3021 at size 65,536 against CPU and both GPUs
   first. Start the old marks at 127. Keep the earlier five large
   crossings, first passages, cap of $8\times 2^{20}$ and
   [dimension criteria](scale.md). Any arrival failure prevents
   a pass. Predict every arm will pass the .9517 ± .0005
   realized split test and 1.486 ± .03 old distance multiplier
   from 262,144 to 1,048,576, with three graph standard errors
   included inside each tolerance. Expect dimension to fail.
3. For the same path preparation, compare restricted minus full
   with paired IDs. Test whether mean final distance ratios
   agree within 5% using the absolute paired difference plus
   three standard errors divided by the mean full ratio. Also
   record the maximum degree and number of leaves. For neutral
   worlds any leaf rules out a unit-flux representation of
   $4-k$ by orienting each link, since $4-1>1$. Measure the
   fraction with leaves at each crossing. A positive fraction
   motivates checking the actual capacity needed.

The exponent and split screens are finite predictions carried
over from other preparations. A hit retains that prediction
within tolerance. A failure leaves the local conservation
law intact but refutes portability of the prediction.

## Controls and reproduction

[The ticket audit](test_ordinary.cpp) rebuilt the larger
graph from each candidate quotient. All 1,420 states, 44,616
directions and 125,480 split tickets matched. Both inactive
sizes had zero mass and refused to draw. Rebuilding
[the full sampler](balanced.hpp) passed its earlier 10,132
states and reproduced the U-001g.09 CPU validation records
byte for byte. Across all four new arms the CPU and both
GPU records were identical. The CPU validation took 6.03 s
and the GPU batches between 5.53 and 5.63 s including I/O.

Run in `experiments/u001` with the [common compiler and
Python environment](fair.md#reproduction). Use the
[integer simulation](ordinary.cu), including charge and
count checks, and [float64 analysis](analyze_ordinary.py).
NAS `experiments/U-001g.13/` holds executables, full records
and validation outputs.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-001g.13
b=$w/bin
v=$w/validation
mkdir -p "$b" "$v"/{cpu,3090,4090}
for exe in test_balanced test_ordinary; do
  g++-12 -std=c++17 -O3 -Wall -Wextra "$exe.cpp" -o "$b/$exe"
  "$b/$exe"
done
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
  ordinary.cu -o "$b/ordinary"
OMP_NUM_THREADS=2 "$b/ordinary" 3020 3022 16 "$v/cpu" cpu
for card in 3090 4090; do
  export CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
    awk -F, -v card="$card" '$2 ~ card {print $1}')
  OMP_NUM_THREADS=2 "$b/ordinary" 3020 3022 16 "$v/$card" gpu
  diff -rq "$v/cpu" "$v/$card"
done
for first in 7100 7132; do
  time bash run_fair.sh "$b/ordinary" "$w/$first" "$first" 32 20
  python3 analyze_ordinary.py "$w/$first" "$first" 32 20
done
~~~
