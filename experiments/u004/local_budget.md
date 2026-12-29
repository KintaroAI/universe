# U-004b.03 · Does the same count ledger still work?

[Original balance](../u003/current.md) · [Common units](../u005/shell_units.md) · [Moving matter](../u005/echo_motion.md)

## Protocol

Use the continuum inverse branch. Set $c_s=c$ to test a
shared signal cone. Keep both clock and length responses
from U-005c.01 and compare the wider exponential family.
The goal is to preserve a local count, rather than simply
switching to a metric action and losing the initial premise.

1. Vary the field and particle actions independently.
   Require a conserved energy for the autonomous coupled
   system. Test whether the positive source of a rest mass
   is consistent with a fixed count per proper time and
   whether the same prescription works when it moves.
   Compare the conformal and reciprocal cases. Include a
   massless probe in the Hamiltonian comparison.
2. In a matter-free region seek a first-derivative local
   inventory and current with no loss. Allow any smooth
   isotropic dependence on the field, its time derivative
   and its spatial gradient. Ask whether an identity valid
   for arbitrary solutions can still have nonzero static
   inward current. Require reduction to the linear
   prescription in weak fields. Check exactly which
   coefficient ratio would make this possible. Test the
   field **energy** as a conserved but unsuitable control.
3. If this fails, test a positive bulk contribution to
   consumption with the original current. Separate a
   change of count convention from a change to the
   required events. Check both signs and reserve uniform
   temporal change, a static gradient, a traveling wave
   and the conformal limit. Derive a local clock constraint
   on any surviving source. Compare gradients inside and
   outside matter without assuming mass conservation of
   the scalar field itself.
4. Use symbolic differentiation of the actions and
   independent coefficient tests for the ledger.
   V-038 should check the decisive finite obstruction.
   A counterexample satisfying the same isotropy, locality
   and weak normalization would reject the reduction.

## Vary the action before interpreting a count

Set $q=4\pi G/\kappa$, $A=e^{-U}$, $B=e^{gU}$,
$K_s=AB$, $K_t=B^3/A$ as in [the offset test](../u005/shell_units.md).
Let $\pi$ denote canonical momentum when used as the
argument of a Hamiltonian. Write $p=U_t$, $\xi=\nabla U$,
$w=|\xi|^2$. The field Lagrangian density is

$$
\mathcal L_f=\frac{c^4}{8\pi G}\left(K_t p^2/c^2-K_s w\right).
$$

For a compact particle in an approximately constant field,
$H=A\sqrt{m^2c^4+c^2|\pi|^2/B^2}$. Define $\beta=B|v|/(A c)$
with $v=\partial_\pi H$. Differentiate at fixed canonical
momentum, or differentiate $L_m$ at fixed velocity. The
strength multiplying a local field variation is

$$
J=-\partial_U H=\partial_U L_m=H(1+g\beta^2).
$$

In the field equation $J_m$ denotes this strength per
**coordinate** volume, summed over matter. Use smooth
resolved matter, or test sources without singular self
fields. Retaining both field derivatives gives

$$
K_t U_{tt}/c^2-K_s\Delta U+
\frac{K_t'}{2c^2}p^2-\frac{K_s'}2w=\frac{4\pi G}{c^4}J_m.
\tag{1}
$$

Multiplication by $c^4p/(4\pi G)$ yields a local energy
density and outward flux

$$
\mathcal E_f=\frac{c^4}{8\pi G}(K_t p^2/c^2+K_s w),\qquad
S_f=-\frac{c^4}{4\pi G} K_s p\,\xi,\qquad
\partial_t\mathcal E_f+\nabla\cdot S_f=J_m p.
$$

Along a trajectory the canonical equations leave
$dH/dt=-Jp$ evaluated at the particle. The total energy
change is the boundary flux, with the coupling already
included in $H$. This accounts for an autonomous closed
model with consistently resolved interactions. Prescribing
a trajectory can supply or remove work.

### A count per clock cycle is insufficient

First try a net consumption $qJ/c^2$ per coordinate time.
At rest it gives $qmA$, or $qm$ per local second. With
$\Gamma=(1-\beta^2)^{-1/2}$ a fixed rate per moving proper
clock would give $qmA/\Gamma$ per coordinate second. For
the same mass the actual ratio to that rule is

$$
\Gamma^2(1+g\beta^2).
$$

At $g=1,\ \beta=0.6$ it is 2.125. Positive-energy massless
matter contributes $2H$ in this branch. A rate fixed on
the moving core agrees for all speeds only at $g=-1$, where
massless matter decouples. Any proposed identification of
count with $J$ must address pressure and motion as well as
the energy stored in a stationary object.

## Could a different inventory keep the vacuum source free?

Require no loss away from matter or terminal collisions
for **every** smooth solution in a neighborhood of a
quiet state. Allow arbitrary smooth isotropic functions of
the scalar and its first derivatives. Use $c=\kappa=1$
in this subsection and at least two spatial dimensions
with full reflection symmetry. The most general local
form without extra variables or explicit coordinates is

$$
d=D(U,p,w),\qquad j=F(U,p,w)\,\xi .
$$

The example includes the usual candidate $j=\nabla U$.
The time reversal properties of $D,F$ are free. Define
$r=K_t/K_s$, $\sigma=K_s'/K_s$, $\tau=K_t'/K_t$.

Prescribe initial field and velocity profiles at the
point. Their spatial Hessian $H_x$ and $\nabla p$ can
vary independently, while (1) fixes $U_{tt}$. Equivalently
this is a local identity on freely specifiable smooth
initial data. For $w>0$, vary $\xi^\top H_x\xi$ at fixed
trace, then the trace and $\xi\cdot\nabla p$. Matching
$\partial_t d-\nabla\cdot j=0$ requires

$$
F_w=0,\qquad D_p=r F,\qquad 2D_w=F_p .
$$

The relations extend by continuity. Equality of mixed
partials gives $F_{pp}=0$, hence

$$
F=f(U)+k(U)p,\qquad
D=r(fp+kp^2/2)+kw/2+d_0(U).
$$

In the remaining powers of $w,p$ one finds

| Power | Equality required |
| --- | --- |
| $p$ | $d_0'=0$ |
| $w$ | $2f'=\sigma f$ |
| $p^2$ | $2(\tau-\sigma)f+2f'=\tau f$ |
| $pw$ | $k'=\sigma k$ |
| $p^3$ | same condition on $k$ |

Thus $k$ is a multiple of $K_s$. This part is the conserved
field energy with reversed energy flux. Its current vanishes
in a static field. A nonzero static coefficient $f$ forces

$$
\tau=\sigma,\qquad f\propto\sqrt{K_s}.
$$

The wave speed must be independent of the field wherever
the static current persists. Conversely these functions
give a source-free balance in vacuum. With $f(0)=1$ the
exponential family requires $g=-1$ and $f=e^{-U}$. The
corresponding matter rate in this balance acquires a
multiplier $f/K_s=e^U$. It is $qm/\Gamma$ per coordinate
second, losing the required rest-clock scaling at nonzero
$U$. The reciprocal case $g=1$ fails even before this
matter check.

This obstruction uses one scalar, arbitrary local initial
data and a first-derivative inventory. It allows the two
gradient invariants of a single scalar, with no independent
circulating currents, extra reservoirs, history variables or
higher derivatives. Such additions need a separate balance.

## A positive loss that restores the account

Return to physical units and $g=1$. Keeping $j=c^2\xi/\kappa$
exactly gives the natural candidate

$$
d=e^{4U}p/\kappa,\qquad
\partial_t d-\nabla\cdot j=\frac{q}{c^2}J_m+
                              \frac{2e^{4U}p^2}{\kappa}.
\tag{2}
$$

The bulk term vanishes in a static field, including the
static gradients outside matter. A wave traversing otherwise
empty space would have to consume ordinary sites or change
some hidden inventory. Its energy can still be conserved.
A positive sign allows a count interpretation. Positivity
of the remaining number density also requires $d\le 1$.

Rescale both $d,j$ by $e^{bU}$. The right hand side becomes

$$
e^{bU}\left[\frac{q}{c^2}J_m+
 \frac{(2+b)e^{4U}p^2-bc^2w}{\kappa}\right].
$$

Only $-2\le b\le0$ keeps both bulk coefficients nonnegative.
The endpoint $b=-2$ makes even static gradients consume
sites. Only $b=0$ retains the original static current and
the prescribed matter loss per rest clock at all backgrounds.

### A local wave test that does not depend on that choice

For an instantaneous propagating disturbance with
$e^{4U}p^2=c^2w$, the two bulk contributions add to the
same coefficient **inside** the brackets. At $U=0$ the
absolute bulk loss is $2q\mathcal E_f/c^2$. That is the
same ratio to energy as for a massless matter probe.
This statement concerns local wave data, without assuming
an exactly planar solution at finite amplitude.

The leading term is more general. Requiring only a
nonnegative, zeroth-order-in-second-derivatives vacuum
loss for arbitrary data again fixes $D_p, D_w, F_w$,
since unbounded Hessians of either sign are allowed.
Nonnegativity near zero forces $d_0'=0$. In units with
$c=\kappa=1$ the remaining quadratic loss is

$$
r[f'+(\tau/2-\sigma)f]p^2+
   (\sigma f/2-f')w.
$$

For $w=rp^2$ it reduces to $rf(\tau-\sigma)p^2/2$.
The $k$ terms start at cubic order. In the reciprocal
case a smooth redefinition preserving the weak count
cannot erase this leading cost on both signs of a wave.
This is a requirement on any candidate microscopic
mechanism. There is no evidence here of actual vacuum
consumption by a physical wave.

## Checks

[Symbolic controls](check_local_budget.py) and
[finite implications in Lean](../../verification/Universe/Ledger.lean)

~~~sh
.venv/bin/python experiments/u004/check_local_budget.py simple
.venv/bin/python experiments/u004/check_local_budget.py reserve
~~~

SymPy differentiated both actions and checked local work
and the full divergence. All 30 reserved data and coefficient
combinations passed. The first polynomial search revealed
a loophole in testing this at just one field value. One can
set $D_p=rF$ there but choose its field derivative
inconsistently with that equality nearby. Requiring the
second-derivative coefficients to agree to **first order**
in a background shift fixed this. Searches with 60
independent polynomial coefficients and slopes at six values
of $g$ then left a static flux only at $-1$, with energy
conserved for every $g$. V-038 checks the slope implication
and the sign interval over rationals. The functional
reduction is a separate derivation.

**Decision.** Reject terminal losses alone in this local
reciprocal scalar description. Retain (2) conditionally,
with the extra cost of distributed loss. Use $J$ as the
target for a [wrapped source](../u002/loop_action.md).
The test at rest must include the material that confines
the source. Compound systems and moving bodies still need
independent checks.
