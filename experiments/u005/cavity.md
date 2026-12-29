# U-005c.03 · A clock made of weak field oscillations

[Uniform offsets](shell_units.md) · [Echo clocks](echo_motion.md)

## Protocol before numerical modes

Use the candidate with $A=e^{-U}, B=e^U$, small oscillations
of the same scalar about a prescribed static field and
$c_s=c=1$. Supply two reflecting ends. The supports,
background and reference lengths are explicit inputs.
Ignore the apparatus's own gravity. Measure one-dimensional
longitudinal modes in a thin straight guide with fixed
coordinate cross section. This idealization suppresses
transverse losses. No velocity contraction for these
supported devices.

1. In a constant potential predict frequency scaling as
   $A$ if the measured length is held fixed and $A^2$ for
   fixed coordinate length. Do not insert the time factor
   in an eigenvalue. Check a flat patch and nonzero
   offsets 0.01 and 0.2. Use the spatial and temporal
   action coefficients derived earlier. Include a control
   keeping both coefficients unchanged.
2. In a varying potential, center the apparatus on a
   *proper* midpoint. Put the ends at equal integrated
   ruler distance on either side. Compare radial and
   tangential guides in $U=m/r$. Freeze $m=1$ in length
   units, center radii 8 and 20, measured lengths 1, 2
   and 4. Measure the first three Dirichlet modes. Compare
   the frequencies with the static point reading and with
   a round-trip ray using the actual coordinate endpoints.
3. Predict a mode- and orientation-dependent difference
   from the point law of second order in apparatus length
   for small cavities. Derive the coefficient before
   opening the radius-20 results. Require the change on
   halving length from 2 to 1 to have magnitude ratio
   between 3.5 and 4.5 at 20, and the coefficient to
   predict sign and magnitude of each length-1 discrepancy
   within 3%. Check the numerical order of the eigenvalue
   solver and compare with direct shooting for an
   independent selected case at each radius. Use precision
   sufficient for errors smaller than $10^{-8}$ of the
   corresponding point rate. No random trials.
4. Distinguish the small-apparatus limit from a physical
   atomic clock measurement. In particular state what
   supplied the length constraint. If a loop can supply
   it internally, test the loop separately.

## Prediction for finite length

In the linearized field the longitudinal Dirichlet problem is

$$
-\psi_{xx}=\omega^2 e^{4U(x)}\psi.
$$

The coefficient is fixed by the earlier unit-change test.
Let $ds=B dx$ along the device and let the two ends have
$s=\pm L/2$. Introduce optical distance $dy=B^2 dx$ and
set $\psi=e^{-U}\chi$. The equivalent ordinary eigenproblem
on an optical interval of length $D$ has potential

$$
-\chi_{yy}+V\chi=\omega^2\chi,\qquad
V=U_{yy}+U_y^2=e^{-4U}(U_{xx}-U_x^2).
$$

At the center, $B_s=U_x$ and $B_{ss}=U_{xx}/B$. Hence
$D=\int B\,ds=B_0 L+U_{xx}L^3/(24B_0)+O(L^5)$.
The ray rate relative to a flat cavity is $L/D$. The
eigenvalues differ from $(m\pi/D)^2$ by $V_0$ to leading
order. The linear term in the variation of $V$ about
the optical midpoint averages to zero in the unperturbed
mode. The optical midpoint is shifted from the proper
one by order $L^2$. With derivatives taken in coordinate
distance along the guide at its center,

$$
\frac{\omega_m L}{m\pi A_0}-1 =
 \frac{L^2}{B_0^2}
 \left[-\frac{U_{xx}}{24}+
 \frac{U_{xx}-U_x^2}{2m^2\pi^2}\right]+O(L^4).
$$

Use $U_{xx}=2/r^3, U_x^2=1/r^4$ along the radius and
$U_{xx}=-1/r^3,U_x=0$ across it. In particular the first
mode should have the **opposite** sign to the ray correction
for both geometries at 20. Higher modes should approach
the ray result. Compare modes directly in $x$ without
using the optical potential to generate their frequencies.

## Results

[Dirichlet modes and shooting](cavity_modes.py)

~~~sh
.venv/bin/python -m pip install -r experiments/field-requirements.txt
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiments/u005/cavity_modes.py reserve
~~~

No data files required. Solve with 128, 256 and 512 equal
coordinate intervals. Apply the inverse square root of the
time coefficient to each side of the discrete negative
second derivative and compute the first three symmetric
eigenvalues. Extrapolate frequencies assuming second-order
convergence. Observed orders were 1.9999 to 2.0000.
Changing the extrapolation pair shifted frequencies by
less than $3.7\times10^{-9}$ fractionally. Integration
of the original equation from one end and root finding
on the other end gave agreement to $2.4\times10^{-10}$
for all length-one cases.

The 36 uniform controls agreed to $3.0\times10^{-10}$
in rate. For the original time coefficient, fixed coordinate
length yielded $A^2$ and fixed measured length yielded $A$.
Keeping both field coefficients flat gave unity and $1/A$
respectively. Matching **one** clock rate needs both the
propagation response and a consistent ruler.

At radius 20, the following are fractional differences
from the point law in parts per million.

| Length and direction | Mode 1 | Mode 2 | Mode 3 | Ray |
| --- | ---: | ---: | ---: | ---: |
| 1 radial | +1.750 | −6.633 | −8.186 | −9.428 |
| 2 radial | +7.018 | −26.538 | −32.765 | −37.749 |
| 4 radial | +28.389 | −106.267 | −131.409 | −151.569 |
| 1 tangential | −1.017 | +3.280 | +4.075 | +4.712 |
| 2 tangential | −4.058 | +13.118 | +16.293 | +18.832 |
| 4 tangential | −16.103 | +52.440 | +65.042 | +75.105 |

The length-two to length-one ratios ranged from 3.992
to 4.012 before rounding. The leading coefficient predicted
all six length-one corrections within 0.094%. At radius 8
the worst discrepancy in this diagnostic was 0.52%.
The sign reversal of the fundamental relative to the ray
survived in both orientations.

**Decision.** The field and echo clocks can approach a
common stationary limit. These are ideal guides with
prescribed length, ends and transverse behavior. The
finite-size terms are properties of this apparatus in
this model. Look for a [deformable loop](../u002/loop_action.md)
to supply a length. First check the
[nonlinear inventory](../u004/local_budget.md) of the field.
