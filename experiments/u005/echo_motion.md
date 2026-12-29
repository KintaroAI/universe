# U-005c.02 · Can a clock made of moving signals supply the missing velocity law?

[Constant background](shell_units.md) · [Earlier speed budget](../../docs/derivations.md#can-the-same-microscopic-motion-explain-clocks-and-mass)

## Protocol

Adopt a uniform patch in its measured units. Supply straight
rays at speed $c$ and devices with mirrors moving together
at constant velocity $v$. Ignore size compared with the
background variation scale. Vary $A,B$ only between patches.
Do not feed the target clock rate to the collision solver.

1. Assign moving lengths along and transverse to $v$
   unknown positive factors relative to the same devices
   at rest. Demand that a longitudinal echo and an equal
   transverse echo keep the same rate, plus reciprocity
   of transverse measurements in exchanged inertial frames.
   Assume symmetry under reversal. Predict this fixes
   both factors. Check the case without reciprocity and
   uncontracted control devices.
2. Solve successive ray intersections with moving targets
   along closed polygonal paths. Predict the same
   fractional rate for arbitrary orientations and
   opposite senses. Use at least three nonparallel paths,
   both velocity signs, a tilted direction, a repeated
   mirror, and speeds from zero through 0.9 in units
   of $c$. Include an open path for asymmetry and
   an added coordinate-time delay as negative controls.
   Reject if a closed path differs by more than
   $10^{-10}$ from the forecast. Test two different
   background unit changes.
3. **Additional action hypothesis.** Let a freely moving
   device accumulate the same action per completed cycle
   as at rest. Derive the allowed higher-velocity terms,
   energy and momentum. Compare to the speed budget in
   the PDF and the [stored ion comparison](https://doi.org/10.1103/PhysRevLett.113.120405).
   Check which assumptions would force the limiting speed
   in the action to equal the signal speed.
4. Separate a postulated moving-ruler response from a
   prediction of the event solver. No assertion of
   spontaneous mirror formation or all clocks being
   equivalent. Then test actual field modes in an
   inhomogeneous, prescribed background.

## Echo balance

In the rest patch let $\beta=v/c$, with
$\Gamma=(1-\beta^2)^{-1/2}$. For equal reference arms
of length $L$, write their *moving* lengths as
$lL$ parallel to motion and $bL$ across it. Chase and
return along the first arm give $2\Gamma^2 l L/c$.
The Pythagorean crossing along the second gives
$2\Gamma b L/c$. Direction-independent response thus
requires $l=b/\Gamma$. To fix the remaining factor,
assume the same reciprocal transverse comparison in
both frames, so $b(v)b(-v)=1$. Reversal symmetry then
gives $b=1$, $l=1/\Gamma$.

This uses a physical assumption about moving standards.
Two differently oriented arms alone cannot establish it.
Taking $b=2$ and $l=2/\Gamma$ passes the equal-period
test at the chosen speed and changes both clock readings.

### A general closed route

On a leg with rest displacement $d$ and longitudinal
component $d_\parallel$, the target starts at separation
$D$ obtained by shortening only the parallel component.
Solve $|D+\mathbf v t|=ct$. The positive root is

$$
t=\frac{\Gamma}{c}(|d|+\beta d_\parallel).
$$

The second term cancels for a closed route even when
there are many legs. An external observer measures
a total interval $\Gamma L_{\rm path}/(A c)$,
where the speed used in $\Gamma$ is the local speed
$B|\dot x|/A$. This is consistent with the
[earlier velocity variance](../../docs/derivations.md#a-clock-needs-a-physical-process)
when signals have a common speed, the mean vector is the
clock velocity and rate is proportional to the dispersion.
Here a repeat event gives that rate directly for selected
clocks.

## Action per circuit

Assign a fixed action per completed circuit, with a
negative sign in the free Lagrangian. If the magnitude per
reference second at rest is $E_0$, the slow kinetic mass
is $E_0/c^2$ by expansion. Thus the previous assumption
about the ratio of rest energy to mass follows **if** the
clock controls the action this way. With $m=E_0/c^2$,

$$
L=-m c^2 A\sqrt{1-\frac{B^2|\dot x|^2}{A^2c^2}},
\quad
\mathbf p=m\Gamma(B^2/A)\dot x,
\quad E=A\Gamma mc^2.
$$

It follows that $(E/A)^2=m^2 c^4+|\mathbf p|^2c^2/B^2$.
The action scale remains an input. Its limiting speed in
local units has to be the speed of these clocks' rays
to reproduce the cycle law. Identification with the speed
of the disturbance field needs a further hypothesis that
it supplies those same rays.

## Tests

[Intersections by bracketing, calibrated lengths and action checks](check_echo_motion.py)

~~~sh
.venv/bin/python experiments/u005/check_echo_motion.py simple
.venv/bin/python experiments/u005/check_echo_motion.py reserve
~~~

The solver first measured the length adjustment required
by two echoes, using straight propagation and moving
targets. It then predicted rates on 420 closed routes
including reversed orderings. The largest absolute
fractional error was $1.34\times10^{-15}$. At $\beta=0.6$
the open legs took 2 and 0.5 time units for a unit arm
and unit signal speed. A fixed delay of 0.1 coordinate
time unit per reflection changed the normalized rate
from 0.8 to 0.814815. Rigid coordinate arms also failed.

For the [stored-ion benchmark](https://arxiv.org/abs/1409.7951)
at $\beta=0.338$, the predicted clock factor is 0.9411461.
The experiment tests $\Gamma\sqrt{1-\beta^2}$ to within
$2.3\times10^{-9}$. Replacing the clock factor by only the
first two terms $1-\beta^2/2$ would give a discrepancy
of 0.00184 in that combination. This is a kinematic
comparison. We did not model the ion's internal dynamics
or infer that a lattice provides exact boost symmetry.

**Decision.** Use the circuit action as a specified
relativistic probe branch. Test whether an actual
[field mode](cavity.md) in the proposed scalar background
has a consistent clock rate. Also look for a way to
supply the ruler response by a deformable closed core.
