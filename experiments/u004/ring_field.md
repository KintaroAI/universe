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
