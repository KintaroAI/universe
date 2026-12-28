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
