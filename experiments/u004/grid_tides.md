# U-004d.05 · Can a conserved grid source produce purely transverse tides?

[Directional grid source](diamond.md) · [Joint metric response](stress_response.md)

## Next protocol

Use the same spatial unit, centered first differences
over ±1, and the earlier seven-point wave evolution
at half-unit time steps. Supply conserved weak
stresses with transverse and longitudinal components.
Keep the continuum metric coefficients fixed.

1. Derive the ratio between the temporal and spatial
   first-difference symbols on the numerical wave cone.
   Separate axial, face diagonal and body diagonal
   propagation. Predict a finite-spacing trace or
   longitudinal error even with exact source conservation.
2. Measure curvature by first differences and by
   geodesic separation. Require convergence under
   three spacing halvings at fixed physical wavelength.
   Predict second-order decay away from symbol zeros.
   Reserve rational oblique normals and a second
   wave stencil.
3. Compare with a matched discrete action and
   identify any extra modes, implicit nonlocal solve
   or loss of stability. Check whether zero-yield
   stresses can still reach the field. If a stable
   construction fails, test a controlled continuum
   limit before widening the emission rule.
4. Keep the stationary crossing and the regular
   axial loop as controls. Separately test whether
   the smoothed weights can be supplied by ordinary
   terminal losses with finite storage. Keep the
   assumed medium, clock and dispatcher explicit.
