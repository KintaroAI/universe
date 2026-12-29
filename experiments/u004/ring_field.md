# U-004c.01 · From individual graph erasures to a measured field

[Graph clock](../u002/crossing_graph.md) · [Local wave rule](waves.md) · [Steady lattice reference](lattice.md)

## Protocol before simulation

Take two stationary ground-state words. First use the
four-sided square of U-002c.03b. Reserve the six-step
path $x,y,z,-x,-y,-z$ with every second word step zero.
A station is one lattice unit from the next along its
first step, beginning at the origin. Allow distinct
ordinary graph vertices in one coarse field cell. Assign
each vertex of an ordinary path a permanent position
**before** running the graph. Test two placements.

- Keep the entire path at the neighboring cell $+z$
  relative to its station.
- Fold the path back and forth between that neighboring
  cell and the station cell with unit bonds.

Leave 194 ordinary sites initially per station. Run
192 rounds using the original split, transfer and erasure
tests. Feed only net terminal losses to the field. Check
loss counts against graph inventory after every round
and exact recovery of the core. One reference volume
$Q/4$ per erased vertex, $Q=1/64$ as in U-004a.05.
Measure time in word advances, one unit per round.
The station clock and transfer budget are distinct.
In particular the serial graph trace does not derive a
sustainable physical emission rate. Its ordinary paths
need replenishment. The assigned space is external.

Use both 7- and 19-point stencils from rest. Place
the round's losses at the even update and leave every
odd update empty. Run 384 updates at step $1/2$ on the
CPU, wall 220. Verify the isolation margin. No smoothing
of the input, no random draws, no field initialization.
The graph generates the source file. The field code
does not know the geometry of the ring.

1. Predict mean strength $Q$ then $1.5Q$ at the second
   shape without further calibration. Predict the full
   static vector from the unbounded lattice reference
   summed over terminal addresses. Use a weighted mean
   of the last 192 readings with weights
   $\sin^8(\pi j/192)$, $j=0,\ldots,191$, to reject
   startup and high frequencies. Require scaled vector
   error below 0.3% at each meter, dividing by continuum
   point strength at the same radius from the mean
   collision center. Also compare to the pure inverse
   square with the single U-004a.05 calibration
   $0.00124339240469$ at strength $Q$. Require error
   under 2.5% beyond radius 16. Record finite geometry
   and lattice corrections.
2. Test sensitivity to a **single-cell** change to the
   terminal sequence. In the fixed placement the only
   AC angular frequency is $\pi$ per update, above both
   propagating bands. In the folded placement the new
   harmonic $\pi/2$ should propagate on the 7-point
   grid, but stay local on the 19-point one. Require the
   largest amplitude of the $\pi/2$ potential component
   scaled to the mean point potential, at radii 16 or
   larger, to exceed 1% for folded 7 and stay below
   $10^{-3}$ in all other settings. Use twice the modulus
   of the weighted Fourier coefficient. Check motion of
   the current separately from the mean. A large
   difference between a raw current and its mean matters
   for any instantaneous force prescription.
3. Read sites $r e$ on each signed axis at
   $r=12,18,24,32,40$, plus $(r,r,r)$ at
   $r=8,12,16,20,24$. Use identical meters for all
   comparisons. Compute a shorter-window control using
   the last 128 samples. Check the independent lattice
   reference at quadrature orders 96 and 128. Report
   failures without changing the meters. Check wall
   effects and consistency of the event magnitudes.
4. Separate the lattice artifact from a robust prediction
   about source regularity. This uses a finite supply
   and a tagged graph. The experiment cannot establish
   the substrate's geometry, time scale, replenishment or
   a physical value for the mass of one station.

## Why the clock harmonic matters

Let $x,y,z$ here denote $4\sin^2(k_i/2)$ along each axis.
The negative spatial Laplacian has symbol

$$
\lambda_7=x+y+z,\qquad
\lambda_{19}=x+y+z-(xy+yz+zx)/6 .
$$

The maxima are 12 and $16/3$ by checking the corners of
$[0,4]^3$, since each expression is linear separately in
each variable. For the selected update the frequency
condition is $\lambda=16\sin^2(\omega/2)$. A period-two
input has only its mean and $\omega=\pi$, which requires
$\lambda=16$. A period-four input can also have
$\omega=\pi/2$ at $\lambda=8$.

For the folded path the spatial amplitude at this new
frequency is proportional to

$$
(e^{-ik_z}-1)\sum_i \exp(-ik\cdot x_i),
$$

where $x_i$ denotes the station locations. Take all three
$k_i$ equal with cosine $-1/3$, so $\lambda_7=8$ and
the wave surface is regular. With $w=\exp(-ik_i)$ the
station sum is $(1+w)^2$ for the square and
$(1+w)(1+w+w^2)$ for the hexagon. Both are nonzero.
Continuity and the [resonant energy argument](radiation.md)
then give at least linear growth of field energy under
**indefinite** repetition on the unbounded 7-point grid.
For the 19-point recurrence this harmonic has a uniform
gap from every free wave. The period-two component has
the same property for both grids. The zero-frequency
component has finite energy from rest in three dimensions
since the small-wave-number integral of $1/|k|^2$ is
finite. Thus the folded pattern can change the long-run
energy judgment even when the mean field is accurate.
These conclusions depend on the clock and lattice. They
do not apply to continuous space without a new argument.

## Results

[Build graph histories](ring_field.py) · [Field measurements](analyze_ring.py)

Keep raw histories outside Git in
`experiments/U-004c.01/` on the NAS. The following
commands use a fresh directory. The run reused the
U-004a.05 CPU binary built with these flags.

~~~sh
cd experiments/u004
mountpoint -q /data
export I=/data/universe/experiments/U-004c.01
mkdir "$I"
export PY=../../.venv/bin/python
g++ -x c++ -std=c++17 -O3 -ffp-contract=off -Wall -Wextra -Werror -fopenmp waves.cu -o "$I/host"
"$PY" ring_field.py "$I" square hex
OMP_NUM_THREADS=24 "$PY" ring_field.py "$I" square hex --binary "$I/host"
OPENBLAS_NUM_THREADS=1 "$PY" analyze_ring.py "$I"
~~~

The erasures were detected by differences between actual
vertex sets. The square history contained 152,064 births
and 152,832 erasures. The hexagon had 228,096 births and
229,248 erasures. Net consumption was 768 and 1,152 sites
respectively, over 48 square and 32 hexagon turns. All
checks of the core and of the graph moves passed. Neither
shape had a circulating spatial disturbance of the second
word. They used the zero spatial step and a nonzero phase
count. Generation took 51 s. The eight field histories
took 54 s on the 24-thread CPU, over 149 billion cell
updates. Both GPUs were busy with other workloads.
Wall margins were 14 and 13 updates.

All 280 mean currents, 35 per case, agreed with the
independent stationary lattice sum to within
$1.47\times10^{-11}$ of point strength. The worst change
under quadrature refinement was below $2.3\times10^{-16}$
and shortening the time window changed a mean by less
than $1.7\times10^{-10}$. In each case 28 readings were
at radius at least 16. Below are maxima on these farther
meters. The point error is relative to the earlier
calibration. The harmonic and current RMS columns are
ratios to the continuum potential and current respectively.
RMS measures deviations from the mean with the same window.

| Shape | Placement | Stencil | Mean point error | Potential at $\pi/2$ | Current RMS |
| --- | --- | ---: | ---: | ---: | ---: |
| Square | Fixed | 7 | 0.687% | **0.00468** | 0.250 |
| Square | Fixed | 19 | 0.259% | 1.47e−9 | 0.603 |
| Square | Folded | 7 | 0.570% | 1.957 | 82.45 |
| Square | Folded | 19 | 0.00225% | 3.31e−9 | 1.301 |
| Hexagon | Fixed | 7 | 0.655% | **0.00925** | 0.185 |
| Hexagon | Fixed | 19 | 0.129% | 1.59e−9 | 0.524 |
| Hexagon | Folded | 7 | 0.878% | 0.446 | 16.54 |
| Hexagon | Folded | 19 | 0.284% | 3.42e−9 | 1.205 |

**Two of 24 decisions failed.** Fixed placement on the
7-point grid gave a larger than expected measured harmonic
despite no sustained input at that frequency. Shortening
the window changed the largest harmonic across meters
by up to 0.00449 in those fixed tests. The worst readings
were at $(24,24,24)$ on the square and $(40,0,0)$ on
the hexagon. Abrupt startup can leave slowly decaying free
waves. Large instantaneous currents also occurred on
the 19-point grid. Accurate averages alone do not
justify an instantaneous force on a responsive body.

**Decision.** The measured mean has the right scale in this
preparation. The clock harmonics need a [longer time
test](ring_tail.md) before assigning an emission cost.
The station timing and the prescribed three-dimensional
placement remain assumptions.
