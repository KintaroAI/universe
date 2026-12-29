# U-004c.02 · Is the extra harmonic a startup transient?

[Initial failures](ring_field.md) · [Energy ledger](../u003/current.md)

## Protocol

Repeat the prescribed period-two or period-four drive
indefinitely on the **unbounded** 7-point grid. This
assumes an external stock, extending only the measured
terminal sequence. Use a new algorithm for the impulse
response at selected offsets. A cumulative result for the
first 384 steps must agree with the earlier CPU field
at every recorded time at those sites to within $10^{-10}$
of the point potential. Do not use those measurements
as inputs to the new solution.

1. Derive an exact recurrence in elapsed steps for a
   single spatial offset, without growing a cube.
   Check integer impulse coefficients against direct
   local stepping on a small grid. Include asymmetric
   offsets, one or more zero components, a diagonal
   and sites outside the causal cone.
2. Retain both worst sites from the earlier fixed cases
   and the worst sites from the folded cases, the square
   diagonal 24 and the hexagon diagonal 12. Test both
   drives at the selected sites of each shape. Use lengths
   384, 768, 1536, 3072 and 6144 with the same last-half
   sine-power window and no parameter adjustment.
   Expect the fixed residual to be below $10^{-3}$ at the
   last time and reduced by at least tenfold from 384 at
   each of the original failed sites. For each folded
   case expect the largest harmonic among those sites
   to remain above 1% at the final length.
3. Recover energy by local work at the actual collision
   addresses, including every transient. Check the work
   formula against direct evaluation on the small grid.
   Use initial zero energy. Compare $\mathcal E(2N)$ with
   $\mathcal E(N)$ over the last doubling. Predict a ratio
   in $[0.95,1.05]$ at fixed placement, $[1.9,2.1]$ for
   folded placement. Retain the earlier failed thresholds
   regardless of outcome. Report scales in field units.
4. These tests check time behavior and a fast evaluation
   method. They do not give a microscopic reservoir for
   the work, or establish any universal response of a
   detector to a time-dependent field.
