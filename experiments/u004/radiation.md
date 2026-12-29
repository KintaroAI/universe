# U-004a.10 · Can any compact emitter translate without exciting the grid?

[Measured discrepancy](motion_grid.md) · [Frequency prediction](alias.md)

## Protocol before proof and tests

Freeze the undamped local field on an unbounded 3-D lattice.
Use the two earlier stencils and $\tau=1/2$, $c_s=1$. Suppose
a prescribed history repeats after $N$ steps translated
by $p$ cells along one axis with $0<2|p|<N$. It is supported
on a finite set in each phase. Allow arbitrary changes of
shape in the cycle and even signed deposits. Require nonzero
total loss in one cycle. No use of the pending frequency
test for the mathematical claim.

**Prediction.** Under those hypotheses no compact repeating
pattern can avoid driving some propagating modes. Try to
construct an exception using transverse as well as longitudinal
profile changes. Seek a proof from the scalar recurrence in
Fourier space. Check whether overlap with the dispersion
surface implies unbounded wave energy from a quiet start.
A missing nondegeneracy argument or a pattern of nonzero
total loss with an exactly canceled spectrum rejects the
corresponding claim. Do not infer motion of a free object
from prescribed motion.

- Check both stencils. Verify the transverse dispersion
  relation, the two possible directions normal to a plane,
  and the resonance of translated inputs. Verify the key
  algebra of excluding a pattern with nonzero mean.
  Check the limits of a stationary source, zero mean
  localized substitutions, and motion confined to fewer
  spatial dimensions. V-035 will address the finite
  recurrence in the elimination argument.
- Compare a direct periodic evolution on small three-
  dimensional boxes to a sum of forced oscillators, including
  the homogeneous mode. Require agreement within $10^{-9}$
  of unit-normalized scales. Check a second cycle count and
  distinct phase shapes. Include an exact resonance where
  possible and a near-resonant frequency strip in the
  infinite-grid calculation. Separate a finite periodic box
  from the open-grid assertion. A numerical growth trend
  alone cannot establish the statement for all sources.
- If the obstruction holds, estimate its physical importance
  from profiles, velocities and scale. State which changes
  of assumptions could evade it. Keep a numerical artifact
  of discretizing a continuum separate from a prediction
  if that discrete model were taken literally.

## Conditional obstruction

**Claim.** Start the specified open lattice from rest.
A finite loss pattern repeated with a sub-wave, nonzero
rational translation along a coordinate axis, with nonzero
loss per cycle, deposits at least a positive constant times
the number of cycles into the quadratic wave energy. The
constant depends on the pattern. There is no claimed
universal lower bound on its size.

The pattern may change in **all three coordinates** over
the cycle. It need not be pointlike, positive, isotropic or
formed by a walk. The result concerns the stated **linear**
transport equation with the pattern as its whole forcing.
It does not rule out active energy supply or another
propagation law.

### 1. Find an open family of resonant modes

Use lattice wave numbers $k=(k_x,k_y,k_z)$ and temporal
phase $\omega$ per step. Write $c_i=\cos k_i$ and
$h=\tau^2 c_s^2=1/4$. The two eigenvalues of minus the
spatial Laplacian are

$$
\lambda_7=2(3-c_x-c_y-c_z),\qquad
\lambda_{19}=\frac23(6-c_x-c_y-c_z-c_x c_y-c_x c_z-c_y c_z).
$$

They follow by summing the link shifts. The free dispersion
relation is $4\sin^2(\omega/2)=h\lambda$. Both symbols
vanish only at the origin modulo $2\pi$, are quadratic
there and have $h\lambda<4$ everywhere. The bounds follow
by taking extrema of multilinear polynomials on the cosine
cube.

Reflect the axis if needed to have $p>0$. The source
obeys $s_{n+N}(x)=s_n(x-p e_x)$ for $n\ge0$.
Take spatial Fourier phases $e^{-ik\cdot x}$. A positive
frequency accumulates coherently across cycles if
$N\omega-pk_x$ is a multiple of $2\pi$. Parameterize
one family by $k_x=N\theta$, $\omega=p\theta$ modulo
$2\pi$. Define

$$
J(\theta)=4\sin^2(p\theta/2)-4h\sin^2(N\theta/2).
$$

On the axis this deficit is negative just above zero
because $p^2<hN^2$. At $2\pi/N$ it is strictly positive.
Between these points choose a small positive value.
At $k_y=0$, raising $|k_z|$ increases $h\lambda$ above
the axial value by a positive multiple of $1-\cos k_z$.
The multiplier is $2h$ for 7 and
$2h(2+c_x)/3$ for 19, bounded away from zero.
Thus there is a rectangle of $(\theta,k_y)$ with **two**
distinct solutions $\pm k_z$ in the interior of the
Brillouin zone, and $\partial\omega/\partial k_z\ne0$.
Here $0<\omega<\pi$ since $2p<N$.

### 2. The forcing cannot vanish on both branches

Let $X=e^{-i\theta}$, $Y=e^{-ik_y}$, $Z=e^{-ik_z}$.
The cycle amplitude restricted to resonance is

$$
F(X,Y,Z)=\sum_{s=0}^{N-1}\sum_{a,b,c}
 s_s(a,b,c)\,X^{Na-ps}Y^bZ^c .
$$

In this formula $s_s$ denotes the source during phase $s$.
Compact support makes $F$ a finite Laurent polynomial.
Its value at $(1,1,1)$ is the total cycle loss. Multiply
by a monomial to remove all negative exponents without
affecting its zeros on the torus or this value.

Because the dispersion is affine in $\cos k_z$, its
restriction to the family above has the form

$$
D(X,Y)Z^2-C(X,Y)Z+D(X,Y)=0.
$$

Indeed use $2c_x=X^N+X^{-N}$, $2c_y=Y+Y^{-1}$,
$2c_z=Z+Z^{-1}$ and $2\cos\omega=X^p+X^{-p}$.
Clear negative powers of $X,Y$ as well. The coefficient
of $c_z$ is nonzero at $X=Y=1$, and $(1,1,1)$ solves
the equation. In particular $D(1,1)\ne0$.

On these roots reduce every power of $Z$ using the
quadratic, clearing factors of $D$. The result is
$L F=A(X,Y)+Z B(X,Y)$ with polynomials $L,A,B$ and
$L(1,1)\ne0$. If $F$ vanished for both roots throughout
the rectangle then $A=B=0$ on a Cartesian product of
two infinite sets. A polynomial in one variable vanishing
on an infinite set vanishes identically. Apply this to
each coordinate in turn. Evaluating at $(1,1,1)$ now
forces total loss zero, a contradiction.

[V-035](../../verification/Universe/Sheet.lean) proves this
algebraic implication in a commutative ring without zero
divisors. It includes the polynomial identity argument
and elimination, under the hypotheses of polynomial
coefficients, two distinct roots per pair and the stated
origin conditions. The selection of the frequency rectangle
and the Fourier energy argument are written derivations.

### 3. One patch suffices for an energy bound

Write $P_n(k)$ for the spatial transform of the field.
Define $C_n=P_n-e^{i\omega}P_{n-1}$. The recurrence gives

$$
C_{n+1}=e^{-i\omega}C_n+h\widehat s_n .
$$

With zero initial levels, at $m$ cycles

$$
|C_{mN}|=
 h\left|\sum_{s=0}^{N-1} e^{is\omega}\widehat s_s\right|
 \left|\sum_{j=0}^{m-1}e^{ij(N\omega-pk_x)}\right|.
$$

For real fields the integrated cross term odd under
$k\mapsto-k$ cancels. By Fourier orthogonality,

$$
\mathcal E_n=\int |C_n|^2\frac{d^3k}{(2\pi)^3}
=\sum_x(P_n(x)-P_{n-1}(x))^2+
 h\sum_{\{x,y\}}a_{xy}
 (P_n(x)-P_n(y))(P_{n-1}(x)-P_{n-1}(y)).
$$

The right side uses real-space fields and counts each
bond once. It is conserved in the unforced recurrence and
positive for nonzero finite-support data, up to a choice
of energy units. At every finite time a compact history
from rest has finite support. No infinite stationary wave
is assumed.

By step 2 the cycle amplitude is nonzero somewhere
on a regular sheet. In a sufficiently small neighborhood
of a closed patch its magnitude stays above a positive
constant. Use $k_x,k_y,\delta=N\omega-pk_x-2\pi l$
as local coordinates, choosing the corresponding integer
$l$. The Jacobian is bounded above and away from zero
on a smaller closed neighborhood. The strip
$|\delta|\le1/m$ in it has volume at least a positive
constant times $1/m$ for large $m$. In that strip the real
part of every summand of the last geometric sum is at
least $\cos(1)>0$. Thus the squared response is at least
a constant times $m^2$ there. Integrating gives
$\mathcal E_{mN}\ge c_* m$ for all sufficiently large $m$,
with $c_*>0$. An initial field of bounded wave energy
cannot cancel the growing norm indefinitely.

This is an energy cost for the **prescribed source**.
The model has yet to identify the material energy that
pays it. A friction force on a freely moving body does
not follow without that extra account.

## Checks and limits

[Checks](check_radiation.py) in the standard verification environment

~~~sh
.venv/bin/python experiments/u004/check_radiation.py simple
.venv/bin/python experiments/u004/check_radiation.py reserve
~~~

**Exact resonant example.** At $N=8,p=1$ let the source
stay at one site through a cycle then move by one cell.
Set $k_x=2\pi/3$, $k_y=0$. For stencil 7 take
$k_z=\pm\pi/3$, for 19 take $\pm\pi/2$. Both give
$\omega=\pi/3$, $8\omega-k_x=2\pi$ and
$|F|=|\sum_{s=0}^7 e^{is\omega}|=\sqrt3$.

There is a conservative quantitative example for this jump
source with unit loss per step. Keep $k_x,k_y$ within
0.01 of their example values and $|\delta|\le 0.5/m$.
Then $\omega=(2\pi+k_x+\delta)/8$ is between 0.98 and
1.12. The required $\lambda=16\sin^2(\omega/2)$ lies
between 3.5 and 4.6. The value at $k_z=0$ is in
$(2.97,3.03)$, and the multiplier of $1-\cos k_z$ is
2 or in $(0.99,1.01)$. Both branches exist. Using
$\sin\omega>0.8$ and $|\partial_{k_z}\lambda|\le2$
gives $|\partial k_z/\partial\delta|>0.4$.
The cycle sum has magnitude
$|\sin(4\omega)/\sin(\omega/2)|>1/2$ and the intercycle
sum has magnitude at least $m/2$. Thus

$$
\mathcal E_{8m}\ge
\frac{(h m/4)^2\, 2(0.02)^2(0.4)}{m(2\pi)^3}
>5.0\times10^{-9}m .
$$

This loose bound is for the particular **jump** rule only.
The code also checked 432 strip samples including the edges
and both branches for $m=1,8,91,1024$.

**Periodic box.** Compare all 1,728 modes on a side-12
torus with direct bond evolution after 1, 3 and 11 cycles.
The first changing-shape run incorrectly indexed one offset
by time modulo three across eight-step cycles. It failed
the modal check. Fixed the offset and added an explicit
translation check on all phases before comparison. This
invalid run gives no evidence about repeating shapes.
After correction all 18 energy checks agreed within
$1.6\times10^{-15}$ normalized by the larger of one and
the direct energy. Even a constant static source in a
periodic box drives the homogeneous mode. These finite
box measurements are checks on the formulas only.

**Where the result stops.**

- For a **time-independent stationary source** on the
  infinite three-dimensional grid the geometric sum is
  bounded by $1/|\sin(\omega/2)|$. Its square has an
  integrable $1/|k|^2$ singularity. The same wave energy
  remains bounded despite ongoing loss. A replenishment
  account is still necessary.
- A signed source with zero cycle loss can be the wave
  operator of a compact pulse. Applying it to one prescribed
  field value on step three produced a modal residual below
  $5.5\times10^{-15}$ at every box mode. It vanishes on
  the whole dispersion surface by construction.
- In **one dimension** the transverse argument is absent.
  For one cell every $N\ge4$ updates take the compact
  nonnegative pattern with weight
  $(N-|j|)/4-1_{j=0}$ at $j=Nx-s$, $|j|<N$, and zero
  elsewhere. Its polynomial times $2-X-X^{-1}$ equals
  $(2-X^N-X^{-N})/4-(2-X-X^{-1})$, zero on resonance.
  This cancels all nonzero resonances. The zero frequency
  problem is different in one dimension. The check verifies
  coefficients for 17 choices of $N$.

**Interpretation.** Changing shape, scheduling a compact
pulse or rotating through a finite sequence of patterns
cannot remove all the wave cost in these two lattices. A
broader source can still make it small, as [observed](alias.md).
Randomness with a compact, periodically translating **mean**
does not help by itself. The expected integrated square is
at least the integrated square of the mean. A nonlinear
field, a changing network, a different velocity law or
a noncompact cloud needs a separate test.
