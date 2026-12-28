# U-001g.10 · Why do so many legal moves split?

## Protocol before the bound check

[Uniform legal choices](balanced_growth.md) gave about 95.17%
splits at a million sites. The value is exploratory. First ask
how much follows from the mean degree alone, independently
of the distribution of sampled histories.

Keep the same legal moves on a finite connected simple graph.
Let $B$ count all complete splits and $C$ all directed inverse
moves. Set $n$ equal to sites and $m$ equal to links.
For $n\ge3$ predict

$$
B+28(2n-m)\ge10C.
$$

At mean degree at least four this forces $B/(B+C)\ge10/11$.
Expect the constant to be sharp at mean degree four. Try five
hubs forming a complete graph and five disjoint triangles.
Attach the three vertices of triangle $i$ to distinct hubs
$i,i+1,i+2$ modulo five. Compare a graph at the same density
with no inverse moves. These are prepared graph tests. No claim
of accessibility from the singleton is presumed.

Verify the bound using only the integer degree and the
[local inverse criterion](inverse.md), and independently using
direct recovery on all connected labeled graphs of three
through six sites. Require the density correction to account
exactly for any shortage of two-link moves along a trajectory.
Check the resulting identity at every saved crossing of
the earlier uniform cohorts. Retain failures. Leave any more
precise prediction of 95.17% to independent preparations.
