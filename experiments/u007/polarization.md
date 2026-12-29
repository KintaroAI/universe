# U-007a.02 · What do separated wave detectors see?

[Ray tests](rays.md) · [Source power](../u004/binary.md)

## Protocol

Use a plane wave of the single scalar about the
quiet state. Keep local metric motion for both
mirrors and light. Ignore external gradients and
other modes. Test the common speed first and carry
a changed scalar speed in the algebra. Compare with
two independent transverse tensor perturbations of
a metric under the same detector assumptions.

1. Derive the tidal response and a freely falling
   coordinate description from independent linear
   calculations. Distinguish a coordinate gradient
   from a measured relative acceleration. Ask if
   changing $g$ can make a trace-free transverse
   response. Predict that the scalar detector array
   has only one independent amplitude for a fixed
   direction in the long-wavelength limit.
2. Integrate outgoing and incoming rays in the
   mirror frame with finite arm length. Derive an
   error bound for using the long-wavelength
   differential response. Test zero frequency, arm
   parallel and perpendicular to propagation, plus
   reserved oblique angles and two actual detector
   arm lengths at frequencies up to 220 Hz. Check
   the cone dependence, common-mode cancellation
   and a tensor control. Require angular responses
   to agree within $10^{-10}$ absolute with
   numerical ray integration.
3. Compare with the published GW170817 pure-mode
   benchmark, stating its sky and phase assumptions.
   Prepare a separate fixed-direction projection
   test using public detector data. Use the known
   optical position and sensor coordinates, without
   inferring antenna responses from the signal.

## Tides

Put $x^0=ct$, $d=c/c_s$, and
$U=F(x^0-d\mathbf n\cdot\mathbf x)$ for unit
propagation direction $\mathbf n$. Around flat
space the metric perturbation has
$h_{00}=2U,\ h_{ij}=2gU\delta_{ij},\ h_{0i}=0$.
The linearized Riemann tensor gives

$$
R_{0i0j}=-\frac12(h_{00,ij}+h_{ij,00})=
               -(g\delta_{ij}+d^2 n_i n_j)F'' .
$$

The relative acceleration of neighboring free
masses is $-c^2 R_{0i0j}\Delta x_j$. Thus there
is equal transverse response in two directions,
of amplitude $g$, and longitudinal response of
amplitude $g+d^2$. For $g=1,d=1$ the relative
amplitudes are 1 and 2. The longitudinal coordinate
gradient of the scalar alone misses the transverse
motion. The conformal case at shared speed is purely
transverse, with equal changes in both directions.

An independent description uses a linear coordinate
transformation with covariant generator
$\xi_\mu=(1,d\mathbf n)\int F$. It sets $h_{0\mu}=0$
and leaves

$$
h_{ij}^{\rm free}=2(g\delta_{ij}+d^2n_i n_j)U.
$$

Freely falling objects initially at rest stay at fixed
spatial coordinates to this order. The two curvature
calculations agree. With $P=\mathbf1-\mathbf n\mathbf n^t$,
the transverse trace-free projection
$P h P-P\,\mathrm{tr}(P h)/2$ vanishes identically.
No choice of the two coefficients gives independent
plus and cross waves.

## Detector response

Use equal orthogonal arms along unit vectors
$\mathbf a,\mathbf b$ and the long-wavelength
limit. The difference of fractional length changes
is

$$
h_D=d^2\left[(\mathbf a\cdot\mathbf n)^2-
             (\mathbf b\cdot\mathbf n)^2\right]U.
$$

The isotropic term cancels. For the usual detector
matrix $D=(\mathbf a\mathbf a^t-\mathbf b\mathbf b^t)/2$,
this is $2d^2(\mathbf n^tD\mathbf n)U$. The sign
and overall scale can be absorbed into an unknown
common amplitude. Equal-arm detectors in this limit
cannot distinguish longitudinal and breathing
patterns, as in [Nishizawa et al.](https://pure.mpg.de/rest/items/item_458017/component/file_458229/content#page=3).
The crucial constraint is the **one real response
vector** across detectors after correcting for
arrival times. Even an arbitrary complicated
scalar waveform has to use this same vector.

### Arm transit correction

In the free coordinates integrate the null condition
along the two unperturbed legs. Let $L$ denote one
arm length and $\mu=d\mathbf a\cdot\mathbf n$.
At frequency $f$ set $z=2\pi fL/c$. For the convention
$e^{2\pi i f t}$ and reception at the beam splitter,
the arm response is $(g+\mu^2)T$ where

$$
T=\frac12\int_0^1\left[
 e^{-iz[2-(1-\mu)x]}+e^{-iz(1+\mu)x}\right]dx.
$$

The integrals are sinc functions with center delays
$(3+\mu)/2$ and $(1+\mu)/2$. After factoring out a
common one-arm light travel time, averaging the first
Taylor term and bounding the remainder gives

$$
|e^{iz}T-1|\le |z\mu|/2+z^2(1+\mu^2)/6.
$$

For $L=3995.15$ m, $f\le220$ Hz and $d=1$ this is
below 0.00933 per arm **transfer factor**. This is
an absolute estimate. Near a differential response
zero it is not a bound on the fractional error of
the difference. A real instrument also contains
optical cavities, feedback and calibration. This
test treats the calibrated differential strain as
an ideal free-mirror response in band.

## Checks and comparison

[Curvature and independent transit integrals](check_polarization.py)

~~~sh
.venv/bin/python experiments/u007/check_polarization.py primary
.venv/bin/python experiments/u007/check_polarization.py reserve
~~~

Two exact directions passed curvature, gauge and
transverse projection checks. A plus-polarized
control survived projection. All 24 primary and
120 reserved transits for 3000 and 3995.15 m
arms agreed with the analytic integrals within
$10^{-34}$ in 35-digit arithmetic. The largest
common-delay-corrected changes were 0.009211 at
shared speed in the primary cases and 0.018053
allowing $d=2$ in the reserved cases.

For GW170817 the [published test of pure polarizations](https://arxiv.org/pdf/1811.00364#page=13)
reported a base-ten log Bayes factor of $23.09\pm0.08$
favoring tensor over scalar at a fixed host position,
with a GR-based phase template. It does not rule out
an arbitrary mixture. A dedicated [inclination study](https://arxiv.org/abs/2010.14538)
also stresses the role of polarization-specific
source modeling.

**Decision.** The single scalar has the restricted
antenna pattern disfavored in that comparison.
Test the cancellation it requires on
[public strain](event.md). The response constraint
itself is independent of any binary energy-loss law.
