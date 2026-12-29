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
