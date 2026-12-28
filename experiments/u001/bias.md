# U-001g.03 · Can equal split and merge proposals grow space?

## Prediction before the bound check

Keep transfer with sharing and its [exact local inverse](inverse.md).
At each attempt sample one oriented edge uniformly. With probability
$p$ split at the first end, transferring the second. Otherwise
propose to absorb the second end into the first. Reject the proposal
and do nothing when that direction cannot undo a legal split.
Never redraw within the attempt. This is one possible way to
apply a two-way graph relation. It leaves the choice of probability
measure open.

Let $r(G)$ be the fraction of eligible ordered mergers. Predict
$r(G)\le 2/3$ on every connected simple graph with at least three
sites, with equality on the triangular prism. Thus even a **fair
coin** for the two directions would give an expected gain of
at least $1/6$ site per attempt. This is a count prediction.
It says nothing yet about distance, dimension or physical time.
Check all connected labeled graphs through six sites, using direct
reverse split enumeration for every orientation. Report equality
cases and boundary exceptions. One violation defeats the bound.

## Proof of the sharp bound

Count the possible survivors $v$ for each site $w$ that might be
removed. Each neighbor supplies one oriented proposal to remove
$w$. For graphs with four or more sites the local inverse test
leaves only two possible degrees.

- At degree two, a survivor must be a leaf. Both neighbors cannot
  be leaves since then these three sites would form an entire
  connected component. At most one of two choices succeeds.
- At degree three, $v$ must have exactly one common neighbor with
  $w$. Draw the subgraph on the three neighbors of $w$. Its
  degree at $v$ equals that common-neighbor count. All three
  vertices cannot have degree one because the sum of degrees
  is even. At most two of three choices succeed.

All other degrees give zero. Summing the allowed counts and
dividing by $\sum_w\deg w=2m$ bounds $r$ by $2/3$. The three-site
path has $r=1/2$ and the triangle has zero. On a triangular prism
each site has two possible survivors in its triangle and one
ineligible neighbor across the prism. The bound is attained.

### Birth surplus without a biased coin

Every split succeeds on a connected graph with at least two
sites. The chance of losing a site is $(1-p)r$. For $N\ge3$,

$$
\mathbb E[\Delta N\mid G]=p-(1-p)r(G)
\ \ge\ \frac{5p-2}{3}.
$$

So $p>2/5$ suffices for positive conditional drift away from the
small boundary. At $p=1/2$ the drift is at least $1/6$. The pair
has $r=1$, giving zero drift at a fair coin. On one site, use
the explicit singleton split on heads and do nothing on tails.

This growth comes from **rejected proposals**. A different measure
on the same legal moves can change it. Choosing a split or a
uniformly sampled legal merger with equal probability whenever
both exist would restore zero count drift there. The result does
not derive an arrow of time, a reversible stochastic process,
or physical expansion.

### Independent check

[Direct reverse enumeration](check_bias.py) used the actual split
choices on 436,988 orientations. The maxima for sizes 2 through 6
were $1,1/2,2/5,4/7,2/3$. At six sites 60 labeled graphs attained
the sharp bound. The [five-site counterexample](reduction.md)
explains why some graphs can lack an allowed contraction at all.

Run `python3 experiments/u001/check_bias.py`, Python 3.12.3
standard library on CPU. NAS `experiments/U-001g.03/check.txt`.
