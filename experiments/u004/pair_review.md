# U-004a.02 · Can one steady current carry probes around two sinks?

[Flow convention](../../docs/derivations.md#two-different-meanings-of-constant-flow) · [Motion test](../../RESEARCH_PLAN.md#from-geometry-to-physical-laws)

**There is a place between the outer boundary and the two cores
where a steady sink model misses at least half the local tidal
strength.** This concerns the change of acceleration with position.
It assumes one velocity for both the current of ordinary space
and the motion of passive probes. Require steady density, positive
and continuous wherever the current stops, with no net production
there. The discrepancy survives arbitrary rotation and interior
asymmetry under the inward boundary conditions below.

For an exact match the midpoint would instead have to **produce**
ordinary space. Simply adding rotation to the inflow would also
require a definite minimum spin. Start with the short
[midpoint argument](#what-the-midpoint-requires). The
[boundary argument](#why-a-zero-is-forced) removes the symmetry
assumption. The [error estimate](#how-close-can-the-tides-get)
shows that this failure survives approximate matching.

## Protocol before checks

Use a prepared Euclidean three-dimensional region, two identical
stationary emitters at opposite points of an axis and a shared
external time. Compare the acceleration of probes carried at the
local velocity with the sum of the two Newtonian accelerations.
Allow any steady density positive near the midpoint. Try allowing
rotation or breaking reflection symmetry before changing how probes
move. Distinguish a region of pure net consumption from one where
space can also be produced. No random draws or fitted parameters.

1. Derive the necessary first-order equation at a stagnation point.
   Predict that a symmetric velocity gradient there fails, as does
   a gradient commuting with a reflection in a plane containing
   the axis. Look for a real spinning counterexample to an unrestricted
   claim. Use the separation half-length and midpoint tidal strength
   as units. Check signs with exact rational arithmetic.
2. Test whether net consumption can coexist with a stream directed
   toward the nearer center along the axis. Reserve unrestricted
   interior asymmetry with inward boundary data as a separate case.
   Check the tidal matrix from direct differentiation and use an
   independent algebraic consistency check on a general real matrix.
3. Challenge any obstruction by removing an assumption. Reserve
   a pair with unequal strengths at different distances from its
   balance point, a slight splitting of the two transverse tides,
   and time dependence for independent checks. Claims must specify
   whether they concern just the linearization or an entire region.

Any consistent real counterexample satisfying the given hypotheses
rejects that obstruction. Inconsistent premises or a solver returning
unknown make the corresponding test inconclusive. The continuum
assumptions are deliberate inputs. These tests do not use simulation
updates as physical time or claim an emergent geometry.

### Additional error tests registered before computation

At the balance point let $k$ be the magnitude of a transverse
tidal eigenvalue. For a stagnation point with positive determinant
of the velocity gradient and a steady sink, predict that the
spectral norm error of the acceleration gradient is at least $k$.
Seek an equality example. Test the whole matrix of derivatives
in all three directions. For a point away from balance
try a weaker bound of one third of the largest absolute tidal
eigenvalue, assuming a nonzero symmetric target of trace zero.
Reserve exact checks at the two thresholds. Separate the written
arguments from the algebra the program can check.

### Additional controls before the reserved checks

The local solver accepted both signs of the spinning root and
rejected an exact tide with nonnegative determinant and nonpositive
divergence. Test the direction of the boundary count on the sum
of two ordinary compact sink flows. Also check a time-varying flow
with unit density. Predict that time dependence allows a transient
match, but for zero initial velocity at balance and a nonnegative
axial derivative the material volume factor exceeds one at
$\pi/\sqrt{k}$ if a smooth exact match lasts that long.
Check the initially unrestricted matrix and the first transverse
half-period in the same time units.

### Stronger bound to challenge

The reserved controls passed. The one-third scalar inequality
alone leaves an important gap. When approximating a general tide,
the axial root of the largest positive eigenvalue may be negative
if both remaining roots are real. The sign of the determinant
alone cannot choose that root. Before checking the revised
argument, predict that the stronger one-half bound in fact holds
for every nonzero real symmetric trace-free target in three
dimensions. Test both axial signs separately. Reserve a singular
velocity gradient, a nonnormal two-by-two block and a target
with nonzero trace to test scope. Keep the threshold example.

## What the midpoint requires

Hold two sources of strength $\mu=GM>0$ at $\pm d e_x$. Ignore
all other interactions and any apparatus holding them apart.
Compare to the [Newtonian benchmark](https://sites.pitt.edu/~jdnorton/teaching/2682_confirmation/2017/pdf/Principia_fragments/Principia_Bk3_to_Prop_15.pdf#page=15)
in [modern vector notation](https://openstax.org/books/university-physics-volume-1/pages/13-1-newtons-law-of-universal-gravitation).
Write $r_i$ for displacement from source $i$, $u_i$ for its unit
direction and $T$ for the spatial derivative of the acceleration.

$$
g=-\sum_i\frac{\mu r_i}{|r_i|^3},
\qquad T=Dg=\sum_i\frac{\mu}{|r_i|^3}(3u_i u_i^T-I).
$$

The only zero of $g$ is the midpoint. Cancellation requires
opposite directions and equal magnitudes. Outside the cores,
$T$ is symmetric, traceless and nonzero. A direction orthogonal
to both displacements has strictly negative tide. At balance,

$$
g(0)=0,\qquad T(0)=k\operatorname{diag}(2,-1,-1),
\qquad k=2\mu/d^3.
$$

The tide stretches along the line of centers and compresses
across it. A comoving probe obeys $\dot x=v(x)$, so in a steady
current its acceleration is $a=Dv\,v$. At a zero $z$ of a
continuously differentiable current, write $A=Dv(z)$. Then
$v(z+h)=Ah+o(|h|)$ gives $a(z+h)=A^2h+o(|h|)$.
No second derivative of $v$ is needed.

Suppose $v(0)=0$, as follows for instance from inversion
symmetry. An exact tide requires $A^2=T(0)$.

- A symmetric $A$ fails because $A^2$ is positive semidefinite.
  Even one mirror plane containing the source axis rules out
  a match if $A$ respects it. The normal line is then invariant,
  so the squared action on it is nonnegative.
- If the whole transverse $y$-axis is invariant, even a continuous
  signed velocity $w(y)$ vanishing at zero and differentiable for $y>0$
  fails. Somewhere in every interval $(0,b)$ the derivative of
  $w^2/2$ is nonnegative by the mean value theorem. At that point
  the probe acceleration $ww'$ disagrees with
  $g_y=-2\mu y/(d^2+y^2)^{3/2}<0$ by at least its full magnitude.
- Allow spin. Since $A$ commutes with its square, it preserves
  the axis and transverse plane. Thus $A=\operatorname{diag}(\lambda,B)$,
  where $\lambda=\pm\sqrt{2k}$ and $B^2=-kI_2$. The two eigenvalues
  of $B$ are $\pm i\sqrt{k}$. Hence
  $\operatorname{tr}A=\lambda$ and $\det A=k\lambda$.
  In $B=\left(\begin{smallmatrix}p&b\\c&-p\end{smallmatrix}\right)$,
  $bc=-k-p^2$, so the squared axial curl $(c-b)^2\ge4k$.
  Both signs work **to first order** with
  $B=\sqrt{k}\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$.
  Only the positive sign sends nearby axial probes toward the cores.

Let $n$ be ordinary quanta per volume, positive and continuous
at $z$. Take $nv$ as the entire current of these quanta.
For balls shrinking to $z$,

$$
\lim_{r\downarrow0}
\frac{1}{|B_r|}\int_{\partial B_r} nv\cdot\nu\,dS
=n(z)\operatorname{tr} A
$$

by integrating the linear part and using $v(z)=0$.
For steady density this outward flux per volume equals the
mean net production rate in the small ball. Net consumption
or balance implies $\operatorname{tr}A\le0$. The required
positive axial branch would produce $n(0)\sqrt{2k}$ quanta
per volume per unit time. A fixed background production rate
would have to cover this amount, which varies with separation.

## Why a zero is forced

Use a large ball enclosing two disjoint smaller core balls,
one around each source, with the balance point outside both cores.
Assume a $C^1$ field on a neighborhood of the closed region
between their surfaces. Require a strictly inward radial velocity
at every point of each sphere, measured toward **that sphere's
center**. The outer sphere supplies ordinary space. The core
spheres drain it. Tangential motion is unrestricted. These
conditions are stronger than net inward flux alone.

**There is an interior zero with $\det Dv\ge0$.** Here is a
flux proof. Wherever $v\ne0$ put $u=v/|v|$ and form the vector
whose first component is $u\cdot(\partial_y u\times\partial_z u)$
and whose others follow by cycling the coordinates. Its divergence
is $3\det Du=0$. Mixed derivatives cancel and derivatives of
a unit vector are tangent to the unit sphere. Thus the total
outward flux on the boundary of a region without zeros vanishes.
The calculation for smooth fields extends to $C^1$ by smoothing
$v$ on a compact zero-free region and normalizing again.
The flux uses only first derivatives, which converge uniformly.

Orient each sphere outward from its own center. The vector's
flux there stays fixed under any smooth change of the direction
map that avoids zeros. To see this, interpolate through a spherical
shell and apply the same divergence argument. Each inward map
deforms to $e\mapsto-e$ by straight interpolation and normalization
for radial unit vector $e$. Its flux is $-4\pi$, the signed area
of this reversed unit sphere. The three physical surfaces therefore
contribute $-4\pi-2(-4\pi)=+4\pi$ to the region.

If every zero had negative determinant they would be isolated
and finite by compactness. On a small sphere about such a zero
the direction deforms to $e\mapsto Ae/|Ae|$ by the linear
approximation. Its area factor is $\det A/|Ae|^3<0$, obtained
by differentiating in the two tangent directions. Cutting out
these spheres would subtract only negative fluxes. The sum could
never vanish, including when there are no zeros. This proves the claim.

For exact acceleration the forced zero is at balance, where
$A^2=T(0)$ makes $A$ invertible. Its determinant is positive.
The midpoint production requirement therefore holds even for
a current with no assumed reflection symmetry.

**Sign control.** Two ordinary compact sinks with velocities
proportional to their individual inverse-square currents add
to $v=\tau g$ for a fixed $\tau>0$. Spheres of radius $d/2$
about the cores and $2d$ about the midpoint have the required
inward components. On a core sphere the nearer source dominates
by at least nine to one. At balance $A=\tau T(0)$ has positive
determinant and zero trace. Its square gives an **outward**
transverse acceleration gradient.

## How close can the tides get?

For any real three-by-three $A$ with $\det A\ge0$ and
$\operatorname{tr}A\le0$, and any real symmetric trace-free $T$,

$$
\boxed{\|A^2-T\|_2\ \ge\ \tfrac12\|T\|_2.}
$$

The norm is the largest stretch of a unit vector. Apply this at
the forced zero, wherever it occurs, with steady density positive
and continuous there and no net production in sufficiently small
balls there. This gives the error in the full acceleration gradient
at **some** point. It does not bound a typical trajectory error,
nor does it require a proposed current to have a unique zero.

**Proof.** For nonzero $T$ divide $T$ by $\|T\|_2$ and $A$ by
$\sqrt{\|T\|_2}$ using the same initial norm.
Suppose $E=A^2-T$ has norm less than $1/2$. Along $T+tE$ for
$0\le t\le1$ each eigenvalue lies within $1/2$ of an eigenvalue
of $T$. Apply the perturbation to a unit complex eigenvector
and resolve it in the orthonormal eigenbasis of $T$.
Any isolated disk keeps its eigenvalue count by continuity.
If $-1$ is an eigenvalue of $T$ the other two are nonnegative
by the trace and norm. Its disk would give $A^2$ a simple negative
real eigenvalue. This is impossible since $A$ would preserve the
corresponding real line.

Thus $T$ has eigenvalue $1$ and two nonpositive eigenvalues.
The isolated disk about $1$ gives $A^2$ a simple real eigenvalue
$x>1/2$. Choose its unit eigenvector first in an orthonormal
basis. In these coordinates write

$$
A=\begin{pmatrix}\lambda&*\\0&D\end{pmatrix},
\qquad T=\begin{pmatrix}q&r^T\\r&S\end{pmatrix},
\qquad \lambda^2=x,\qquad \operatorname{tr}S=-q.
$$

Since $T^2-T$ is positive semidefinite, $|r|^2\ge q-q^2$.
The first column of $E$ gives
$1/4>(x-q)^2+|r|^2\ge x^2-(2x-1)q$,
hence $1\ge q>(x+1/2)/2>1/2$. The last two rows have combined
sum of squares $R=|r|^2+\|D^2-S\|_F^2<1/2$. Each row length
is bounded by the operator norm.

**Positive $\lambda$.** Put $d_0=\operatorname{tr}D/2$,
so $4d_0^2\ge x$ by the trace condition on $A$. Decompose
$D=d_0 I+H+wJ$, where $H$ is symmetric traceless, $H^2=mI$,
$m\ge0$, and $J$ is a quarter turn. Retaining just the scalar
and skew parts of $D^2-S$ in the squared Frobenius norm gives

$$
\begin{aligned}
\|D^2-S\|_F^2
&\ge 2(d_0^2+m-w^2+q/2)^2+8d_0^2w^2\\
&=2(d_0^2-m+w^2-q/2)^2+8d_0^2m+4qd_0^2\ge qx.
\end{aligned}
$$

Then $R\ge q(1-q+x)>1/2$ since $1/2<q\le1$ and $x>1/2$.

**Negative $\lambda$.** Now $\det D\le0$. Choose the
transverse orthonormal basis beginning with a real eigenvector
of $D$, making $D^2$ upper triangular with nonnegative diagonal.
Write $S=\left(\begin{smallmatrix}s&b\\b&t\end{smallmatrix}\right)$.
The diagonal errors give $s,t>-1/2$, so $s+t=-q<-1/2$ forces
both negative. Counting those two errors and the lower off-diagonal
one gives

$$
2R\ge 2(|r|^2+s^2+t^2+b^2)
=\|T\|_F^2-q^2+s^2+t^2\ge 3/2-q^2/2\ge1.
$$

Here the two remaining eigenvalues of $T$ sum to $-1$,
so their squared sum is at least $1/2$. Both cases contradict
the row bound.

**Sharpness at one point.** For $k=1$ take $A$ with axial
entry one and transverse rotation through $120^\circ$.
Its trace is zero and determinant one. The difference
$A^2-T(0)$ is orthogonal, attaining the bound. A negative axial
entry also works. For $A=\operatorname{diag}(-1,\eta,-\eta)$
with $\eta>0$, trace is negative, determinant positive and
the error norm $1+\eta^2$ approaches one. These examples
establish local sharpness only.

## What changes if time or the boundary changes?

**A crossing stream.** Without the boundary or symmetry assumptions,
an exact steady local match can pass through the balance point.
Start Newtonian trajectories on $y=0$ with velocity
$(-\alpha x,U,-\alpha z)$ for $\alpha,U>0$. Initial coordinates
$(x,z)$ and elapsed flight time supply smooth local coordinates
near the origin since $U\ne0$. Assign the trajectory velocity
at each point of this small region. Then $Dv\,v=g$ by construction.
At the origin $U\partial_y v_y=g_y=0$, so the divergence is
$-2\alpha<0$, compatible with a sink at fixed density. The
construction supplies the force and a preferred stream.

**Time dependence.** Now $a=\partial_t v+Dv\,v$.
In units $k=1$ consider a linear tide with trajectory map
$X(t)=F(t)X(0)$, where $F$ is diagonal with axial entry
$\cosh(\sqrt2t)+\sinh(\sqrt2t)/\sqrt2$ and both transverse
entries $\cos t-\sin t$. Then $F''=T(0)F$. Until $t=\pi/4$
for $t\ge0$, $v=F'F^{-1}X$ has negative divergence.
The axial logarithmic derivative is below $\sqrt2$ and both
transverse ones are at most $-1$. It matches this *linear*
target while allowing steady unit density and consumption.
At $\pi/4$ transverse trajectories coincide.

There is a more general limit. Suppose a smooth time-dependent
velocity carries probes with the exact pair acceleration and starts
at rest at the balance point. That tracer stays at rest by uniqueness.
The spatial derivative $Y$ of the trajectory map there satisfies
$Y''=T(0)Y$, $Y(0)=I$, $Y'(0)=A_0=Dv(0,0)$.
At $t=\pi/\sqrt{k}$ the transverse rows are the negatives of
their initial values. Thus

$$
\det Y=\cosh(\pi\sqrt2)
+\frac{(A_0)_{xx}}{\sqrt{2k}}\sinh(\pi\sqrt2).
$$

A nonnegative initial axial derivative makes this greater than
one, regardless of spin. For a smooth single-valued flow
$(\det Y)'=(\nabla\cdot v)\det Y$ along the tracer. A steady
positive density there and net consumption throughout imply
$\det Y\le1$. At least one hypothesis must fail before that
half-period elapses. Depleting the local density can change
this conclusion.

## Checks and decision

From the repository root, run

~~~sh
.venv/bin/python experiments/u004/check_pair_review.py local
.venv/bin/python experiments/u004/check_pair_review.py all
~~~

The [CPU checks](check_pair_review.py) passed with Python 3.12.3,
SymPy 1.14.0 and Z3 5.5.0.0. Runtime for all stages was about
0.8 seconds. No data files or random draws are needed.

- Both rotating signs were feasible. The solver rejected one
  mirror, insufficient curl, and nonpositive trace together
  with nonnegative determinant under exact matching.
- Strengths $1,9$ at distances $1,3$ gave the same balanced
  matrix with $k=4/3$. A weak added pair on the transverse axis
  split the two negative eigenvalues. Then each negative
  eigenvalue is simple and no real square root exists.
- Symbolic checks verified the time controls, the transverse
  sum of squares and the threshold example. The scalar
  inequalities for both root signs passed. The singular,
  nonnormal matrix with first row $(-1,0,0)$, second row
  $(0,0,1)$ and third row zero squares to a nonzero projector.
  It also attains the bound at the normalized midpoint tide.
  Choosing the projector itself as a target shows that dropping
  zero trace of the target can invalidate the bound.

The boundary count, spectral argument and continuum interpretation
remain written proofs. These are conditional constraints on a
prescribed medium. They do not imply an observed discrepancy in
nature. A localized emission cloud need only furnish the current
for the next test. Measure separately whether probes respond to
that current through a change in velocity while retaining independent
initial velocities. Compare both transverse and axial relative
accelerations before fitting orbits. Allowing several streams,
another transport term, an unsteady density, local production,
or a different probe rule changes the hypotheses.
