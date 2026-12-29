# U-004a.09 · Is the trailing error a wave from grid sampling?

[Failed comparison](motion_grid.md#results) · [Grid evolution](waves.md) · [Continuum motion](moving.md)

## Protocol before new histories

Keep the original 19-point evolution, unit propagation
speed and $\tau=1/2$. Test the **frequency** of the
discrepancy in fresh runs. A translating source sampled at
integer sites can excite frequency copies. The analogous
numerical issue in particle-field methods is discussed
[here](https://doi.org/10.1007/s10915-024-02708-w).
Derive the condition for this scalar stencil separately.

1. For propagation along a coordinate axis the spatial
   eigenvalue is $4\sin^2(k/2)$. The first trailing copy
   of the source has angular frequency $|v|(2\pi-k)$.
   Solve
   $\sin(\tau |v|(2\pi-k)/2)=\tau\sin(k/2)$
   on $0<k<\pi$. Keep the predicted value independent
   of recorded readings.
2. Use speeds $-1/4$ and $+1/5$ and the same longitudinal
   degree-seven profile as the failed case. Also test
   degree eleven, made by convolving four more unit boxes.
   Use zero damping. For all four runs use final center
   $(1,3,-2)$, wall 384, steps 520, strength $1/64$ and
   rise time 56. At the final step read every integer
   trailing distance 24 through 120 with a halo for the
   link measurement and filter below. Compare to the
   corresponding continuous profile for each run.
3. Multiply the longitudinal current residual by distance.
   Subtract the mean, taper with a Hann window and locate
   the largest amplitude in $0.5\le k\le2.5$ using an
   8192-point transform. Predict the peak of the original
   shape within 0.10 radians per site of the first copy
   for each speed. Outside that range record a failed
   diagnosis. Report what fraction of the residual has
   this frequency. Check the same equation for a second
   mechanism by reducing the Fourier amplitude of the
   source through its shape.
4. As a targeted control, apply the positive three-site
   average with weight $1/[2(1-\cos 2k)]$ at each offset
   $\pm2$, remainder at the center. Only use it if every
   weight is nonnegative. Apply it to the residual, or
   equivalently to **both** fields. This zeros the gain
   for the predicted spatial frequency. Predict at least
   a fivefold reduction of the tapered amplitude at the
   forecast frequency for this average and separately
   for the wider source. Predict the wider shape reduces
   maximum relative current error over these distances by
   at least a factor of two. No seeds, no fit to the runs.
5. Explore whether a compact pattern translating
   periodically on the lattice could cancel **all** such
   resonances under the same wave equation. Treat this as
   a distinct question about the medium. A numerical
   error in representing a continuum does not by itself
   establish a physical speed limit.
