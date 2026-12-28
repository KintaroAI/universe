# U-001g.08 · Can growth coexist with detailed balance?

## Question and protocol before enumeration

The [local inverse](inverse.md) lets an observer redraw a
predecessor graph. It does not tell us whether entire histories
have balanced probabilities. Test the **unmarked** graph up to
vertex relabeling, forgetting birth IDs, observers and records.
Begin with one site. Use a finite size ceiling for enumeration
only. Count a proposal past the ceiling as a self transition.
Keep all other rejections. At each ceiling examine the component
of the singleton separately.

Detailed balance asks for positive weights $w(G)$ such that
$w(G)P(G,H)=w(H)P(H,G)$ on each pair of neighboring states.
Ratios must telescope on every closed walk. One unequal product
on a cycle disproves balance at all larger ceilings containing
that cycle. Use the transition probabilities **summed over all
ways** of reaching each unlabelled graph. A discrepancy between
two chosen microscopic histories need not survive this sum.

### Three ways to sample the same relation

Let $m$ denote the links. For a site $v$ of degree $k$ write
$c_v=\max(1,k-1)$. A complete split specifies a directed link
$vx$, and one of the $c_v$ ways to choose a second neighbor
when there is one. Its inverse specifies the surviving parent
$v$ and removed child. At degree one there is one fallback.
The degree of the parent is unchanged by an ordinary split.
At one site take the unique boundary split. Write
$D=\max(1,2m)$ and let $Z$ be the number of complete legal
moves from the current state, including each orientation
separately and counting the singleton split once.

1. **Original inverse.** Use the [fair proposal](fair.md).
   A specific split has probability $1/(2Dc_v)$ and a legal
   contraction has probability $1/(2D)$. Predict a nonunit
   cycle ratio in the component of the singleton by size six.
2. **Matched neighbor.** Choose the second neighbor on both
   sides of the coin. On a merger require it to be the shared
   neighbor that restores the split. Thus both directions of
   a complete choice have numerator $1/c_v$ over $2D$ at
   their respective source graphs. Predict balance with weight
   $D/|\operatorname{Aut}G|$.
3. **Uniform legal move.** Pick a complete legal move uniformly
   out of $Z$ without an event coin. Every choice has probability
   $1/Z$. Predict balance with weight $Z/|\operatorname{Aut}G|$.
   At a ceiling, include outward choices in $Z$ and let those
   choices stay put. At one site the split is certain.

Here $|\operatorname{Aut}G|$ counts the permutations preserving
all links. Neither alternative uses a fitted parameter. The
second adds a test on mergers while keeping the split law.
The third also changes the distribution of parent choices and
has no failed moves away from the ceiling.

### Decisions

- Generate connected unlabelled simple graphs through five sites
  for development. Hold six and seven out for confirmation.
  Realize all split choices, take each possible contraction and
  check the reverse by actual split recovery. Require matching
  weighted counts for every transition in both alternatives.
  Check the number of labeled inputs represented through six
  against the [earlier enumeration](bias.md#independent-check).
  Verify row sums, reciprocal support, and any failed cycle
  directly. No random seeds or simulated growth trials.
- Seek proofs for all finite sizes. Test whether either measure
  can be normalized on the full singleton component without a
  ceiling. A balanced measure need not give a probability law
  over an infinite set.
- Away from a ceiling predict at least $1/4$ site in expected
  gain per attempted matched-neighbor proposal and $1/3$ per
  uniform legal move when $N\ge3$. Test sharpness on the
  three-site path. Include both small states in fixed-horizon
  predictions from a singleton. Check by exact arithmetic.
- If either mechanism works, give it a separate numerical
  test. Preserve all earlier results for the original rule.
  A probability law on unlabeled graphs says nothing directly
  about reversal of an observer's records or physical time.

## Development through five sites

[Exact enumeration](check_detailed_balance.py) found no conflict
for the original probabilities in the singleton component at
ceilings two, three, four or five. At five this component contains
14 of the 31 connected unlabelled states across sizes one through
five. Both proposed balanced measures passed on every edge of
every component. The minimum one-step gains before imposing a
ceiling were $1/4$ and $1/3$ at three sites. Retain the size-six
prediction unchanged. If the first unequal product occurs later,
report the failed threshold.

## A six-site obstruction

**The fair inverse process fails detailed balance.** Start at A,
the triangle with one leaf. It is reachable from one site by
forming a path on three and then splitting its center with
sharing. In the diagram the two five-site graphs differ in
where their leaf attaches to the diamond. Vertex labels have
been discarded.

![Four graph transitions through four, five, six, five and four sites. Forward probabilities multiply to 1/6144, reverse to 5/36864, giving a ratio of 6/5.](balance.png)

The clockwise product for A to B to C to D to A is $1/6144$.
The opposite product is $5/36864$. If positive detailed-balance
weights existed, multiplying the four equalities would cancel
every state weight and force a ratio of one. Instead the first
walk is **20% more likely** than its reversal. [Independent
enumeration](check_cycle.py) recomputed each of the eight
probabilities by trying every relabeling of the output graph.

The [Lean obstruction](../../verification/Universe/Sampling.lean)
checks the inconsistent equations for these probabilities by
rational arithmetic. The probabilities themselves come from
enumeration. At ceiling six the singleton component reaches
58 of 143 classes across sizes one through six, and at seven
it reaches 470 of 996. Six is the smallest ceiling with a
failure in that component. The same cycle persists without
a ceiling.

## Why the two alternatives balance

Fix representatives $G,H$ with $H$ one site larger. For every
specific split producing a copy of $H$, there are exactly
$|\operatorname{Aut}H|$ ways to identify that copy with $H$.
The identification picks out the surviving parent and the
new child in $H$. Contract that directed pair. What remains
comes with an identification with $G$. This procedure is
bijective because the [inverse test](inverse.md) uniquely
recovers the transferred neighbor and the shared one if present.
At the pair boundary each choice of which endpoint is the
child is counted separately.

Assign each move a numerator $b$, either one for a uniform
legal choice or $1/c_v$ for a matched choice. For an ordinary
split the parent loses one link and gains one. Its degree is
unchanged, so the numerator agrees in both directions. At the
singleton set $c_v=1$. The bijection gives

$$
|\operatorname{Aut}H|\sum_{G\to H} b
=|\operatorname{Aut}G|\sum_{H\to G} b .
$$

Divide by both symmetry counts. The remaining expressions
are the transition probabilities multiplied by $Z/|\operatorname{Aut}G|$
or $2D/|\operatorname{Aut}G|$ on the respective source side.
The second common factor of two cancels. Null attempts change
only the diagonal, which balances automatically. The original
process breaks the equality by using the branch factor on just
the split side.

All 1,090 distinct adjacent class pairs through seven sites
passed both exact balance checks, including pairs outside the
singleton component. On the pictured cycle the two products
agree at $1/18432$ for matching and $8/22815$ for uniform moves.

### Finite equilibrium and unbounded growth

At a fixed ceiling the weights normalize on each finite component.
Without a ceiling, all finite paths are reachable by repeated
leaf splits. A path on $n\ge2$ sites has two automorphisms and
$D=2(n-1)$. Its $Z$ is at least $D$. The mass on paths alone
therefore diverges for both measures. Detailed balance fixes
all ratios on a connected component, so no positive normalized
**detailed-balance** law exists there without a ceiling. Starting
at one site is a particular initial condition. The following
growth bounds concern that start with the ceiling removed.

## Growth without a preferred direction on a move

Take any link in a graph on at least three sites. Both directions
can contract only if both endpoints have degree three, in which
case $c_u=c_v=2$. Otherwise at most one direction contracts.
This simple observation controls both samplers.

- For matching, sum the inverse weights $1/c_v$ of legal
  orientations on one link. With zero or one direction the sum
  is at most one, and with two it is exactly one. Over $m$
  links the sum $a$ is at most $m$. The expected gain per
  proposal is $1/2-a/(4m)\ge1/4$.
- For uniform legal moves the same link supplies $c_u+c_v$
  split choices, at least twice the number of legal mergers
  in either case. Writing $B,C$ for the total counts gives
  $B\ge2C$ and expected gain $(B-C)/(B+C)\ge1/3$ per move.

Both bounds are attained on the three-site path. Both samplers
also give zero drift at two sites. Extend the
[boundary correction](../../verification/population.md) with
$F(1)=1$ and $F(n)=n-\delta$ at larger counts. At two sites
the mean gain of $F$ is $\delta/2$. At one site it is the
birth probability times $1-\delta$. With $\delta=1/2$ for
matching and $2/3$ for uniform moves these two gains coincide
at $1/4$ and $1/3$, respectively. Elsewhere the correction
cancels. Since $F(n)\le n$, from the singleton

$$
\mathbb E N_t\ge1+t/4\ \text{for matched attempts},\qquad
\mathbb E N_t\ge1+t/3\ \text{for uniform legal moves}.
$$

[Lean](../../verification/Universe/Sampling.lean) verifies the
link and list inequalities and the rational gain bounds. The
state-weight bijection and summing over histories are written
arguments. Neither mechanism derives physical time from these
counts.

## Reproduction

The [generator](check_detailed_balance.py) constructs all
connected classes by attaching one site to a nonempty subset.
Deleting a leaf of a spanning tree always leaves a connected
predecessor, so this lists every class. A permutation table
counts automorphisms and identifies targets. We find legal
directions by testing actual reverse splits, including all
fallback choices. Class counts at sizes 1–7 are 1, 1, 2, 6,
21, 112 and 853. Orbit sizes reproduce every labeled total
through six. The six- and seven-site checks took 0.16 and
3.68 seconds on CPU, Python 3.12.3 standard library, frozen
code `93682de`. NAS `experiments/U-001g.08/`. Run from repository
root. Only [plotting](plot_balance.py) needs Matplotlib 3.11.2.

~~~sh
for cap in 2 3 4 5 6 7; do
  python3 experiments/u001/check_detailed_balance.py "$cap"
done
python3 experiments/u001/check_cycle.py
.venv/bin/python tools/verify.py
MPLBACKEND=Agg python3 experiments/u001/plot_balance.py experiments/u001/balance.png
~~~
