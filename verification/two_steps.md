# V-011 · Can the new two-site bias stop growth?

**The two-site drift reverses sign, yet growth from a
singleton still has a sharp linear lower bound.** Work with
[distinct labeled adjacency changes](../experiments/u001/distinct_moves.md)
without any population ceiling, starting at one. Count each
change once. Ignore implementation redraws. This concerns a
number of sites, without assuming a distance or volume law.

## One-step difficulty

At the pair there is one distinct birth and there are two
deaths. The conditional mean change is $-1/3$. At three
sites the split probability is $4/5$ on a path and one
on a triangle. At all larger sizes use [the general
inequality](distinct.md) $2B'\ge5C'$, giving at least $5/7$.

## Grouping by parity

The population changes parity on every move. At each even
time the population is odd. In the next two changes it
either increases by two, stays put or falls by two.
Write $u,d$ for the conditional probabilities of the first
and last outcomes. All histories arriving at the same count
satisfy these bounds, even when the shapes differ.

| Starting count | Lower bound on $u$ | Upper bound on $d$ | Lower bound on mean gain |
| --- | ---: | ---: | ---: |
| 1 | $1/3$ | 0 | $2/3$ |
| 3 | $(4/5)(5/7)=4/7$ | $(1/5)(2/3)=2/15$ | $92/105$ |
| Odd, at least 5 | $25/49$ | $4/49$ | $6/7$ |

Sum $2(u-d)$ across blocks. An extra move at odd population
has mean gain at least $3/7>1/3$. For all fixed $t$,

$$
\mathbb E N_t\ge 1+t/3.
$$

Equality holds at two changes. The pair boundary therefore
sets the best slope with this intercept. At later times the
actual conditional drift can be much larger.

## A separate guarantee for simulation budgets

For a block starting at $n$ take $x=4/5$. The conditional
ratio of expected terminal weight to starting weight is

$$
1-(1-x^2)u+(x^{-2}-1)d\ \le\ 22/25
$$

by the same three cases. Thus for $j$ blocks and a target $h$,
$x^h\Pr(N_{2j}<h)\le x(22/25)^j$. Missing the first arrival
through $8h$ changes implies $N_{8h}<h$. Use
$(22/25)^4\le (4/5)(3/4)$ to get

$$
\Pr(\tau_h>8h)\le (3/4)^h.
$$

This justifies an audit on a missed large crossing. It gives
no bound on the number of raw pseudorandom draws per step.

[Lean](Universe/TwoSteps.lean) checks the conditional probability
products, block mean, terminal probability and the budget bound
on rational finite probability trees. It includes a witness
for every horizon and equality at the first block. Interpreting
the counts as probabilities, the extra move and the inclusion
of first-passage events are the written steps. From the root
run `lake build Universe.TwoSteps` or the [verification suite](README.md).
