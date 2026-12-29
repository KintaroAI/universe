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

## Results

**Both cohorts passed every screen.** In confirmation,
doubling the first watch from 64 to 128 multiplied mean
size by 3.88 and mean diameter by 2.03. At 128 ticks the
average uniform pair was only about a quarter of the
diameter apart. The two ears sample an extreme separation.

Each group has 2,048 independent histories, with one standard
error over histories. Mean diameter uses hops. Each random
distance averages 16 pairs per history before taking the
mean. The other clock reads at the first watch's crossing.

| First ID | Ticks | Sites | Diameter | Random hops | Other clock |
| --- | ---: | ---: | ---: | ---: | ---: |
| 32000 | 1 | 6.02 ± .08 | 2.46 ± .02 | 1.38 ± .01 | .97 ± .03 |
| 32000 | 4 | 21.11 ± .35 | 5.15 ± .05 | 2.44 ± .02 | 3.91 ± .06 |
| 32000 | 16 | 192.11 ± 2.14 | 18.56 ± .12 | 6.25 ± .04 | 15.79 ± .13 |
| 32000 | 64 | 2,670.16 ± 16.43 | 76.64 ± .27 | 20.42 ± .10 | 63.71 ± .25 |
| 32000 | 128 | 10,444.33 ± 46.85 | 155.51 ± .38 | 38.93 ± .18 | 127.78 ± .35 |
| 34048 | 1 | 6.13 ± .08 | 2.47 ± .02 | 1.40 ± .01 | .98 ± .03 |
| 34048 | 4 | 22.30 ± .38 | 5.33 ± .05 | 2.49 ± .02 | 4.05 ± .06 |
| 34048 | 16 | 197.42 ± 2.22 | 18.92 ± .12 | 6.34 ± .04 | 16.02 ± .12 |
| 34048 | 64 | 2,680.37 ± 16.78 | 76.64 ± .26 | 20.37 ± .10 | 63.78 ± .24 |
| 34048 | 128 | 10,394.05 ± 44.86 | 155.34 ± .37 | 39.12 ± .18 | 127.83 ± .35 |

The intermediate 32-tick screen also passed, with mean
counts 701.56 ± 5.80 and 711.16 ± 6.19 and diameters
37.59 ± .18 and 37.94 ± .18. At 128 the other watch's
mean square error about 128 was 253.17 ± 8.06 and
247.66 ± 7.64, compared with the prediction of 256.
At 1 and 4 ticks it was still silent in 1,032 and 132
histories in development, 1,034 and 123 in confirmation,
compared with expected counts 1,024 and 128. The final
mean conditional exposures were 127.91 ± .25 and
127.76 ± .25. There were 967 and 901 worlds with a
return to three before the final reading. The result
therefore concerns the current diameter, including changes
of the reference ears.

### Reproduction

From `experiments/u001` use g++-12 and Python 3.12.3.
The [analysis](analyze_strip_clock.py) uses binary64 for
exposure and means. Trajectories use integer ticket logic.
Code `5039632`. NAS `experiments/U-001g.16/`. The cohorts
ran concurrently in 4.36 and 4.21 seconds with 40 CPU
workers each. All 1,841,965,127 and 1,839,936,482 changes
were accepted. Maximum history lengths were 2,336,432
and 2,197,973 respectively.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-001g.16
mkdir -p "$w"/{bin,validation}
python3 check_strip_geometry.py 11
g++-12 -std=c++17 -Wall -Wextra -Werror -O3 -fopenmp strip_clock.cpp -o "$w/bin/strip_clock"
"$w/bin/strip_clock"
OMP_NUM_THREADS=4 "$w/bin/strip_clock" 3090 3098 > "$w/validation/strip.csv"
for first in 32000 34048; do
  time OMP_NUM_THREADS=40 "$w/bin/strip_clock" "$first" "$((first+2048))" > "$w/$first.csv"
  python3 analyze_strip_clock.py "$w/$first.csv" "$first" 2048
done
~~~
