# U-004a.05 · Evolve a current from local terminal collisions

[Account and recurrence](../u003/current.md) · [Stationary benchmark](lattice.md) · [Probe response](response.md)

## Protocol before validation

Use the [staggered ledger](../u003/current.md#discrete-control-and-reduction)
in its two-level scalar form, with unit spacing, initially quiet
cells and clamped zero outer cells. The source is a stream of
terminal merger counts, divided by cell inventory per unit
external time. There is no applied long-range field. Primary
tests use $c_s=1$, $\tau=1/2$, zero damping, nominal total
loss $Q=1/64$ per time and the two frozen stencils. Report
$\nabla P$ through the local link instrument. Set
$\kappa=1$ in external inverse-time units for comparing
probe accelerations. This normalization cannot determine a
physical $G$ or the value of $c_s$.

### Validation before large runs

1. Compare both scalar implementations with an independent
   CPU simulation of shortage and every bond current.
   Test from rest, two stencils, damping 0 and 1/4,
   several colliding sources and turn-off. Check the budget
   at every step. Use small grids, and include a deliberately
   early boundary reflection. Require absolute differences
   below $5\times10^{-13}$ and nonzero response to the
   boundary change. A zero source must leave exactly zero.
   Check CPU and both GPUs and launch the same timing job on
   each GPU. Mark all these inputs as controls.
2. For results use only observations causally isolated from
   clamped walls. In one update a signal reaches at most one
   new coordinate layer per axis. If $B$ is outer half side,
   $S$ the greatest absolute source coordinate and $R$ the
   greatest absolute read coordinate including link endpoints,
   require $2B-S-R$ greater than the last step. Force a small
   case to violate this condition as a control.
3. Use double precision. Compare the same probe outputs using
   the two devices. Preserve the list of injection events
   and observation sites or the code to reproduce it.
   Use asymmetric source locations as a check against
   indexing errors. No seeds or stochastic sampling in this
   mean-field test. Freeze production sizes, times, cases and
   numerical margins after timing.

### Questions for production

- Will the current settle to the independent infinite-lattice
  answer, including the sign of its deviation from a continuous
  inverse square? Does changing only the emission rule leave
  the exterior unchanged as predicted for a stopped mark?
  Keep the six-axis shell as a negative control.
- Can a single source calibration predict radial acceleration,
  strength scaling and the response to separated sources?
  Check the midpoint tide as well as field magnitude.
- Does an outgoing pulse have a reversible current, the
  predicted integrated cost and a leading signal speed
  consistent with that inferred from the update?
  Compare arrival times and amplitudes separately. A numerical
  stencil permits a faster very early dependence cone than
  its low-frequency propagation speed.

## Validation

[Time-stepper](waves.cu) · [Input construction](wave_cases.py) · [Bond comparison](check_waves.py)

The scalar runs on two arrays with a barrier between levels.
A sparse input adds $\tau^2c_s^2 s/m$ after each full update.
Input and output addresses are sorted by time and linear index.
Duplicate addresses at one time are rejected. Only the box a
signal could have reached gets updated. The implementation
reads no measured field values, continuum profiles, distances
to a probe or radial force. A CPU-only program propagates
individual bonds and accumulates local shortage.

The CPU and both cards each matched all 39,312 readings on
the eight small grids. Maximum difference was
$1.04\times 10^{-17}$, maximum budget discrepancy
$5.55\times10^{-17}$. Each matched the expected wall effect
and exact zero control. A separate 193-cell side timing case
with an off-center asymmetric walk gave 8,265 identical double
values on all three devices. Timings including allocation
were 0.46, 0.40 and 0.31 seconds for CPU (8 threads), RTX 3090
and RTX 4090. The last case had 525,221,364 cell updates.
Other work can affect timing.

## Frozen production comparison

Use deterministic mean deposits. One case tests a specific
solution, with no statistical confidence interval. Use two
geometries instead of reseeding the same calculation. Double
precision with contraction off. No selection by observed
field strength. All times here are external times unless
identified as steps.

| Input | A | B |
| --- | --- | --- |
| Single center | $(0,0,0)$ | $(3,-4,2)$ |
| Nominal strength in units of $Q$ | 1 | 7 |
| Static wall, steps | 256, 384 | 400, 560 |
| Pulse wall, steps | 288, 464 | 352, 576 |
| Rise duration | 48 | 72 |
| Pulse starts switching off at | 68 | 88 |
| Half separation vector for pairs | $(24,0,0)$ | $(16,16,8)$ |

The ramp on $0\le x=t/T\le1$ is the probability of nine
or more heads in 17 independent Bernoulli trials with
probability $x$, evaluated as a polynomial. This is a smooth
transition to full strength. For turn-off subtract the same
ramp delayed by the last time specified in the table.
No actual random draws are used. The compact sources below
have these travel times **in addition** to the delay through
the ordinary medium.

- **Point.** Terminal merger at launch.
- **Walk.** Use conductance weights for each move. Stop
  after one hop if $x>0$ relative to launch. Otherwise
  stop after two if $y<0$. End all others after three.
  Each link takes two time units. Compare this asymmetric
  terminal distribution with the point source.
- **Preview.** Cancel any attempted first step with positive
  $x$ component and stop at the origin in that case. All
  others take one step. This deliberately uses future
  direction information.
- **Axes and round.** The [two radius-three clouds](../u003/cloud.md)
  after five time units. Probes measure the scalar and the
  weighted link current specified there. Compute each
  derivative of current with the same instrument.

### Comparisons and rejection rules

For each geometry run static point and walk with both
stencils, then preview, axes and round with stencil 19.
Use radii 12, 16, 24, 32, 48, 64, 96 along all six axes.
Add 128 and 144 in B. Also use all signed permutations
of $(2,2,1)$ rescaled to those radii divisible by three.
Read the final step and four steps earlier. Retain both
geometries even if the first one fails.

1. Against the stationary integral at axial radii 16, 32,
   64, require final scalar and full current errors below
   $5\times10^{-6}$ of the continuum magnitude. Include 128
   in B. Predict the sign of the axial **current** error at
   16 and 32 correctly for both stencils. The final and
   earlier point readings must agree to the same tolerance.
2. At all the above points require the walk and point to
   agree to $10^{-5}$ in both scalar and vector relative
   to the continuum magnitudes. Predict at least 0.5%
   current discrepancy for preview somewhere at 12 and a
   factor of at least ten improvement for round over axes
   in worst radial error at 12. Report local transverse
   errors, not only a spherical mean.
3. Set a single strength scale from the inward reading at
   24 along $+x$ in A with stencil 19 and walk. Predict
   all other walk readings on stencil 19 including B within
   0.1% of the predicted vector magnitude. Require stencil
   7 to miss this margin somewhere.
4. For each geometry put walk sources at the two positions
   displaced from the center by plus and minus the half
   separation. Run equal nominal strengths and also one
   unit on the minus side and seven on the plus side, all
   with stencil 19. Check the three-by-three derivative at
   the midpoint. Require spectral norm error below 0.2%
   of target and the predicted signs along the axis and
   both transverse axes. Require less than 0.1% vector
   error off center at offsets $(0,9,0),(3,-5,7),(-6,2,5)$
   in lattice units. Normalize the equal-pair residual
   at the zero by one source's field, requiring $10^{-5}$.
5. For pulses run stencil 19 with point and walk. Read
   every step at 16, 32, 64, 96 along $+x$. Compare each
   time series with the superposed [retarded response](response.md#the-start-of-a-signal-is-measurable-separately)
   including the flight times above. Require peak absolute
   errors, normalized by each signal's peak, below 5% for
   $P,j,d$ separately. Require reversal at all four sites
   and inferred speed between 0.98 and 1.02 from the
   half-steady rising scalar crossings at 16 and 96.
   Integrate the outward current on all bonds crossing
   the cube of half-width four about the source, including
   diagonal bonds. Compare the final integrated shortage
   with total terminal losses plus this signed contribution
   within $10^{-9}$ of the losses. Report residual shortage.
   A first nonzero floating point sample is not used as a
   speed estimate.

These are engineering tolerances for a local continuum
approximation. Point, walk and pulses all use the same clock
and quantity per terminal collision. No source- or radius-
specific fit. A failure stays in the comparison. Smaller
cases may run on the two cards and larger ones on an
available device or CPU. Record each actual assignment.

## Results

[History generator](run_waves.py) · [Separate prediction and scoring code](analyze_waves.py)

All 22 histories finished and all 38 registered groups of
comparisons passed. This includes the predicted *failures* of
the 7-point rule's accuracy and the preview rule's neutrality.
One reading set $\mu=\kappa Q/(4\pi)$ to 0.00124339240469 in
simulation units. This is 0.999995506 of the continuum value.

| Maximum fractional error or difference | A | B |
| --- | ---: | ---: |
| Point vs infinite lattice, both stencils | $4.18\times10^{-8}$ | $1.27\times10^{-9}$ |
| Point, last vs earlier snapshot | $1.01\times10^{-6}$ | $4.50\times10^{-8}$ |
| Walk vs point, both stencils | $6.36\times10^{-7}$ | $3.18\times10^{-8}$ |
| Walk calibrated vs inverse square, 19 | $6.60\times10^{-5}$ | $6.60\times10^{-5}$ |
| Walk calibrated vs inverse square, 7 | 0.01253 | 0.01253 |
| Walk transverse, 19 | $1.19\times10^{-9}$ | $3.54\times10^{-11}$ |
| Preview vs point at 12 | 0.04508 | 0.04508 |
| Six directions at 12 | 0.01160 | 0.01160 |
| Round mixture at 12 | 0.000104 | 0.000104 |
| Pair tide, worse of two strengths | 0.00001866 | 0.00001144 |
| Pair vector at offsets | 0.00000497 | 0.00001181 |
| Equal pair midpoint residual | $4.32\times10^{-10}$ | $8.46\times10^{-12}$ |

All 311 held-out 19-point walk vectors passed. The point
current errors at 16 and 32 were positive on 7, negative
on 19 as predicted. The [direction test](radial_direction.md)
explains why the tiny transverse signal alone gives weak
evidence on isotropy. Rounding the discrete launch directions
cut worst radial error at 12 by a factor of 112. The stopped
walk needs no such schedule. The equal and unequal pair
derivatives each had one stretching and two compressing
directions. Their symmetrized eigenvalues divided by the
predicted stretching rate were within 0.000019 of
$(-1/2,-1/2,1)$. The unequal pair at the midpoint, outside
the scoring rule, had vector error below $2.59\times10^{-6}$.

| Pulse | Peak-normalized error in $P$ | in $j$ | in $d$ | Speed | Final box shortage |
| --- | ---: | ---: | ---: | ---: | ---: |
| A point | 0.00598 | 0.01801 | 0.02096 | 0.99912 | $8.59\times10^{-12}$ |
| A walk | 0.00485 | 0.01482 | 0.01743 | 0.99864 | $3.70\times10^{-13}$ |
| B point | 0.00181 | 0.00509 | 0.00640 | 0.99961 | $1.03\times10^{-12}$ |
| B walk | 0.00165 | 0.00466 | 0.00591 | 0.99905 | $5.29\times10^{-14}$ |

All 16 time series showed current reversal. Total losses
of 1.0625 in A and 9.625 in B were balanced almost entirely
by inward transport. The largest relative budget error was
$2.29\times10^{-16}$. This controls the signed account, while
the larger waveform errors measure finite resolution.

**Decision.** Local transport on a prepared grid suffices
for this static test and retarded pulse. The assumed
conversion of current to acceleration is still indispensable.
There are no moving probes here. The strength factor of seven
was an input. Ask which [material law](composition.md)
could set that strength, and test motion separately.

### Reproduce

The original `experiments/U-004a.05/` under the NAS root
holds the timing control, logs, raw sensor doubles, CPU replay
and scores. Use a **fresh** folder. Output files are exclusive.
Tested with Python 3.12.3, NumPy 2.4.2, GCC 13.3, optional
CUDA 12.0 with GCC 12 as host compiler. A CPU-only run
is sufficient. Allow at least 10 GiB RAM for the largest grid.

~~~sh
mountpoint -q /data || exit 1
A=$(mktemp -d /data/universe/experiments/U-004a.05/repeat.XXXXXXXX)
PY="$PWD/.venv/bin/python"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=8
cd experiments/u004
g++ -x c++ -std=c++17 -O3 -ffp-contract=off -Wall -Wextra -Werror -fopenmp waves.cu -o "$A/host"
"$PY" check_waves.py "$A/host"
"$PY" check_waves.py "$A/host" --timing "$A/validate-host.bin"
OMP_NUM_THREADS=28 "$PY" run_waves.py --binary "$A/host" --out "$A"
"$PY" analyze_waves.py "$A"
~~~

For an optional cross-check select the card by UUID using
`CUDA_VISIBLE_DEVICES`. Repeat on each available card with
separate output directories and controls.

~~~sh
nvcc -ccbin g++-12 -std=c++17 -arch=sm_86 -O3 --fmad=false -Xcompiler=-Wall,-Wextra,-ffp-contract=off waves.cu -o "$A/gpu"
D=$(mktemp -d "$A/card.XXXXXXXX")
"$PY" check_waves.py "$A/gpu"
"$PY" check_waves.py "$A/gpu" --timing "$D/timing.bin"
cmp "$A/validate-host.bin" "$D/timing.bin"
"$PY" run_waves.py --binary "$A/gpu" --out "$D" A-7-point A-19-point A-7-walk A-19-walk
for f in "$D"/A-*.bin; do cmp "$f" "$A/$(basename "$f")"; done
~~~

Production used the RTX 3090 for A point (3.18 and 8.64 s
for 7 and 19) and RTX 4090 for A walk (2.10 and 4.87 s).
Both cards had other workloads. The seven remaining A runs
took 276 s on 16 CPU threads and all eleven B runs took
855 s on 28. Those are batch wall times with concurrent
work. The 22 histories contain 1,793,152,911,558 cell
updates and 2,270,288 sensor samples. All margins were
positive. A further replay of all four GPU histories on
12 CPU threads took 75 s. All 14,352 samples matched
the device outputs byte for byte.
