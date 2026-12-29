# U-005a.19 · Can a local clock freeze forever?

## Protocol before the census

A positive chance per step need not buy even one eventual
tick when the world is growing. A sum of rates can be finite.
The [new family bound](../u002/descendants.md) leaves open
a triangle that lives indefinitely if its observers never
see another change. Test whether that possibility can occur.

Use the full [distinct](../u001/distinct_moves.md) and
[complete](../u001/balanced_growth.md) rules, each with its
own vote total $Z$. At $n\ge2$ watch one specified unit
channel, selected before each move. Use silence at a singleton.
Assume a record can always be renewed or carried. Test
arbitrary finite connected starts, no population ceiling
and ideal conditional draws. No fitted constants.
A binary vote in complete sampling can require a parent
label. In distinct sampling [a visible nomination](distinct_contact.md)
suffices. In both cases fractional credit on every observed
transfer is possible with the correct multiplicity count.

1. Predict $\mathbb E Z_t=O((t+1)\log(t+2))$ from any fixed
   start, where $t$ is the number of successful changes. Put
   $S=\sum_v k_v^2$ and $D=1+H_L$ for harmonic number $H_L$.
   With a fixed integer $L$ larger than every current degree,
   let $f_L(i)=i(1+H_L-H_i)$. Test the potential
   $\Phi_L=1+S+8\sum_{uv}f_L(\min(k_u,k_v))$ with unordered
   edges. Predict expected increase at most $150D$ per
   change. Check each term separately, including inverses.
   Try to break the simpler constant drift claim for $S$
   alone by complete and complete bipartite starts.
2. Predict infinitely many ticks almost surely and divergence
   of the sum of conditional rates. Seek a direct bound on
   the probability of still waiting at finite time without
   interchanging expectation and an infinite sum of inverses.
   Test the implication for survival of any triangle family
   under distinct sampling. Check the central inequalities
   in Lean as V-013. No claim of a macroscopic time law.
3. Test all connected labeled graphs through five sites with
   a direct rational census and both rule weights. Keep six
   sites and larger clique, star, bipartite, prism and mixed
   fixtures for a separate check after the proof and code
   are fixed. Require all inequalities for each input. Any
   mismatch stops the inference. No seeds or simulations
   can prove infinite observation.

## The high-degree problem

Here $Z$ counts votes for graph changes, including
multiplicities in the complete sampler. All statements use
one accepted change as the denominator. On at least two
sites denote by $r_{uv}$ the birth votes subdividing link
$uv$. Let $R_y$ count births using $y$ as the third site.
Write $B,C$ for birth and erasure totals. The [local
counts](../u001/distinct_moves.md) give

$$
r_{uv}\ge\max(1,k_u-1,k_v-1),\quad
R_y\le\sum_{v\sim y}(k_v-1),\quad
S/4\le B\le S,\qquad Z=B+C\le3S .
$$

Indeed a subdivision at the end with most options supplies
the first lower bound. Count all possible acting neighbors
of $y$ for the second. At worst each two birth instructions
coincide, and $k\max(1,k-1)\ge k^2/2$. Each erased site
has at most two votes, including the exceptions on small
graphs. At one site $S=0$, $Z=1$.

A birth with sharing increases $S$ by $10+2k_y$. A fallback
increases it by four and a singleton birth by two. An
erasure cannot increase any remaining degree. Write
$m_{uv}=\min(k_u,k_v)$ and $A=\sum_{uv}r_{uv}m_{uv}$.
Sums over links count each once. Summing changes over
votes gives

$$
\sum_{\rm votes}\Delta S
\le 10Z+2\sum_y k_y R_y
\le 10Z+4\sum_{uv} k_u k_v
\le 10Z+8A .
$$

The last step uses $\max(k_u,k_v)\le2r_{uv}$. The term
$A/Z$ can be large. On a clique of size $n\ge4$ there
are no erasures and every birth raises $S$ by $2n+8$.
On a complete balanced bipartite graph with both sides
of size $d\ge3$ the increment is $2d+10$. A constant
bound on the conditional increase of $S$ alone fails.

## A discount for pairs of high degrees

Fix $L$ for the entire time interval and set
$P_L=\sum_{uv} f_L(m_{uv})$. Its essential property is

$$
f_L(i+1)-f_L(i)=H_L-H_i,\qquad
f_L(i)-i(H_L-H_i)=i.
$$

The first expression is nonnegative for $i<L$. The
second measures how much more the removal of a link
costs than raising its smaller degree repeatedly.

Consider only births. Each new link contributes at most
$3D$, since its new endpoint has degree at most three.
Removing $uv$ costs $f_L(m_{uv})$. The remaining links
can gain only at a shared site $y$ of degree $i$. Let $a$
of its neighbors have **strictly higher** degree. For each
of the $R_y$ relevant births the increase is at most
$a(H_L-H_i)$. Let $Q$ be the sum of $r_{vy}$ over those
$a$ links. Then

$$
R_y\le Q+(i-a)i,\qquad ai\le Q,\qquad aR_y\le iQ.
$$

For higher neighbors charge $k_v-1$ to their own link.
The others cost at most $i$ each. Multiply by $a$ and
use $ai\le Q$ on the second term. Thus all these increases
at $y$ can be charged to the removed links at rate
$i(H_L-H_i)$ per vote for a higher neighbor. A link
gets this charge at most once, at its smaller end. Equal
degrees incur none. Subtracting its removal still saves
at least $m_{uv}$ per vote. Hence

$$
\sum_{\rm births}\Delta P_L\le 9DB-A .
$$

In a merger, all old links that remain have nonincreasing
weight. A restored link joins two former neighbors of the
erased site $w$. Its contribution is bounded by
$D\sum_{v\sim w}k_v$. Charge this at most twice per $w$.
Thus $\sum_{\rm deaths}\Delta P_L\le2DS$.
Combining the three bounds gives

$$
\sum_{\rm votes}\Delta\Phi_L
\le 10Z+8A+8(9DB-A+2DS)
\le146DZ\le150DZ.
$$

A singleton also satisfies this directly. The harmonic
discount is used only for the proof. All probabilities
and clocks still use the original graph changes.

## A divergent supply of observations

For a fixed horizon $t$ choose $L=n_0+t+1$. Every degree
up to the horizon is below $L$. Summing conditional means
and using $2\sum_{uv}m_{uv}\le S$ at the start gives

$$
\mathbb E Z_t\le3\mathbb E(1+S_t)
\le3[1+(1+4D)S_0+150Dt] .
$$

One may choose a new fixed $L$ for each horizon. This is
a bound on a mean, not a pathwise bound on hub growth.

Group successive changes in pairs. At least one of the
two starts with more than one site. The cumulative mean
tick credit, along a realized path, is

$$
I_t=\sum_{i<t}\mathbf 1_{N_i>1}/Z_i.
$$

The credit in pair $s$ is at least $1/Y_s$, where
$Y_s=Z_{2s}+Z_{2s+1}$. Define
$D_b^*=\sum_{s<b}1/\mathbb E Y_s$. The displayed upper
bound implies $D_b^*\to\infty$ since the sum of
$1/[(s+1)\log(s+2)]$ diverges. Grouping indices from
$2^k$ to $2^{k+1}-1$ gives a lower bound proportional
to $1/(k+1)$ for each block.

Let $A_b$ mean that the running credit $I$ is still
below $j$ after $2b$ steps. By Cauchy–Schwarz,

$$
\Pr(A_b)^2 D_b^*
\le\sum_{s<b}\mathbb E[\mathbf 1_{A_b}/Y_s]
\le j .
$$

Use the same calculation when $A_b$ means that an actual
nonnegative clock $X$ with this conditional mean has not
reached $j$. Now bound each term on the right by credit
accumulated while waiting. The event $A_b$ implies the
watch was waiting at the start of each earlier step. The
waiting indicator at that step is determined by its past.
The expected credit up to first passage or the cutoff
therefore equals the expected stopped reading, at most
$j$ for a binary watch and integer target, or $j+1$ for
increments in $[0,1]$. This handles arbitrary correlations
of votes, waiting times and neighborhoods.

Taking $b$ to infinity and intersecting the probability-one
events over integer $j$ proves that **both the rate sum
and the observable clock grow without bound almost surely**.
A retained clock may have very long silent intervals. This
proof gives no practical upper bound on its mean waiting
time in global changes.

## Do two observers eventually agree?

Yes, in a precise relative sense for continually active
instruments with the same conditional calibration. For a
single such instrument let $U_t=X_t-I_t$. Its increments
have zero conditional mean and conditional second moment
at most the corresponding increment of $I_t$. Stop at
the first $I_t\ge k^2$ or a deterministic cutoff. Summing
squares cancels the cross terms, giving
$\mathbb E U_{\rm stopped}^2\le k^2+1$. The crossing
is finite almost surely. Fatou's inequality preserves
the upper bound as the cutoff increases. At the crossing
the probability of an error exceeding $\epsilon k^2$ is
at most $(k^2+1)/(\epsilon^2 k^4)$. These probabilities
are summable in $k$. For each positive rational tolerance
only finitely many violations occur almost surely. Between
successive square crossings use monotonicity of both
readings and $(k+1)^2/k^2\to1$.

Consequently $X_t/I_t\to1$ almost surely. Any two specified
watches thus have $X_t^{(1)}/X_t^{(2)}\to1$ almost surely,
even if they share many events. This uses a common order of
comparison. It gives neither a way to exchange readings
at a distance nor a guarantee of bounded absolute error.
An instrument that is destroyed or ignores some opportunities
is outside the hypothesis.

## Consequence for a family of triangles

Under distinct changes, from any finite start every high
population $h$ above the start is reached almost surely.
A block of $h$ births has conditional probability at least
$3^{-h}$. From $h$ the probability of ever returning to
three is at most $(2/5)^{h-3}$ by [the bias bound](../u002/descendants.md).
Hence almost surely there is a last visit to three, if any.
From any deterministic time with at least four sites, the
probability that a particular triangle has a live descendant
forever without another visit to three is zero. The clock
diverges and the joint survival bound tends to zero. Take
a countable union over times and possible triangles. At
each finite time the number of active descendants is finite.

**Every such triangle family eventually ends almost surely,
even allowing returns to small sizes.** No conditioning on
the unknown last visit is required. Fresh triangles can
continue to form. Other definitions of a persisting object
still require separate tests.

## Checks and scope

The [full-output controls](check_unbounded.py) used integer
multiples of $1/L!$ and exact rational comparisons. The
held-out code and proof were fixed at `f048650`. The maximum
potential change below is the *conditional mean* divided by
$D$. These are controls on the arithmetic and the local
cases. They cannot verify a claim at infinite time.

| Input | Graphs | Distinct votes | Complete votes | Max. ratio distinct / complete |
| --- | ---: | ---: | ---: | ---: |
| 1–5 | 772 | 12,722 | 16,605 | 28.38 / 28.21 |
| 6 | 26,704 | 754,680 | 997,440 | 30.14 / 30.14 |
| Star, 32 sites | 1 | 961 | 961 | 34.72 / 34.72 |
| Prism | 1 | 42 | 48 | 11.49 / 13.90 |
| Mixed, 20 sites | 1 | 255 | 360 | 32.11 / 31.06 |

The additional cliques and balanced bipartite graphs of
sizes 8, 12 and 16 passed all inequalities. The expected
unadjusted square-degree gains were 24, 32, 40 for the
cliques and 18, 22, 26 for the bipartite graphs.

[V-013](../../verification/Universe/Unbounded.lean) checks
the harmonic increment, higher-neighbor charge, combination
of the three drift bounds and finite Cauchy–Schwarz waiting
bound in Lean. Graph counting, summation over histories,
the stopped clock argument, all infinite limits, relative
agreement and extinction are written proofs.

~~~sh
python3 experiments/u005/check_unbounded.py 6
.venv/bin/python tools/verify.py
~~~

Standard Python 3 and [Lean environment](../../verification/README.md).
NAS `experiments/U-005a.19/`.
