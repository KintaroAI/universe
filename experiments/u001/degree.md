# U-001e.04 · Why does degree matter under a uniform rule?

## Predictions before enumeration

The 80% and 95% experiments produced very different [maximum
degrees](scale.md#neighborhood-growth). Test whether uniform local
choices hide reinforcement. Keep transfer with sharing, unit edges,
an arbitrary probability $a_v$ of choosing split parent $v$ and a
uniform first neighbor. Keep a degree marker at its existing site
and follow its image through contraction.

Write $k_i$ for the degree of $i$, $T_i$ for the number of triangles
through it, $T$ for the total triangles, $m$ for links and $\beta$
for cycle rank. For each connected simple graph on at least two
vertices, we predict the following conditional means.

| Observable | Given a split | Given a uniform edge merger |
| --- | --- | --- |
| $\Delta k_i$ | $\sum_{v\sim i,\ k_v>1} a_v/k_v$ | $[\sum_{v\sim i}(k_v-2)-3T_i]/m$ |
| $\Delta\beta$ | $\sum_{v:k_v>1}a_v$ | $-3T/m$ |

Check each entry by exact enumeration of actual marked degrees and
cycle counts under both vertex and edge parent selection on all 771
connected labeled graphs with two through five vertices. Stop at a
counterexample. Seek a proof if enumeration agrees.

### Sharp limiting case

For pure splitting with uniform oriented edges and **no leaves**,
we predict proportional reinforcement with no additional rate input.
A site of degree $k$ gains one with probability $k/(2m)$. Each new
site starts at three. After $t$ splits the expected degree of an
original site should be

$$
k_0\prod_{j=0}^{t-1}\left(1+\frac{1}{2m_0+4j}\right).
$$

This grows with exponent $1/4$. We predict that the expected fraction
at each fixed degree $k\ge3$ tends to
$1440/[k(k+1)(k+2)(k+3)(k+4)]$. This is a limiting **control** with
the merge process disabled. Any prediction for $p<1$ needs its own
argument.

Test on independent triangle and four-cycle starts with no feedback
parameter. Use 128 development and 128 fresh trials per start, 4,096,
65,536 and 262,144 splits. Record the first site's degree, its mean and
standard error, and the empirical frequencies for degrees 2–10. At
each size require the first-site mean and the mean frequencies to
agree with the **finite recurrence** within four trial standard errors.
At the final size also compare the mean frequencies with the stated
limit to absolute tolerance 0.001. Preserve failures. Do not infer
a law for the maximum degree from a single marker.

### Rare-site diagnostic before simulation

No new site has degree two. The expected number of original sites that
keep degree two becomes small. If every trial observes zero, the
standard error is zero. Retain this as a failure of the specified
four-standard-error check. Also compute the exact probability of that
outcome as a separate diagnostic. Given that $j$ selected original sites
still have degree two, their chance of all surviving the next split
unchanged is $1-j/(n+2i)$ after $i$ events. Inclusion and exclusion
give the probability that **none** survive in 128 trials,

$$
\left[\sum_{j=0}^n(-1)^j {n\choose j}
\prod_{i=0}^{t-1}\left(1-\frac{j}{n+2i}\right)\right]^{128}.
$$

Use cycle sizes $n=3,4$, IDs 0–127 for development and 128–255 for
confirmation, and site stream keys (2, n, 100, ID, 4), with the
[previous generator](dynamics.md#reproduction).

## Proof of the local identities

**Split.** Transferring one edge from the parent replaces its lost
neighbor with the child. The transferred neighbor also breaks even.
Only the shared neighbor can gain a link. Given a parent of degree
$k_v>1$, first exclude one neighbor uniformly and then choose from
the rest. By symmetry each old neighbor has probability $1/k_v$
of being shared. Sum over possible parents for the first entry.
Exactly one cycle is added if a second neighbor exists, proving
the second. With edge sampling $a_v=k_v/(2m)$, so a site's probability
of gaining a neighbor is its number of **non-leaf neighbors** divided
by $2m$.

**Merge.** If edge $iv$ is contracted the new degree at the marker is
$k_i+k_v-2-c_{iv}$, where $c_{iv}$ counts common neighbors. Summing
the change over incident edges costs two common-neighbor terms per
triangle through $i$. Edges away from $i$ cost a further unit precisely
when they join two of its neighbors. This counts every triangle through
$i$ once more. Finally, [L-004](../../LAWS.md) removes a cycle for every
common neighbor of the contracted endpoints. Summing over all possible
merges counts every triangle three times.

**Check.** [Enumeration](check_degree.py) agreed on 3,806 marked sites
in all 771 graphs for each of the two parent samplers and the merge.
A high degree alone is insufficient. At the center of a star every
neighbor is a leaf, so the split gain probability is zero.

## Proof for pure splits without leaves

No old degree decreases and every child has degree three. Thus no
leaf appears, the new edge count is $m_0+2t$, and the conditional
mean of the next marked degree is the current degree times
$1+1/(2m_0+4t)$. Iterating expectations gives the stated product.
Its logarithm is $\frac14\log t+O(1)$ by summing the first-order
term and bounding the remainder by a convergent sum of squares.
Only the **expectation** is being described.

Let $H_k(t)$ be the expected count at degree $k$. The same argument
gives a closed recurrence with $H_1=0$,

$$
H_k(t+1)-H_k(t)=\mathbf{1}_{k=3}
+\frac{(k-1)H_{k-1}(t)-kH_k(t)}{2m_0+4t}.
$$

To see why this has a limit in fractions, put $x_t=H_k(t)/(N_0+t)$.
Its increment is $(A_t-B_tx_t)/(N_0+t+1)$, where induction on $k$
gives $A_t\to\mathbf{1}_{k=3}+(k-1)f_{k-1}/4$ and $B_t\to1+k/4$.
Here $f_{k-1}$ is the previous limiting fraction. Eventually the
update takes a convex average of $x_t$ and $A_t/B_t$. The weights
on the latter have divergent sum, so the weight on any fixed past
vanishes. This proves convergence to the ratio of the limits.
Starting at $f_2=0$ gives $f_3=4/7$ and then
$f_k=(k-1)f_{k-1}/(k+4)$, proving the formula above.

The recurrence needs only the total link count and the degree
histogram because the child degree and the probability of a gain
are fixed by the rule. Mergers bring neighbor degrees and triangles
back into the calculation. Extrapolating the pure-split exponent to the
80% or 95% runs would omit those effects.

## Simulation check

All 60 comparisons per cohort passed in [the network simulation](degree.cpp)
using the [finite recurrence](analyze_degree.py). Largest absolute
standardized residuals were 3.15 in development and 2.38 in confirmation.
At the final size, all degree fractions were within 0.000056 of their
limits. The two starting graphs gave different expected degrees for
their original sites but nearly identical overall frequencies.

| Start | Expected degree of site 0 | Confirmation mean ± SE | Fraction at 3 | Fraction at 4 | Fraction at 10 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Triangle | 43.638 | 40.977 ± 2.339 | 0.571449 | 0.214248 | 0.005971 |
| Four-cycle | 39.942 | 39.844 ± 2.370 | 0.571403 | 0.214341 | 0.005995 |
| Limit for fractions | — | — | 0.571429 | 0.214286 | 0.005994 |

In confirmation each starting shape retained just one degree-two site
across its 128 final graphs. The forecast probabilities for zero were
51.4% and 32.3%. No zero-variance failure occurred, but the standard
error test has little resolution for this rare event.

### Reproduce

GCC 13.3, OpenMP, Python 3.12.3 standard library. These are independent
CPU trials. Code and sample sizes fixed at `dc65f6e`.

~~~bash
set -euo pipefail
mountpoint -q /data
src=experiments/u001
out=/data/universe/experiments/U-001e.04
mkdir -p "$out"
python3 "$src/check_degree.py" | tee "$out/enumeration.txt"
g++ -std=c++17 -O3 -fopenmp "$src/degree.cpp" -o /tmp/degree
export OMP_NUM_THREADS=12
/tmp/degree 0 > "$out/development.csv"
/tmp/degree 128 > "$out/confirmation.csv"
for cohort in development confirmation; do
    python3 "$src/analyze_degree.py" "$out/$cohort.csv" > "$out/$cohort-analysis.csv"
done
~~~
