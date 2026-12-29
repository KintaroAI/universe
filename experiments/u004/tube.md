# U-004a.12 · Does an irregular internal clock evade the wake?

[Periodic translation](radiation.md) · [A larger cloud](guided.md)

## Protocol

Drop the repetition of the loss history. Allow an arbitrary
sequence of nonnegative impulses supported within a fixed
distance of an axis translating at a **constant nonzero
speed** below the wave speed, including irrational cell
increments. Use the two infinite grids. Let $Q_n$ be the
total loss through $n$ steps. The path of the center can
also jitter within the bounded region.

Predict $\mathcal E_n\ge C Q_n^2/n$ with a positive constant
depending only on the speed, extent and update. Try to
break it by destructive interference or by using an
aperiodic internal cycle. Test the argument on a family
of ordinary continuous speeds, including an irrational
one. Identify what fails for a cloud with unbounded
tails. Seek an explicit bound on some very narrow
regions using only signs of phases.

For a finite diagnostic take $0.125$, $\sqrt{2}/10$
and $0.2$ cells per step. Test the resonance equation
near the first translated frequency, both sheet signs,
and a narrow strip at record lengths 31 and 239. Compare
a direct transform of an irregular finite sequence to its
description in comoving coordinates to within $10^{-10}$
after normalizing by total loss. Include impulses at
irregular steps and changing transverse displacements.
A numerical match cannot prove a uniform bound. Require
a proof or leave the bound open. Do not extend conclusions
to an arbitrary direction or a general medium.

## A bound that does not use a cycle

**Result.** Let $u$ be the axial displacement in cells per
update, $0<|u|<1/2$. On either unbounded grid from rest
suppose every nonnegative loss at time $t$ occurs at a site
$(a,b,c)$ satisfying

$$
|a-ut|\le L,\qquad |b|,|c|\le L .
$$

Write $Q_n$ for the sum of losses at times $0,\ldots,n-1$.
For every $n\ge1$,

$$
\mathcal E_n \ge C(L,u,\text{stencil})\,Q_n^2/n,\qquad C>0 .
$$

Here $\mathcal E$ is the [wave energy](radiation.md#3-one-patch-suffices-for-an-energy-bound)
in simulation units. A positive asymptotic loss per step
forces at least linear growth. Neither regularity of the
clock nor discreteness of its weights is required. This
covers individual realizations, including correlated ones,
whenever they meet the support and sign conditions.

### Frequencies in the frame of the prescribed motion

Reflect if needed so $u>0$. Use a real unwrapped
longitudinal frequency $q$ with $k_x=q$ modulo $2\pi$.
Seek a pair of solutions $k_z$ of the dispersion relation
at $\omega=u q$. On $0<q<2\pi$ the axial deficit
$4\sin^2(u q/2)-4h\sin^2(q/2)$ starts negative and becomes
positive. As in [the periodic argument](radiation.md),
choose a closed rectangle of positive area in $(q,k_y)$
with two distinct regular transverse branches, avoiding
the boundary of the chosen wave number chart. Use both signs.
We may choose the rectangle small enough to avoid counting
any frequency twice.

Take $Q_n>0$ and put a probability measure $\mu_n$ on
$(\xi,b,c)=(a-ut,b,c)$ by dividing the individual losses by
$Q_n$ and adding. Its support lies in the fixed region above
with integer $b,c$. On resonance the Fourier response up to
an overall phase and factor $h Q_n$ is

$$
F_n(q,k_y,k_z)=\int e^{-i(q\xi+k_y b+k_z c)}\,d\mu_n .
$$

Exactly the *same* measure works for all $q$ on the rectangle
because $a$ is integer. This step needs no rationality of $u$.

### A uniform lower bound on the sheet

Over all probability measures in that bounded region the
sum of the two integrals of $|F|^2$ on the rectangle
with measure $dq\,dk_y$ has a strictly positive infimum.
Here is a compactness argument that avoids assuming it
suffices to check each history separately.

Suppose the infimum were zero and take a sequence approaching
it. For each of the finitely many pairs $(b,c)$ and each
integer $m\ge0$ extract a common subsequence along which the
moments of $\xi^m$ at that pair converge. This is possible
by diagonal extraction because they are bounded by $L^m$.
The power series of $e^{-iq\xi}$ then converges to a
limiting transform uniformly on every bounded complex
$q$ set, by the exponential series bound. The limit is a
finite Laurent polynomial in $Y=e^{-ik_y}, Z=e^{-ik_z}$
with coefficients entire in $q$. It is one at $q=0,Y=Z=1$.

Both restrictions of the limit vanish identically on
the rectangle by continuity and zero integrated square.
Clear negative powers and reduce the $Z$ powers by the
dispersion quadratic as in U-004a.10. The coefficients
now involve $\cos q$ and $\cos(u q)$, both entire.
The two remainders vanish by the polynomial identity
in $Y$ and the identity theorem for entire functions
of $q$ (zero on a real interval suffices). The same
origin evaluation gives zero, contradicting normalization.
The [finite algebra](../../verification/Universe/Sheet.lean)
motivates this step. The entire-function extension is
a written proof.

### Give the sheet a thickness

On a smaller regular neighborhood use coordinates
$(q,k_y,\delta)$ where $\delta=\omega-u q$. At fixed
$q,k_y$ both branches move by at most $K|\delta|$ in
$k_z$ and the volume Jacobian is bounded away from
zero. Use the compact rectangle in the interior of
this neighborhood. The normalized amplitude changes
from $F_n$ by at most $(n+LK)|\delta|$. Each impulse
acquires phase $\delta t$ and the transverse phase
change is bounded by $LK|\delta|$.

Choose $\epsilon>0$ small enough that this uniform
change on $|\delta|\le\epsilon/n$ reduces the combined
$L^2$ norm by at most half of its positive lower bound.
Such a choice works for **every** $n$, since
$(n+LK)/n\le1+LK$. Integration over that thickness
and restoration of $h Q_n$ give the claimed inequality.
It is trivial for $Q_n=0$. The proof uses positivity
in controlling the normalized measure. A signed version
would need a uniform bound on total variation relative
to net loss.

## Checks

[Irregular deposition and frequency test](check_tube.py)

~~~sh
.venv/bin/python experiments/u004/check_tube.py simple
.venv/bin/python experiments/u004/check_tube.py reserve
~~~

For the three speeds in the protocol choose the unique
$q_0\in(\pi,2\pi)$ with
$16\sin^2(u q_0/2)-4\sin^2(q_0/2)=0.6$.
The left side increases there. The solutions are
5.21337, 5.04338 and 4.49828. Test
$|q-q_0|\le0.001$, $|k_y|\le0.001$,
$|\delta|\le 1/(8n)$ at the center and both ends
of each interval. For the full sequence and for a
narrow region the 1,296 comparisons had maximum
normalized discrepancy $4.47\times10^{-14}$.

For the narrow case take only $|\xi|\le1/8$, $b=c=0$.
Every phase lies within $\pi/4+1/8<\pi/3$ of zero.
The normalized amplitude therefore exceeds $1/2$.
The least sampled value was 0.8376. One can also bound
a full strip for the tested speeds and $n\ge31$.
Throughout those intervals $0.64<\omega<0.91$ and
the required transverse excess in $\lambda$ stays
between 0.55 and 0.65 by the mean value theorem.
The multiplier of $1-\cos k_z$ exceeds 0.66, giving
both solutions, and $|\partial\omega/\partial k_z|<1$.
Using the rectangle area, two signs, thickness $1/(4n)$
and the energy normalization gives $C>10^{-10}$ for
this particular narrow case. No such numerical constant
is asserted for general $L$.

**Decision.** Irregular compact emission cannot give
bounded energy at nonzero throughput on the specified
straight paths. Enlarging the support can drive the
coefficient down. The [unbounded profile](guided.md)
evades the moment compactness step through its algebraic
tails. Other lattices, arbitrary directions, curved paths
and feedback remain open.
