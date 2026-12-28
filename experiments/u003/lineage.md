# U-003a.05 · Can charging the removed site reveal consumption?

## Protocol before proof

The [earlier bound](local.md) charged half a merger to each end.
In an exactly reversible *move* the surviving parent is specified.
Charge the entire loss to the removed site. Keep the birth at
the actual parent. For each old site $v$ call the signed result
$J_v^{\rm id}$. The allocation concerns site identities. It
does not presume conservation of any physical substance.

Use the three [inverse samplers](../u001/balanced_growth.md)
on connected graphs, separately. At the start of a step specify
one current contact. In the original and matched arms the transfer
clock K counts its transfer, independently of which second
neighbor is shared. In the uniform legal arm specify one possible
sharing choice at each end in advance, using the sole fallback at
a leaf. Count a tick only if the transfer uses the specified
choice for the acting end. Call the respective tick $X$. This
requires distinguishing a shared neighbor in the uniform arm.

Predict for every site on at least four sites,

$$
\mathbb E[J_v^{\rm id}\mid G]\ \ge\ \frac12\mathbb E[X\mid G] .
$$

At three sites expect a local exception. Check the sum over the
whole graph and whether the resulting population bound yields
a logarithmic upper bound on expected ticks to reach a given
size. Test by exact enumeration of every site through six sites
and seek a general proof. A degree or size exception in the
specified domain refutes the claimed bound. No simulated
cohorts enter the coefficients.

### Proposed stopping bound

Write $u_1=0$, $u_2=u_3=1$ and
$3u_n-2u_{n-1}=2/n$ for $n\ge4$. Let
$F(n)=\sum_{j=1}^{n-1}u_j$. Extend the clock to small states
by silence on a singleton and one tick for transfer of the
sole link on a pair. Predict for every target $h$ above the
starting size $n$ without intermediate ceilings,

$$
\mathbb E[X_{\rm accumulated\ to\ first\ } h]\ \le\ F(h)-F(n).
$$

Check each one-step inequality, the small boundaries and an
equality case for sharpness. Test the claim separately from
any exponential fit to old distances. This concerns population
and a prospectively selected local clock.

## One extra birth direction per site

**The net source persists under both ledgers.** Consider a graph
with $m$ links and $n\ge4$ sites. Express step probabilities as
weights times a single number $q$. Use $c_v=\max(1,k_v-1)$,
$r_v$ the number of legal directions that remove $v$, and
$M_v$ the sum over those directions of $1/c_w$ for the
surviving endpoint $w$.

| Sampler | $q$ | Birth weight $b_v$ | Loss weight $l_v$ | Tick weight |
| --- | ---: | ---: | ---: | ---: |
| Original inverse | $1/(4m)$ | $k_v$ | $r_v$ | 2 |
| Matched neighbor | $1/(4m)$ | $k_v$ | $M_v$ | 2 |
| Uniform legal | $1/Z$ | $k_v c_v$ | $r_v$ | 2 |

The two tick channels are the two directions on the nominated
link. For uniform moves each full specification selects one
split in its direction, even at a leaf. The clock has to
recognize the nominated sharing choice. An ordinary transfer
counter in that arm would instead have weight $c_v+c_w$.

By the [row argument](../u001/bias.md#proof-of-the-sharp-bound)
at four or more sites each removable vertex has at most two
legal survivors out of three or one out of two. All vertices
have positive degree. Thus $r_v+1\le k_v$, and $M_v\le r_v$.
In all three arms

$$
\mathbb E[J_v^{\rm id}]=q(b_v-l_v)\ge q=\tfrac12\mathbb E[X].
$$

This strengthens the sum over the graph. With $B=\sum b_v$ and
$C=\sum l_v$, we have $B-C\ge n$ as well as $3C\le2B$.
The latter follows from L-019 for the original and L-028
for the two balanced variants. At three sites the center of
the path can be removed into either leaf, so its source is zero.
Both the path and triangle still satisfy $B-C\ge2$. At two
sites $B=C=2$.

### How long can growth take on this clock?

For $n\ge4$, induction gives $u_{n-1}\ge u_n\ge2/n$. Indeed
$u_n$ is the weighted average of $u_{n-1}$ with weight $2/3$
and $2/n$ with weight $1/3$. Therefore

$$
\begin{aligned}
\mathbb E[\Delta F]/q
&=B u_n-C u_{n-1}\\
&=(B-C)u_n-C(u_{n-1}-u_n)\\
&\ge (B-C)(3u_n-2u_{n-1})\\
&\ge 2=\mathbb E[X]/q.
\end{aligned}
$$

At three sites the left side equals $B-C$. At the pair it
equals two. At a singleton $F(2)=F(1)=0$, matching silence.
This works for any prospective choice of contact and available
branch, even if the choices depend on earlier outcomes.

Stop on first reaching $h$ or after $t$ steps, whichever comes
first. Summing the conditional inequalities shows that expected
ticks are bounded by expected final potential minus the initial
value. Unit population changes and nonnegative increments bound
the final potential by $F(h)$. Before arrival a block of $h$
births has probability at least $2^{-h}$ conditional on the
past, so arrival is almost sure. Accumulated ticks are
nondecreasing with the cutoff. Taking $t$ to infinity proves
the bound. It also holds for an average over any fixed number
of simultaneous clocks.

For $h\ge4$, summing the recurrence yields the closed expression

$$
F(h)=2H_{h-1}+\tfrac13-2u_{h-1},\qquad
H_j=\sum_{i=1}^j 1/i .
$$

Thus expected ticks per population quadrupling are bounded
asymptotically by $2\log4\approx2.773$. The exact finite
bounds for the last three quadruplings ending at 65,536,
262,144 and 1,048,576 are about 2.772818, 2.772646 and
2.772603. The bound from a singleton to 1,048,576 is 29.214.
These are upper bounds on **means**. They neither cap an
individual record nor require any increase in distance.

### Verification

[Lean checks the spare direction](../../verification/Universe/Bound.lean)
using connectedness and the size hypothesis. [The clock proof](../../verification/Universe/Clock.lean)
checks the rational recurrence, boundary inequalities and arbitrary
finite stopped probability trees with the stated birth, loss
and tick weights. The mapping of observations to these weights,
the infinite-cutoff limit and the harmonic sum are written
derivations. During development an unused typeclass and a tactic
from outside the standard library failed the build. The checked
proof uses just the pinned standard library and explicit
positive-factor comparisons.

[Independent enumeration](check_lineage.py) recovered splits
directly and checked 492,090 site and sampler combinations.
Only the two-site pair and three-site path center gave exceptions
to the local lower bound. All satisfied the potential test.
The original rule saturated the ordinary potential inequality
on 60 six-site labeled graphs. CPU time 14.24 seconds under
Python 3.12.3. NAS `experiments/U-003a.05/check.txt`. From the
root run `python3 experiments/u003/check_lineage.py` and
`.venv/bin/python tools/verify.py`.
