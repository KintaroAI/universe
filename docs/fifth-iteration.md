# Can a wrapped source make space flow inward?

[Original concept](https://kintaroai.com/blog/2026/02/06/universe-2.0-concept/) · [Research plan](../RESEARCH_PLAN.md#inverse-problem--a-proton-as-input) · [Experiment log](../RESEARCH_LOG.md)

**A prepared loop can repeatedly remove ordinary sites and drive an inverse-square mean current.** To turn that current into gravity we still have to supply dynamics for the medium, a rule for how matter responds, and information about motion and stress. Counting the same number of removals per proton fails even for ordinary materials.

## Work backwards from the field

A [pulse](../experiments/u003/emission.md) travels outward as a change to an existing site. A terminal collision merges two sites. Creating an extra site at launch would cancel that loss. In a stationary, isotropic three-dimensional medium, conservation spreads the replenishing current over area $4\pi r^2$. For total volume loss $Q$ per unit time,

$$
j_r=-\frac{Q}{4\pi r^2},\qquad a_r=\kappa j_r,\qquad
\frac{Q}{M}=\frac{4\pi G}{\kappa}.
$$

The first relation follows from balance. The second supplies a [probe response](../experiments/u004/response.md). Simply [riding the flow](../experiments/u004/advection.md) fails. The last relation is the normalization required by Newtonian gravity. The measured field constrains a product, leaving the microscopic rate open.

With reciprocal forces, one fixed rate per proton predicts a **13.2%** relative difference in free fall for the titanium and platinum alloys. [MICROSCOPE](https://arxiv.org/abs/2209.15488) found agreement at the scale of parts in $10^{15}$. Even [two fixed nucleon weights](../experiments/u004/composition.md) fail across materials. A viable source must account for [binding energy and internal stresses](../experiments/u004/binding.md).

## Build a source

Two patterns circulate in opposite directions on a [closed loop](../experiments/u002/crossings.md). Their crossings specify how many pulses to send. A [prepared graph](../experiments/u002/crossing_graph.md) can execute the rule with the original split and merge operations. After two turns the three cores returned to their initial configurations while the surroundings lost 32, 40 and 72 sites respectively. The schedule, finite supply of sites and placement in space were provided.

![Measured current follows the inverse-square curve. The largest full vector error among the distant probes is 0.878 percent.](crossing-field.png)

The [wave simulation](../experiments/u004/ring_field.md) measured 280 mean currents. The figure shows the 224 at least 16 grid units away, across two shapes, two placements and two grids. The comparison uses the earlier calibration. Two harmonic tests failed. [Startup waves](../experiments/u004/ring_tail.md) explain those misses, and one folded source produced fluctuations over 82 times the predicted mean strength. The averages alone cannot establish stable orbits.

A [simple charged loop](../experiments/u002/moments.md) also struggles to account for the proton magnetic moment. A [moving fit](../experiments/u002/loop_light.md) radiates rapidly. [Opposing charge streams](../experiments/u002/opposite_streams.md) require extra structure. No calculation here predicts a proton's mass, charge and size from the graph.

## Test the simplest gravitational response

One scalar field can match [weak static tests](../experiments/u006/exterior.md) with a suitable clock and ruler rule. That branch fails [self-gravity](../experiments/u004/inertia.md) and [moving-source](../experiments/u004/moving_metric.md) tests. Its [circular binary](../experiments/u004/binary.md) radiates one sixth of the leading power predicted by general relativity.

![Normalized residuals for GW170817 in orange against nearby control times in blue. The first scalar residual falls short of six and the second exceeds it.](detector-residuals.png)

For [GW170817](https://gwosc.org/eventapi/html/O1_O2-Preliminary/GW170817/v2/), the [three-detector comparison](../experiments/u007/event.md) asks how much strain the proposed polarization cannot explain at the optical sky position. Blue points show 115 control times. The primary scalar residual of 5.42 missed the threshold of 6. The reserved band gave 6.20. The lower rows reuse data. A [phase-independent test](../experiments/u007/track.md) was inconclusive. A [correlation test](../experiments/u007/correlation.md) favored the tensor response on the same event. These diagnostics depend on filtering, calibration and the chosen sky position.

## What the loop needs to carry

Consider a tiny cloud of freely falling test bodies initially at rest relative to each other. Measure its volume $V$ using local proper time. With energy density $\epsilon$ and principal pressures $p_i$ in that frame the target is

$$
-\frac{V''(0)}{V(0)}=\frac{4\pi G}{c^2}\left(\epsilon+\sum_i p_i\right).
$$

Assuming a smooth spacetime and geodesic motion, imposing this in every frame is the [known volume formulation of Einstein's equation](https://arxiv.org/abs/gr-qc/0103044) with zero cosmological constant. Our [derivation and checks](../experiments/u003/focusing.md) show why one invariant deletion count fails. A moving cloud can require a different answer even at the same event. Physical volume and the number of graph sites still need a dynamical connection.

The two [crossing directions](../experiments/u002/observer_marks.md) already contain enough information to assign the required energy, momentum and stress in this model. Even a crossing that removes zero sites can carry tension. Distributing these quantities over [neighboring grid points](../experiments/u004/diamond.md) preserved all four conservation equations exactly in four test histories. Point placement failed. The integer weights needed by this construction still require a physical supply mechanism.

**Next test · [U-004d.05](../experiments/u004/grid_tides.md)**

Propagate those conserved sources. Measure whether unwanted longitudinal and trace components of the tide shrink as the spacing is halved. Keep the same coupling throughout. A failure to converge would break the connection between this grid rule and the continuum target.

## Reproduce the figures

Follow the [field](../experiments/u004/ring_field.md) and [event](../experiments/u007/event.md) runs to generate the two experiment directories. From the repository root with Matplotlib 3.11.2 in the experiment environment, run

```sh
.venv/bin/python docs/plot_fifth.py /data/universe/experiments
```

The [plot script](plot_fifth.py) reads the saved histories. Large arrays and strain files remain outside Git. See the [verification guide](../verification/README.md) for the separate formal and numerical checks.
