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

## Results

**Requiring sharing kept both growth predictions and gave
exact conservation.** At degree three a site has six birth
choices and at most two directions that erase it. All other
sites have nonnegative birth weight and zero erase directions.
Summing gives $B\ge3C$ with $B>0$ on connected graphs of
three or more sites. At the three-site path the only possible
parent is the center. A singleton or pair has no choices.
That missing start is a real cost of the simpler rule.

All 256 graphs reached every crossing. No restricted history
violated the deficit identity at any step. The old distance
factor refers to the final quadrupling. Uncertainties are
standard errors over 32 independent graphs. The ratio tracks
old markers from 127 sites and the current sample is in hops.

| First ID | Arm | Fraction splitting | Last factor | Old ratio | Current hops | Mean final charge |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 7100 | Full | .951709 ± .000042 | 1.4850 ± .0020 | 12.70 | 69.46 | 13.13 |
| 7132 | Full | .951685 ± .000040 | 1.4876 ± .0026 | 12.80 | 68.99 | 13.06 |
| 7100 | Path | .951682 ± .000031 | 1.4858 ± .0018 | 12.87 | 69.30 | 8 |
| 7132 | Path | .951596 ± .000040 | 1.4897 ± .0017 | 12.85 | 70.01 | 8 |
| 7100 | Triangle | .951689 ± .000054 | 1.4883 ± .0022 | 12.84 | 67.72 | 6 |
| 7132 | Triangle | .951634 ± .000038 | 1.4815 ± .0023 | 12.95 | 68.88 | 6 |
| 7100 | Neutral | .951699 ± .000042 | 1.4905 ± .0017 | 13.00 | 65.21 | 0 |
| 7132 | Neutral | .951649 ± .000042 | 1.4918 ± .0018 | 13.13 | 66.02 | 0 |

The largest three-error scores were .000225 and .01130
or less for the two forecasts. Matching the path preparation,
the restricted minus full change in ratio was +.172 ± .104
and +.053 ± .098. Both satisfied the 5% screen at 3.81%
and 2.72%. These are limited comparisons. The [larger starts](starts.md)
already show preparation sensitivity. No radius qualified for
dimension three at any sampled size.

### A limit on the field interpretation

In confirmation, the four mean maximum degrees in table order
were 85.6, 83.4, 79.6 and 85.6. The mean numbers of leaves
were 15.6, 16.2, 16.9 and 17.0. Every final graph had leaves.
A split with sharing never creates a new leaf. Its inverse
can take the degree of a shared neighbor from two down to
one. In the two neutral cohorts the counts with at least
one leaf were 0/0 at 127, 1/2 at 4,096, 12/10 at 16,384,
19/21 at 65,536, 32/31 at 262,144 and 32/32 at 1,048,576,
each out of 32. A leaf of signed value three cannot send
that amount through one unit link. Test the [flux obstruction](../u005/flux.md)
on all cuts even in the absence of leaves.

### Cost

Frozen code `8bcd01e`. The RTX 3090 took 12 IDs and the
4090 took 20 in each cohort, in 99.75 and 99.26 seconds
before analysis. Counts are accepted moves / internal redraws.

| Arm | 7100–7131 | 7132–7163 |
| --- | ---: | ---: |
| Full | 37,141,582 / 7,587,772 | 37,143,524 / 7,584,696 |
| Path | 37,143,736 / 7,595,803 | 37,150,838 / 7,595,357 |
| Triangle | 37,143,176 / 7,592,890 | 37,147,738 / 7,592,422 |
| Neutral | 37,142,302 / 7,594,074 | 37,146,434 / 7,594,919 |
