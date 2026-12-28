# U-001e.05 · A second geometry test using diffusion

## Protocol before controls

The [ball-growth test](scale.md) counts all vertices within a given
distance. A walker also responds to how neighborhoods connect to one
another. Check whether these two probes tell a consistent story.
This adds a **diagnostic**, not a law for light, matter or physical time.

Freeze a graph. Start a walker at a uniformly sampled site. Each step
stays put with probability one half, otherwise follows one uniformly
chosen incident link. The stay option avoids a period-two oscillation on
a bipartite graph. Estimate the probability $P_t$ of being back at the
start after $t$ steps, and the finite-time spectral dimension

$$
d_s(t)=-2\log_2(P_{2t}/P_t).
$$

At equilibrium the average over uniform starting sites is $1/N$ since
the stationary probabilities sum to one. Exclude times for which
$P_{2t}<10/N$ or fewer than 2,000 returns remain across a cohort.
Retain the underlying counts and flag excluded times.

### Exact control

On a periodic grid of side $L$ in $d$ dimensions, a step acts on a
Fourier mode with wave numbers $k_i=0,\ldots,L-1$ by multiplication by

$$
\lambda(k)=\frac12+\frac1{2d}\sum_{i=1}^d\cos(2\pi k_i/L).
$$

Each positive or negative unit shift contributes opposite phases.
The uniform average of the return probability is the normalized trace,
hence the mean of $\lambda(k)^t$. Before the walk reaches the periodic
boundary, the quadratic fall of the eigenvalues near zero wave number
gives a region of width proportional to $t^{-1/2}$ in each dimension
that dominates this mean. The resulting $t^{-d/2}$ motivates the slope.
We can check the finite grids by direct summation without relying on
the approximation.

Use sides 4,096 (1D), 256 (2D) and 128 (3D). Test dyadic times from
1 to 4,096. At every time, require the observed return count to be
within five binomial standard deviations of the exact mean or five
counts, whichever is larger. Require the exact slopes at $t=16,32,64$
to recover each supplied dimension to 0.2. Compare complete walk
counts on CPU and both GPUs for identical random inputs on smaller
cases, including an irregular graph. Determine the production walk
budget from device throughput on controls alone and freeze before
measuring the unseeded graphs.

### Prediction

On a graph grown from one site by uniform transfer and sharing, we
expect the 80% and 95% graphs to differ in their return probabilities.
Include the simpler pure-split limit to see which features require
contraction. A match of this slope with three would describe transport
on a frozen graph. It cannot rescue a failed ball-growth test by itself.

### Control allocation

Use $2^{22}$ walks on each grid with ID 500, repeated identically on
both cards. Use cuRAND Philox with seed formed from the trial ID shifted
left 32 bits, dimension shifted left 24 bits and vertex count combined
by bitwise OR. Use the zero-based walk number as subsequence, offset
zero. Rejection sampling gives an unbiased start and choice among
twice the site's degree, with one half of the outcomes assigned to
staying put. Separately replay 4,096 walk histories each on a path
and on an irregular graph using the same raw Philox inputs on the CPU.
