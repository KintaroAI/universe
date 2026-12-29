# U-003b.02 · How could local losses draw in ordinary space?

[Count first](emission.md) · [Advection bound](../u004/advection.md) · [Two sources](../u004/pair_review.md)

## Protocol before calculation

An excited mark passes from site to site, consuming one ordinary
site at termination. Assume an undisturbed number density $n_0>0$
and an external clock. Work with mean fields and a prescribed
three-dimensional geometry. Test an additional *transport* rule.
The source changes the local count only. It assigns no distant
velocity or force. Keep probe motion for a separate test.

1. Denote the fractional shortage of ordinary sites by
   $d=(n_0-n)/n_0$. Normalize ordinary number current by $n_0$,
   writing $j$ in units of velocity. Let $s$ be net sites
   consumed per volume per time divided by $n_0$ and include
   only actual consumption. The normalized inward supply in
   a fixed region reduces its shortage. Require this account to
   hold through source turn-on and turn-off.
2. The simplest instantaneous response sends a current down
   the ordinary concentration gradient. Compare a current
   whose **change** responds to the same difference, allowing
   a relaxation rate $\gamma\ge0$. Use the same sign in both.
   Include the wrong sign and zero conductance as failed
   controls. Test a current circulating around a loop.
3. Predict a scalar accumulated from local shortage that
   reconstructs current from rest in the second model. Check
   both the conservation law and an energy identity during
   forcing. Seek conditions for stability, for residual flow
   and for vanishing local shortage after startup.
4. Implement the laws directly on a finite network. Compare
   independent bond updates against a scalar recurrence using
   exact rationals. Test integer-weight paths, cycles and a
   cube with a pulsed source, with and without damping. Reserve
   asymmetric positive weights, two sources of unequal strength,
   open reservoirs and a closed world with sustained forcing.
   Check that dropping a constraint gives a counterexample.
   No random draws. No claim of nonnegative densities at
   arbitrary strength. Reject the reduction on any mismatch.

Use the reduced dynamics for a local lattice experiment only if
it predicts the flux for every tested region, accounts for the
boundary and distinguishes an undamped circulation from the
part of the current created by the source. V-029 will check
the finite algebra separately from the continuum assumptions.

## One possible transport rule

The [count ledger](emission.md) gives the first equation
after smoothing over cells. Supply the second as a hypothesis.

$$
\partial_t d=\nabla\cdot j+s,\qquad
\partial_t j=c_s^2\nabla d-\gamma j.
$$

Here $c_s$ is a speed, $\gamma$ a nonnegative inverse time
and $s$ an inverse time. $j$ is number current divided by
the *reference* density, not necessarily a material velocity.
For moving quanta the mean velocity would be $j/(1-d)$.
A positive shortage draws current toward it. This is a linear
model around the quiet state. It neglects nonlinear advection,
stress anisotropy and changes in the collision rate due to
the loss already incurred.

For $\gamma>0$ the second equation has the form of
[Maxwell–Cattaneo flux relaxation](https://doi.org/10.1515/jnet-2021-0078).
The application to quanta of space is hypothetical. Ordinary
instantaneous diffusion $j=D\nabla d$ would give
$\partial_t d=D\Delta d+s$ with acceleration of the current
omitted. A steady measurement cannot distinguish the two when
$D=c_s^2/\gamma$. Diffusion of a point pulse in an unbounded
continuum reaches every finite radius at all positive times,
as one can verify with the Gaussian kernel. This makes it a
poor model of a finite signal cone. A wrong sign increases
rather than decreases an initial contrast in the two-cell test.

### Current from a memory at each site

Start from rest. Store a scalar $P$ by the local rule
$\partial_t P=c_s^2d-\gamma P$, with $P=0$ initially.
Subtracting the two current equations gives
$\partial_t(j-\nabla P)=-\gamma(j-\nabla P)$.
Consequently $j=\nabla P$ and

$$
\partial_t^2P+\gamma\partial_tP=c_s^2(\Delta P+s).
$$

The acceleration of a probe has not entered either equation.
$P$ has units of area per time. With $\gamma=0$ it is the
time integral of the local shortage multiplied by $c_s^2$.
A **stationary current can persist with zero ongoing local
shortage**. In an infinite region, once transients have left,
$\Delta P=-s$ and $d=\gamma P/c_s^2$ for a static solution
with vanishing fields far away. An undamped initial circulation
can persist too. The scalar alone misses it. These distinctions
matter for a clock sensing a present density, a local current,
or a memory of density.

Integrating over a fixed region with outward normal $\nu$ gives

$$
\frac{d}{dt}\int d\,dV=\int s\,dV+\oint j\cdot\nu\,dA .
$$

A closed universe with positive sustained loss and no other
births cannot be stationary. On a finite domain of volume $V$
and constant positive integrated sink $Q$, even uniformly
distributing the loss would use up a full initial supply in
$V/Q$ if no sites entered. A stationary exterior presumes a
reservoir or an approximation over a finite time. Any model
with an expanding background must redo this subtraction.

An independent stability diagnostic follows by multiplying
the equations by $c_s^2d$ and $j$ respectively.

$$
\partial_t\frac{c_s^2d^2+|j|^2}{2}
=c_s^2\nabla\cdot(d j)+c_s^2 d s-\gamma |j|^2.
$$

This positive quadratic form in unforced closed evolution is
nonincreasing. The source can supply work, and damping removes
it. No conversion to joules or energy account for a proton has
been derived.

## Discrete control and reduction

Use unit cells, symmetric positive link weights $a_{ij}$ with
dimensions of inverse length squared, and signed outward
current $f_{ij}=-f_{ji}$ in units of reference inventory per
time. One step lasts $\tau$. Superscripts $+,-$ on $d$ denote
the half steps after and before integer $n$. Reservoir vertices
have prescribed $d=P=0$. On the other vertices,

$$
\begin{aligned}
d_i^+ &= d_i^-+\tau(\sum_j f_{ij}^n+s_i^n),\\
m f_{ij}^{n+1} &= l f_{ij}^n+
       \tau c_s^2 a_{ij}(d_j^+-d_i^+),\\
m P_i^{n+1} &= l P_i^n+\tau c_s^2 d_i^+,\\
m &=1+\gamma\tau/2,\qquad l=1-\gamma\tau/2 .
\end{aligned}
$$

A sum over any region cancels all internal transports in pairs.
The edge excess $f_{ij}^n-a_{ij}(P_j^n-P_i^n)$ is multiplied by
$l/m$ on every step. If it vanishes initially, eliminating $d$
gives an exact two-time-level implementation,

$$
m P_i^{n+1}=2 P_i^n-l P_i^{n-1}
 + \tau^2 c_s^2\left[\sum_j a_{ij}(P_j^n-P_i^n)+s_i^n\right].
$$

Rest before the first input means $P^{-1}=P^0=0$. There is
no supplied spatial dependence outside the source. Freezing
the old state across the step is important. Sequential in-place
neighbor updates describe another process.

### A stability check that includes work

Let $\Vert f\Vert_a^2=\sum_{\{i,j\}} f_{ij}^2/a_{ij}$, counting
each undirected link once. Use the ordinary site inner product
on nonreservoir cells. With $f=f^n$ and $F=f^{n+1}$ define

$$
E_n=\tfrac12\left(\Vert f\Vert_a^2+c_s^2\langle d^-,d^+\rangle\right).
$$

Multiply the link change by $(F+f)/(2a_{ij})$. The link
gradient work cancels the divergence work in
$c_s^2\langle d^+,d^{n+3/2}-d^-\rangle/2$ when summed.

$$
E_{n+1}-E_n=\tau\left[
  c_s^2\langle d^+,(s^{n+1}+s^n)/2\rangle
  -\gamma\Vert (F+f)/2\Vert_a^2\right].
$$

For zero input, the energy is positive definite if
$c_s^2\tau^2\max_i\sum_j a_{ij}<2$. Indeed the site product
is the squared mean minus the squared half difference.
The squared difference is at most
$2\tau^2(\max_i\sum_j a_{ij})\Vert f\Vert_a^2$ by
Cauchy–Schwarz and double counting. This sufficient step
condition controls growth of the current and shortage. It
does not force them to decay, guarantee microscopic positivity,
or fix a physical clock.

### Results

The [rational replay](check_current.py) compared individual
edge changes and every nonempty subset with a separate dense
stencil. Six initial and eight reserved runs gave 9,510 and
4,086 cut checks and 90 and 234 work checks respectively. All
matched exactly. The closed weighted graph accumulated the
full two-source loss, the reservoir reduced it and an initial
cycle current remained invisible to the scalar. Its amplitude
stayed constant for zero damping and decayed for the chosen
positive damping. Two-cell checks distinguished the current
signs, a blocked link and an unstable diffusion step.

[V-029 in Lean](../../verification/Universe/Current.lean)
checks edge excess, its evolution over arbitrary finite input
lists, persistence of a matched state, the scalar update from
two consecutive inputs and the work equality on one link.
Variables are rational. The reduction assumes fixed weights
and the specified discretization. The reservoir convention,
stability proof and continuum argument are written separately.

~~~sh
python3 experiments/u003/check_current.py small
python3 experiments/u003/check_current.py reserve
.venv/bin/python tools/verify.py
~~~

No random draws or stored data. Proceed with zero initial excess,
test the scalar and the current separately, and challenge the
result by switching off the source before a signal can arrive.
