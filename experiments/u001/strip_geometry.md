# U-001g.16 · What changes with an actual boundary clock?

## Protocol before calculation and runs

Use only [the strip component](../u002/strip.md) under local
face protection. It is prepared by a bare triangle and is
inaccessible from one. Take unit hop cost and keep size
distinct from distance. Choose one of the two boundary
edges at the first ear and one at the opposite ear. Retain
the starting sides of the strip as conventions when either
is renewed. At a bare triangle designate two different
edges in advance and orient the next diamond by a fixed
convention. Count a tick on subdivision. The two watches
need never read any parent or global timer.

### Exact targets

1. Let $D$ be the distance between the two ears at a
   reading. On the triangle assign $D=1$. In every other
   state predict $2+\lfloor r/2\rfloor\le D\le r+2$ with
   $r$ constant runs of internal side choices. Predict
   $D$ by a one-pass recurrence on the word. Check against
   breadth-first search for every word through length
   10 and long all-same, alternating and asymmetric strings.
   Reserve length 11 and new long mixtures. Check whether
   the ears realize the diameter.
2. From a bare triangle predict mean $D$ between
   $1+j/5$ and $3+2j$ at the $j$th tick of the first
   observer. Test mean site count between $3+j+j^2/5$
   and $3+4j+j^2$. If returning to three, continue the
   clocks and compare the current ears on the next
   diamond. The reference sites can change on that return.
3. At this reading expect the second watch to have mean
   $j$ and variance $2j$. Test the exact distribution,
   including the case of zero ticks. Compare these watches
   with the model's cumulative conditional rate $I$. A
   prospective second watch is essential. Do not require
   the first tick to occur at a particular graph size.

### Numerical forecasts

Use the graph-equivalent word transitions. A triangle has
three votes. In a strip give four votes to end insertions,
one to each duplication, two to end erasures and one to
each equal-pair collapse. The two nominated insertions
use opposite ends and each adds side zero. Choose those
two votes even on an empty word. Use the first two votes
on a triangle. No skipped steps in the exposure ledger.
Use integer draws with `(72, ID, 0)` and the project rejection
method. Compare the reduced sampler to explicit tickets
before production and the distance to graph measurements.

Use IDs 3090–3097 for excluded validation. Reserve independent
cohorts of 2,048 histories, IDs 32000–34047 and 34048–36095.
Start at the bare triangle and read at 1, 4, 16, 32, 64 and
128 ticks of the first clock. Cap at 32 million changes per
history. Keep misses and withhold a pass on any censored
reading. Compute means and sample standard errors over
histories, using paired differences across readings.

- Require all mean count and distance predictions above
  within four standard errors of their outer limits.
  Expect doubling from 64 to 128 to multiply mean size
  by 3–5 and mean distance by 1.5–2.5. Require paired
  margins exceeding three standard errors, separately
  per cohort. This finite forecast is stronger than the
  order bounds.
- Require agreement of the second clock's mean and of
  its squared deviation about $j$ with $j$ and $2j$
  to within four sample standard errors at every reading.
  Require the fraction with zero ticks at 1 and 4 to
  agree with $2^{-j}$ within four binomial standard errors.
  Check the predicted mean $I=j$ by four sample errors.
  No estimates of speed or dimension follow solely
  from clock agreement.
- Later inspect how distances among uniform sites compare
  to the ear measurements. If they differ substantially,
  preserve the difference. No interpretation of this
  component as a three-dimensional universe is proposed.

## After the small distance check

All words through ten gave equality of the diameter
and ear separation. Keep that prediction for the held-out
inputs. At each reading draw 16 ordered pairs of distinct
current sites uniformly with replacement using
`(72, ID, 4, j)`. Measure by breadth-first search. Predict
their mean distance at 128 ticks is below half the mean
ear distance by three paired standard errors. Keep this
additional forecast separate from the original ones.

## Argument

With two ears the distance from the first ear to the
initial front is $(1,1)$. A new corner has distance
one plus the smaller distance to the previous front.
Only the endpoint named by the letter changes. Future
triangles cannot shorten old paths, since each new
corner joins an adjacent pair. The last ear adds one
to the minimum of the final pair.

The pair is always equal or differs by one. A constant
run alters the minimum at most once, and the first run
does not increase it. After any run that fails to
increase the minimum the updated side is strictly higher.
The next run then increases the minimum. Thus at least
$\lfloor r/2\rfloor$ and at most $r$ increments occur,
giving the claimed bounds.

**The ears realize the diameter.** Every vertex appears
in a consecutive interval of faces along the strip.
Nonadjacent vertices have disjoint intervals. For the
left vertex take the front immediately after its last
face. It is adjacent to both members of the front.
Any path from the first ear to the right vertex must
reach the front using at least one edge. Replacing this
prefix by the one edge from the left vertex shows that
moving the left endpoint to the first ear cannot shorten
the distance. Apply the same argument from the other
end. Adjacent pairs pose no problem.

Use [the strip scores](../u002/strip.md). The deterministic
bounds imply $1+Q/2\le D\le2+s$, including the triangle.
Summing the conditional gains to the first watch's $j$th
tick gives $\mathbb E Q_{\tau_j}\ge2j/5$ and
$\mathbb E s_{\tau_j}\le1+2j$. This uses finite mean
stopping time proved there, bounded score changes and
$\mathbb E I_{\tau_j}=j$ by summing the tick indicators
while still waiting. Hence

$$
1+j/5\le\mathbb E D_{\tau_j}\le 3+2j .
$$

The [disjoint votes](../u005/face_clock.md) predict the
second clock. These are separate expectation bounds on
diameter and site count. They are insufficient to infer
a dimension from a fit of one against the other.

### Validation

[The integer program](strip_clock.cpp) carries runs and
an index of their excess letters. A run has one duplication
vote plus a duplication and a collapse for every excess
letter. The direct enumerator reproduced the word output
multiset of all 17,918 tickets on 1,023 words through length
nine. It also rebuilt the graph and checked the ear distance
after every ticket. All eight excluded validation histories
completed in 1.10 s together on four workers. Length 11
and the three new long words passed the [independent
diameter test](check_strip_geometry.py).
