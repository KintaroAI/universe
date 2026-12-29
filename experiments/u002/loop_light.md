# U-002c.05 · Can a moving chiral charge stay dark?

[Moment fits](moments.md) · [Free line](crossings.md)

## Protocol before the radiation calculation

Use the actual fitted circle and ellipse and the control
circle $s=0.2$. No further tuning. Compare a stationary
null circle. Add the ordinary vacuum Maxwell equations
with outgoing boundary conditions, no incoming radiation
or other charged current. Use the periodic free line to
evaluate its leading radiation. Ignore electromagnetic
forces on the line when calculating this first correction.
Check far-zone power, which does not require evaluating
a singular field on the line. A literal zero-width charged
line would additionally need a self-energy prescription.

A perpetually repeating isolated finite-energy object
cannot sustain positive cycle-averaged outgoing power
with no source of work. Test this requirement under the
classical identification. This is separate from radiation
by a quantum system in a stationary state.

1. Compare the product form of the angular Fourier
   coefficients with [Babichev and Dokuchaev](https://arxiv.org/pdf/astro-ph/0209329#page=12).
   Derive the normalization for an elementary charge
   in SI units independently. Check the usual slow
   dipole limit as a normalization control.
2. For the analytic test allow arbitrary regular closed
   paths for the chiral solution in its zero-momentum
   frame. Take a nonzero mean magnetic moment. Test
   whether zero radiation enforces a stationary second
   path. Start with a simple generating curve. Try
   repeated covers, intersections and signed charge as
   challenges. Distinguish failure of a single harmonic
   test from absence of **all** harmonics. Explain
   which step depends on thin curves in three dimensions.
3. Compute the first four harmonics. Validate with
   unfactored world-sheet integration at selected
   directions and independent circular Bessel expressions.
   Use an analytic limit for the stationary control.
   Calculate radiated energy per period relative to the
   input rest energy. A positive partial sum is a lower
   bound on power for the unperturbed current. Avoid
   extrapolating a decay time at fixed amplitude.
4. For the angular integrals use product quadrature
   with 80 samples on each curve, 16 Gauss–Legendre polar
   cosines and 32 azimuths, then double each order.
   Require the first-four sum of each radiating case to
   agree to $10^{-6}$ fractionally. At 160 curve samples
   compare modes 1 and 3 with a two-dimensional integral
   over physical time and energy coordinate at directions
   $(1,2,2)/3,(0,1,0),(0,0,1)$.
   Require vector errors below $10^{-8}$ in units of
   $Q_e c$. Use 256 time and 256 spatial samples in
   the unfactored method. Check a double cover of the
   first circle. Expect it to suppress the first
   harmonic and retain higher radiation. Require the
   stationary control below $10^{-18}$ per period at
   both resolutions. Record numerical failures even
   if an analytic result is available.
