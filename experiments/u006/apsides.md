# U-006a.03 · Rotation per radial period

[Static predictions](exterior.md) · [Earlier grid trajectories](grid_orbits.md)

## Protocol before integration

Use the full finite-speed Hamiltonian on the conformal,
clock-only, reciprocal and Schwarzschild exteriors.
Keep the same asymptotic mass parameter for all probes.
No central rotation, other multipoles or self force.

1. Integrate in the angular variable between two supplied
   turning radii without inserting the weak expansion
   into the integrand. Use arbitrary precision with a
   change of variable at the endpoints. Compare at
   Mercury's scale, semimajor axis 0.38709927 au and
   eccentricity 0.20563593 from the
   [JPL approximate elements](https://ssd.jpl.nasa.gov/planets/approx_pos.html).
   Treat them as an example of geometric turning radii
   in the chosen coordinates. Quote the anomalous
   advance in arcseconds per century using the Kepler
   period at the same mass. Require agreement with
   the leading expression to 5 parts per million.
   Compare one eccentricity 0.6 case at the same scale.
2. At higher compactness use the two invariant
   frequencies identified in U-006a.02. Compare the
   reciprocal and Schwarzschild near-circular answers
   at fixed $X$ in $0.001,0.01,0.05,0.10,0.14$.
   Estimate the small-eccentricity limit by halving
   perturbations about the matched circle, keeping
   the specific angular momentum fixed. Require strict
   ordering and agreement with the analytic ratio to
   $10^{-7}$. Check the onset of circular instability
   by radial perturbation, exposing any difference
   small enough to be lost with a poor integrator.
3. Check direct Hamilton evolution in time independently
   for at least two compactness values. Measure radial
   period and azimuthal angle from crossings, with a
   convergence check. Require relative error below
   $10^{-7}$ for rotations and period against smooth
   quadrature. Check Newtonian, wrong-ruler and
   conformal controls with the correct slope-dependent
   vacuum law. Preserve any failure.
4. Do not interpret a coordinate-based finite-eccentricity
   comparison as invariant beyond the requested order.
   The numbers for Mercury omit clock transfer, solar
   oblateness, rotation, asteroids and planetary
   interactions. Distinguish total observed precession
   from this central-body test.
