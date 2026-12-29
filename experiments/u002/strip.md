# U-002b.04 · Why did the prepared polygon grow so slowly?

## Protocol after the U-002b.03 cost failure

All eight prepared polygons failed even the intermediate
crossing of 16,384 by 524,288 changes. The fan calculation
suggests many degree-three sites. Look for an exact reduction
before another graph sweep. Keep the held-out histories
for U-002b.03 separate.

1. Starting at a bare triangle with [face protection](face_rule.md),
   predict that from size four onward exactly two ears
   (degree-two corners) survive until the next visit to
   three. The triangle adjacency graph is a path. Encode
   the $n-4$ internal faces along it by a word of left or
   right steps. Predict one duplication vote per letter
   and four end insertions. Predict erasures at the two
   ends and one for each equal adjacent pair. If $r$ is
   the number of constant runs, expect $B-C=r+2$ for
   nonempty words. Test overlaps of equal outputs by
   counting graph changes with their multiplicities.
2. Predict exact linear mean growth in the length of any
   internal run per unit conditional clock exposure while
   insulated from both ends. Test a stronger implication
   for the whole strip. At most two run additions per
   exposure should bound mean size by a quadratic in
   exposure, allowing an explicit correction for the
   threshold step. Check a finite rational version in Lean.
   Do not infer a deterministic relation or a dimension
   from these bounds.
3. Construct every binary word of length through six.
   Compare **every graph output**, including degree-three
   erasures, with the word transitions up to reflection
   and reversal. Reserve lengths 7–10 and larger all-equal,
   alternating and asymmetric words until code and arguments
   are frozen. No random draws. A single mismatch defeats
   the reduction. Address the diamond and triangle boundaries
   separately.

## Stronger prediction after words through length six

The small census supports the reduction. Try a two-sided
bound in **actual observed ticks**, including the correlation
between a tick and the change. Distinguish this extension
from the original forecast in conditional exposure.

At any live site nominate one boundary link before a change.
Count a tick when it is subdivided. The attached third site
is fixed by the rule. Renew as necessary. Let $s=\max(1,r)$,
and let $a$ count ends with a run of length one, counting
both ends for a single letter. On a nonempty word set
$F=5(r-1)-a$. Set $F=-3$ on the diamond and $F=-4$ on
the bare triangle. Let $Q=(F+4)/5$. Predict a minimum
of two units of drift in $F$ summed over votes. Test
the local inequality on each word and **every** ticking
choice. Reserve lengths 7–10 as planned. From initial
state $(n_0,Q_0,s_0)$ let $\tau_j$ be the first change
with reading $j$. Predict

$$
n_0+(Q_0+1)j+j^2/5
\le\mathbb E N_{\tau_j}
\le n_0+(s_0+3)j+j^2 .
$$

One violation rejects the corresponding inequality.
This is a prediction for a special prepared component.
The singleton cannot enter it. Site count is the observable
being forecast from an internal clock. Its identification
with volume is open.

## Why a word describes every move

Start with an ear and its two neighbors. Their common
edge is the current front. Each letter joins a new site
to both ends of the front and replaces the left or right
endpoint for the next front. Finally join the last ear
to both ends. This gives $n=\ell+4$ sites for word
length $\ell$, including the diamond for the empty word.
Reversing the traversal or exchanging the two sides does
not affect what follows. Keep the bare triangle separate.

There is one exposed edge on each internal face, on
the side named by its letter. Subdividing that edge and
joining the opposite site replaces the letter by two
copies. The two exposed edges of each end face insert
either letter there. Each shared edge inside the strip
has two common neighbors and cannot be subdivided.
Thus all $n$ births stay in this class.

An erasure has degree three. Away from the ends, a
corner enters the front and must leave at the very next
step to have that degree. This collapses an equal pair.
At the first step the front endpoint replaced has
degree three and at the last step the new endpoint
does too. Erasing those sites deletes the first or last
letter. These are different sites even with one letter.
In the diamond either endpoint of its diagonal can be
erased, returning to a bare triangle. The latter has
three births to diamonds and no erasure. This accounts
for every allowed change and proves closure and the
two-ear property. An ear itself can never be erased
while the size stays at least four.

For $\ell>0$ the votes are
$B=\ell+4$ and $C=2+\ell-r$. In particular $B-C=r+2$.
Duplicating any of the $k$ letters of a run strictly
between the ends extends it. Collapsing any of its $k-1$
equal adjacent pairs shortens it. Thus while the same
run remains internal its length has conditional gain
$1/Z$ per change for $Z=B+C$. No vertex carries the word
as an added variable. It is read off the graph.

## Two inequalities at the ends

Use vote units throughout this section. The gain of
$s=\max(1,r)$ is at most two. Only inserting the opposite
letter at either end adds a run. It is nonnegative after
summing over votes, since a loss requires deleting a
singleton end run. No birth decreases $s$.

For $r\ge2$ count the gain in $F$ separately at each end.

- At a singleton end the opposite insertion gains five.
  Deletion costs at most five even if it exposes another
  singleton. Duplicating the letter and inserting the
  same letter each gain one. Total at least two.
- At any longer end opposite insertion gains four.
  Only shortening a run of length two can now cost one.
  There are at most two such votes, an end deletion and
  an equal pair collapse. Total at least two.

Changes strictly inside have zero effect. With just
one run, the total gains at lengths one, two and at
least three are 14, 2 and 8 respectively. The diamond
gains two, the triangle three. Hence $\sum\Delta Q\ge2/5$.
Here $0\le Q\le s$. On **every** ticking vote with
post-change scores $Q',s'$,

$$
1+Q'\le B-C\le s'+2 .
$$

For a nonempty word a birth adds at most one run.
For a diamond $s'=1$, $Q'=2/5$. For a bare triangle
$s'=1$, $Q'=1/5$. These handle the two exceptions.

## Stop at an actual reading

With $j>0$ ticks still required use two budgets

$$
L(n,Q,j)=n+(Q+1)j+j^2/5,\qquad
U(n,s,j)=n+(s+3)j+j^2.
$$

Each boundary edge has exactly one vote, even after
arbitrary adaptive renewal. Choose the link using only
the past and any independent randomness before the step.
The same edge could have two parent instructions. The
model gives their common outcome a single vote.

If no tick were charged, the next sum of lower budget
changes over votes would be $B-C+j\sum\Delta Q$. Charge
the one tick using the **updated** score on that vote.
The cost is $Q'+1+(2j-1)/5$. Thus net lower drift is
nonnegative. Upper drift is $B-C+j\sum\Delta s$ less
$s'+3+2j-1$, which is nonpositive. The dependence between
growth and ticking is included in both calculations.

For a finite cutoff, the expected terminal budgets
therefore straddle their starting values. The upper
one bounds the stopped size. Every tick time is finite
almost surely. Indeed $Z\le2n\le2(n_0+t)$ at change $t$,
and a product of no-tick probabilities after any fixed
time is bounded by a product tending to zero. Fatou's
inequality gives the size upper bound at each $\tau_i$.

For the lower bound the terminal expectation also has
to pass to the limit. With $X$ the observed reading,
conditional expectation and sums of nonnegative terms give

$$
\mathbb E\tau_j
=\mathbb E\sum_{t<\tau_j} Z_t(X_{t+1}-X_t)
\le 2\sum_{i=1}^j\mathbb E N_{\tau_i}<\infty .
$$

Each tick is a birth so the previous size is one less.
Both budgets at any cutoff are bounded by a constant
depending on $j$ times $1+n_0+\tau_j$, since $s\le n$.
Dominated convergence now gives both predicted bounds.
This is quadratic order in the **mean count at tick
times**. It supplies no exponent for a distance, spatial
dimension, variance or a typical individual history.

### Conditional exposure

For the original upper forecast use remaining exposure
$t=H-I$ with $I$ accumulated in increments $d=1/Z$ and
$H$ the requested threshold plus $1/3$. Stop as soon as
$I$ reaches the requested threshold. The remaining
exposure stays nonnegative. For the budget
$n+(s+2)t+t^2$ the one-step conditional change is bounded
above by
$(s+2)d-(s+2)d+2d(t-d)-2td+d^2=-d^2$.
The crossing is finite by the same harmonic comparison.
The mean count there is at most $n_0+(s_0+2)H+H^2$.

## Verification

[Direct graph comparison](check_strip.py) enumerates full
adjacencies and recomputes $J$ to select legal votes. It
reads each output back from its two ears up to direction
and side names. Only then are the equal words counted. The
second calculation uses just the letters. Code and arguments
were frozen at `d309553` before lengths 7 through 10 and
three additional words of length 40.

| Input | Cases | Births | Erasures | Least gain of $F$ in votes |
| --- | ---: | ---: | ---: | ---: |
| Triangle | 1 | 3 | 0 | 3 |
| Empty | 1 | 4 | 2 | 2 |
| 1–6 | 126 | 1,146 | 510 | 2 |
| 7–10 | 1,920 | 25,472 | 11,776 | 4 |
| Three long words | 3 | 132 | 68 | 4 |

Every comparison passed. [V-015](../../verification/Universe/Strip.lean)
checks the local budget inequalities, propagation through
finite stopped experiments and the conditional exposure
step. The representation by a word, eligibility and count
arguments, and passage to random finite tick times are
written. Truncating the experiment with ticks outstanding
leaves the budget for the remaining ticks in the theorem.

~~~sh
python3 experiments/u002/check_strip.py 10
.venv/bin/python tools/verify.py
~~~

Standard Python 3 and the [project Lean environment](../../verification/README.md).
NAS `experiments/U-002b.04/`.
