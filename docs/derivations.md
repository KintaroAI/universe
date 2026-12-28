# What follows from the proposed rules?

[Research objective](../README.md) · [Universe 2.0 Concept](https://kintaroai.com/blog/2026/02/06/universe-2.0-concept/)

These notes adapt *Universe-2.0-Chat.pdf* (December 28, 2026). The page numbers
refer to that transcript. Each calculation starts by stating the extra
assumptions it needs. A calculation that starts from a known physical law
tells us what to look for in a simulation. It leaves the underlying mechanism
open.

## Does producing more space make two points recede?

*Pages 5–6, 10–11 · U-001*

With one successful event per update, let $p$ be the probability that the
event is a split. Provided a merge is possible, the expected change in node
count is

$$
\mathbb E[\Delta N] = p - (1-p) = 2p-1.
$$

This says nothing yet about expansion. Even the dependence of $N$ on time
depends on how we schedule events. For example, if each node initiates
events at a constant rate $\lambda$ and each event succeeds, the mean obeys
$d\langle N\rangle/dt = \lambda(2p-1)\langle N\rangle$ away from the
one-node boundary. A fixed number of events per unit time gives linear
growth instead. Rates per node and per neighboring pair also count different
numbers of opportunities.

**A counterexample.** Attach a new node by one link and keep all existing
links. No shortest path between old nodes needs to pass through the new
dead end. Contracting a link during a merge can only preserve or shorten
the old paths. Even a rapidly growing graph of this kind cannot separate
passive markers that stay on the old nodes and follow contractions.

The [first simulation](../experiments/u001/README.md) tests this against a
split that redistributes a link. To look for a common scale factor later,
compare $D_{ij}(t)/D_{ij}(0)$ for many marked pairs at different initial
separations. If they share a factor $a(t)$, then $\dot D=H(t)D$ with
$H=\dot a/a$. The evidence would be the common factor measured from the
pairs. Establishing accelerated expansion also requires $\ddot a>0$ with a
physically justified clock.

## Can an hourglass explain gravitational acceleration?

*Pages 2–5, 8–9, 12–14 · U-003 and U-004*

The hourglass gives a way to get acceleration from constant throughput.
Let $Q_V>0$ be the volume leaving per unit time, $h$ the height of a level
surface, and $A(h)$ the horizontal area. Since $dV/dh=A(h)$,

$$
\dot h=-\frac{Q_V}{A(h)},\qquad
\ddot h=-\frac{Q_V^2 A'(h)}{A(h)^3}.
$$

If $A(h)=C h^s$, then $\ddot h=-(sQ_V^2/C^2)h^{-2s-1}$. A cone has
$s=2$ and gives $h^{-5}$ in magnitude. An inverse-square acceleration
requires $s=1/2$ within this family. Its funnel radius grows as $h^{1/4}$.
The shape determines the exponent.

### Two different meanings of constant flow

For a steady spherical inflow in three dimensions, write $r$ for radius,
$u>0$ for inward speed and $n$ for quanta per physical volume. In a region
with Euclidean shell areas the inward fluxes are

$$
Q_V=4\pi r^2 u,\qquad Q_N=4\pi r^2 n u.
$$

$Q_V$ counts volume per time and $Q_N$ counts quanta per time. A rate that
is steady at one radius can still vary between radii. In a steady state,
$Q_N$ is constant across shells only if there is no net creation or
destruction in the intervening region.

For a tracer carried by the flow, $\dot r=-u(r)$ gives
$a_r=\ddot r=u\,du/dr$. With constant $Q_V$ we get

$$
u=\frac{Q_V}{4\pi r^2},\qquad
a_r=-2\left(\frac{Q_V}{4\pi}\right)^2 r^{-5}.
$$

This rules out the simplest constant-volume sink as an explanation of
inverse-square acceleration for such tracers. A pair of self-sustaining
formations may move differently. Track their separation directly.

### Working backward from gravity

Use the Newtonian exterior acceleration as a **benchmark**. Integrate
$u\,du/dr=-GM/r^2$ with $u\to0$ at infinity for an isolated source of
mass $M$. This yields $u=\sqrt{2GM/r}$. This speed also appears in
[Hamilton and Lisle’s river coordinates](https://arxiv.org/abs/gr-qc/0411060).
A coordinate description alone cannot establish that a physical fluid exists.

There are at least two ways to reconcile that speed with the flux equations.

**Conserve quanta across shells.** Constant $Q_N$ requires
$n(r)=Q_N/(4\pi\sqrt{2GM}\,r^{3/2})$. If we additionally assume
$Q_N=kM$, then

$$
n(r)=\frac{k}{4\pi\sqrt{2G}}\sqrt{\frac{M}{r^3}}.
$$

**Keep the volume per quantum fixed.** With uniform $n$, the difference
between incoming and outgoing volume flux in each thin shell gives a local
consumption rate per unit volume

$$
S(r)=\frac{1}{4\pi r^2}\frac{dQ_V}{dr}
    =\frac{3}{2}\sqrt{\frac{2GM}{r^3}}.
$$

Both cases require $Q_V=4\pi\sqrt{2GM}\,r^{3/2}$. The distinction is
visible in the **number** of quanta crossing each surface. Here is what
happens when the radius increases from $r$ to $4r$.

| Hypothesis | Inward speed | Volume per time | Quanta per volume | Quanta per time |
| --- | ---: | ---: | ---: | ---: |
| Conserved quantum flux | × 1/2 | × 8 | × 1/8 | × 1 |
| Fixed volume per quantum | × 1/2 | × 8 | × 1 | × 8 |

We obtained these powers by working backward from gravity. A simulation
must produce them independently for either mechanism to explain the target.

[Visser’s acoustic analogy, p. 15](https://arxiv.org/pdf/gr-qc/9712010#page=15)
has the same density exponent. Its effective metric differs from the
Schwarzschild metric by a position-dependent factor, which matters when
comparing clocks and rulers.

**How to distinguish the cases.** Define shell volume independently of
quantum count before estimating $n$. Track net inward crossings, births,
mergers and accumulation separately. For a fixed shell between $r_1$ and
$r_2$, with $r_2>r_1$, conservation of the count requires

$$
\frac{dN_{\rm shell}}{dt}
=Q_N(r_2)-Q_N(r_1)+R_{\rm split}-R_{\rm merge}.
$$

Specify how to track a crossing during a rewrite. Compare to a matched
region without a formation. A density falling to zero at infinity cannot
also represent a homogeneous vacuum of nonzero density. Look for the
range where the isolated-source approximation breaks down.

### What does a falling sphere measure?

A thin spherical shell of Newtonian test particles initially at rest around
a central mass encloses volume $V=4\pi r^3/3$. At release, $\dot r=0$ and
$\ddot r=-GM/r^2$, hence

$$
\ddot V(0)=4\pi r^2\ddot r=-4\pi GM.
$$

This is a volume **acceleration** with units of volume per time squared.
It cannot be equated directly to a rate of consumption. The local
[freely falling ball in general relativity](https://math.ucr.edu/home/baez/einstein/node3.html)
is a different experiment. It probes the stress and energy density at its
center. In vacuum with zero cosmological constant, an infinitesimal ball
initially at relative rest can distort while its initial volume acceleration
vanishes.

## Can the same microscopic motion explain clocks and mass?

*Pages 1, 6–8, 10–11 · U-002 and U-005*

A sphere of velocities of magnitude $c$ has area $4\pi c^2$ in velocity
space. Replacing $c^2$ by that area divided by $4\pi$ in $E_0=Mc^2$ is an
identity. The more useful question is what the distribution of directions
on this sphere tells us.

### A clock needs a physical process

Suppose microscopic velocities $\mathbf w$ all have magnitude $c$. Define
the drift speed $v=\lVert\langle\mathbf w\rangle\rVert$ and the root mean
square fluctuation $\sigma$ about that drift. The variance identity gives

$$
\sigma^2=\left\langle\lVert\mathbf w-\langle\mathbf w\rangle\rVert^2\right\rangle
=c^2-v^2.
$$

**If** an internal clock ticks at a rate proportional to $\sigma$, its
relative rate would be $\sigma/c=\sqrt{1-v^2/c^2}$. The missing step is to
show that distinct clocks made from the rules actually tick that way.
Count repeated internal events directly. Measure propagation speed with
independent disturbances. Test for a preferred direction or rest frame
and compare [moving clocks](https://www.einstein-online.info/en/spotlight/light-clocks-time-dilation/)
from both observers’ perspectives.

For a clock held fixed outside a spherical, nonrotating source, substituting
the river speed for $v$ gives the [Schwarzschild clock ratio](https://jila.colorado.edu/~ajsh/courses/bh/schwp.html)
relative to a clock at infinity,

$$
\frac{d\tau}{dt}=\sqrt{1-\frac{2GM}{rc^2}},\qquad r>2GM/c^2.
$$

This agreement uses two assumptions already discussed. A stronger test
would predict the clock ratio from measured internal events after fixing
the source strength from trajectories. Only one family of freely falling
observers follows a particular river velocity at each event. Two freely
falling clocks can meet with different velocities.

### A direction distribution can carry invariant mass

For comparison, take a collection of photons with energies $E_i$ and
unit directions $\mathbf e_i$. Write $E=\sum_i E_i$ and
$\bar{\mathbf e}=\sum_i E_i\mathbf e_i/E$. Using
[relativistic energy and momentum](https://www2.oberlin.edu/physics/dstyer/Modern/Assignments/SampleSolutions03.pdf#page=2),
$\mathbf p=E\bar{\mathbf e}/c$ and $M^2c^4=E^2-c^2\lVert\mathbf p\rVert^2$
give

$$
Mc^2=E\sqrt{1-\lVert\bar{\mathbf e}\rVert^2}.
$$

Two equal-energy photons separated by angle $\theta$ have
$Mc^2/E=\sin(\theta/2)$. Parallel motion gives zero invariant mass,
opposite motion gives $E/c^2$. The example already assumes relativistic
kinematics. To recover it from the model, identify independently conserved
quantities in collisions, measure inertia and signal speed, then compare
rest energy and momentum across different moving formations.

## Independent checks

*Pages 10–11 · U-004 through U-007*

- **Orbits.** After calibrating $GM$ once from weak-field radial motion,
  compare nearly circular test-body orbits with $T^2=4\pi^2 r^3/(GM)$.
  A single bound trajectory tells us little about the period law.
- **Lensing.** For a distant source and observer in the weak field of an
  isolated point mass, compare the deflection of a traveling disturbance
  with the [leading prediction](https://web.physics.ucsb.edu/~phys236/Physics_236/Lecture_Notes_files/lecture15_grav_lensing.pdf#page=1)
  $\alpha\simeq4GM/(bc^2)$ at impact parameter $b$. Use the same $GM$
  and independently measured $c$.
- **Antimatter.** The article considers antimatter as a possible source
  of space. [ALPHA observed antihydrogen falling toward Earth](https://home.cern/alpha-experiment-at-cern-observes-the-influence-of-gravity-on-antimatter/).
  Any such extension must explain this response. The experiment probes how
  antihydrogen falls, leaving the field it generates a separate question.
