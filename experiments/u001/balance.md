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
