# V-002 · Can returns to two sites prevent population growth?

## Scope before proof

Use the [fair inverse arm](../experiments/u001/fair.md) starting
at one site. Keep the independent fair proposal coin, uniform
oriented edge, transfer with sharing and the exact inverse test.
Count each rejected proposal as an attempt with zero change. At
one site a split adds the first link and a merger does nothing.
At two sites either orientation of the sole link can merge.

Predict $\mathbb E N_t \ge 1+t/6$ after any fixed number $t$ of
attempts **without stopping at a target**. Test a correction at
one site against both small states and the sharp
[L-019 bound](../experiments/u001/bias.md) elsewhere. Seek a
separate upper bound below 5% for missing 65,536 sites by
$2^{19}$ attempts. Contrast with accepting every contraction.
If any state has expected gain below $1/6$ in the corrected
count, the argument fails. A large mean alone cannot certify
arrival.

Use exact arithmetic. No simulated histories, seed ranges or
fits enter. Leave measured crossing counts, distances and clocks
to their separate tests.

## A correction for returns to the pair

**The lower bound holds even with repeated returns.** Write $N_t$
for the number of sites after $t$ attempts. At two or more sites
subtract one third from the count to obtain

$$
F(1)=1,\qquad F(n)=n-\tfrac13 \quad(n\ge 2).
$$

For a graph $G$ on at least three sites, let $r$ be the fraction
of oriented mergers that can undo a legal split. Condition on
the full history through the current graph. The birth probability
is always $1/2$.

| Sites | Change in $F$ on birth | Change in $F$ on a merger proposal | Mean change per attempt |
| ---: | ---: | --- | ---: |
| 1 | $2/3$ | $0$ | $1/3$ |
| 2 | $1$ | $-2/3$ | $1/6$ |
| $\ge 3$ | $1$ | $-1$ with probability $r$, else $0$ | $(1-r)/2 \ge 1/6$ |

The last row uses $r\le 2/3$ from [L-019](../experiments/u001/bias.md).
A merger from three sites to two still subtracts exactly one from
$F$ because both counts receive the same correction. Since
$F(N_0)=1$ and $F(n)\le n$, summing the conditional bounds gives

$$
\mathbb E N_t \ \ge\ \mathbb E F(N_t) \ \ge\ 1+t/6.
$$

For the fixed replay at 16,384 attempts this gives a mean of at
least $8195/3$ sites. The ordinary count still has zero expected
change when currently at two. The bound applies from the stated
one-site start, without dropping histories or freezing runs at
their first crossing.

## Missing the target

Let $\tau_h$ be the first arrival at $h$ sites. Continue the
process on paper past the first arrival. Its steps change the count
by at most one, so missing $h$ through $t$ implies $N_t<h$.
Paths that reach $h$ and then fall back can also end below $h$.

Use $b=63/64$, $d=b^3$, $q=143/144$ and the decreasing weight
$W(n)=b^{3F(n)+1}$. This is $b^4$ at one site and $d^n$ elsewhere.
The same three cases bound the expected ratio of next weight to
current weight. The constants are rational so each comparison can
be checked by clearing denominators.

| Sites | Conditional mean ratio | Bound |
| ---: | --- | ---: |
| 1 | $(1+b^2)/2$ | $\le q$ |
| 2 | $(b^3+b^{-2})/2$ | $\le q$ |
| $\ge 3$ | $(d+r/d+1-r)/2$ | $\le d/2+1/(3d)+1/6 \le q$ |

The last ratio increases with $r$. Iterating and using $W(1)\le 1$
gives $\mathbb E W(N_t)\le q^t$. Whenever $N_t<h$, the weight
is at least $d^h$. Thus for any positive integer $h$,

$$
\Pr(\tau_h>t)\le\Pr(N_t<h)\le q^t/d^h.
$$

At $t=8h$ use $q^8/d\le 118/119$. Since
$(118/119)^{273}\le 1/10$ and $273\cdot240\le65{,}536$,

$$
\Pr(\tau_{65{,}536}>524{,}288)
\ \le\ (118/119)^{65{,}536}\ \le\ 10^{-240}.
$$

Under the model the probability of any missed crossing among
128 runs is at most $128\cdot10^{-240}$ by the union bound.
Investigate any such result before interpreting geometry. These
probabilities presume ideal draws. They cannot certify particular
seeds or an implementation of a pseudorandom generator.

## Unrestricted fair control

A separate written calculation gives the opposite prediction
when every merger on a link succeeds. From $n\ge2$, the count
moves by $+1$ or $-1$ with equal probability. The score
$S(n)=n(n-1)$ then gains exactly one in conditional expectation.
At one site it moves from zero to two or stays at zero, again
gaining one on average. Stop at $J=\min(t,\tau_h)$. Summing the
expected increments, one for each still active attempt, gives
$\mathbb E S(N_J)=\mathbb E J\le t$. On arrival the score is
$h(h-1)$, and it is always nonnegative. Hence for $h\ge2$,

$$
\Pr(\tau_h\le t)\le\frac{t}{h(h-1)}.
$$

At the same budget and target the chance of arrival is at most
$8/65{,}535$, about $0.0122\%$.

## Formal scope and reproduction

[Lean](Universe/Population.lean) checks the inverse expectation
and terminal lower-tail bounds, including the exact inequality
at 524,288 attempts. A `Run n t` is a finite probability tree with
$n$ current sites and $t$ attempts left. At every ordinary node,
a connected simple graph of the required size supplies the
merger fraction. Finite rational mixtures allow several possible
continuations after a birth, loss or rejection. This covers
history-dependent graphs without assuming the count itself is
Markov. The proof permits arbitrary choices of the next graph of
the right size, a larger class than the actual rewrites.

Additional checks construct a tree at every positive initial
count and horizon, and verify the one- and two-attempt means
$3/2$ and $7/4$. The first-arrival implication and unrestricted
comparison above are written arguments. The bounds concern
vertex counts per attempt. They give no distance law, clock
calibration or physical volume.

Reproduce on CPU with the pinned Lean 4.37.1 standard library.

~~~sh
export ELAN_HOME="$HOME/.cache/universe/elan"
export PATH="$ELAN_HOME/bin:$PATH"
lake build Universe.Population
~~~
