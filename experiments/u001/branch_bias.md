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

## The sharp count bound

**Many more splits than mergers follow from counting the
possibilities.** Put $k=\deg v$ and let $r_v$ count directions
that can erase $v$. Its birth count is $b_v=k\max(1,k-1)$.
The useful inequality is

$$
b_v+56\ge10r_v+14k.
$$

At degree two there are at most two legal directions, which
is enough. At degree three the [neighbor argument](bias.md#proof-of-the-sharp-bound)
gives at most two, with equality in the inequality if both are
available. Other degrees cannot be removed. At zero and one
the inequality is immediate. At four or higher the remaining
slack is $(k-7)(k-8)$, nonnegative for every integer $k$.
Sum over sites and use $\sum k=2m$. For $n\ge3$,

$$
B+28(2n-m)\ge10C,\qquad
p_{\rm split}\ge\frac{10-28(2n-m)/(B+C)}{11}.
$$

The [Lean proof](../../verification/Universe/Bias.lean) checks
the count inequality with $\sum k$ and its rational $10/11$
consequence when $\sum k\ge4n$. It uses ordinary inverse counts,
excluding the exceptional pair. The conversion to graph density
and probability interpretation are the written steps above.

The five-hub construction has 15 sites of degree three, all
with two legal directions, and five hubs of degree seven.
$B=300$, $C=30$. It attains $10/11$. Joining each of 20 sites
on a ring to its two nearest sites on both sides gives the
same 40 links and $B=240$, $C=0$. Thus $p=1$ is possible too.
Neither example fixes the probability for histories grown
from a singleton. [Direct enumeration](check_branch_bias.py)
checked 27,474 connected labeled graphs, 926,842 complete
splits and 87,198 exact inverses. Of these graphs 577 met
the mean degree threshold.

### A moving density and a local census

Starting at one site, the deficit $2n-m$ is initially two.
A singleton split adds one to the deficit, and returning
undoes that change. Every split with sharing adds two links
and leaves it unchanged. A fallback transfer with no sharing
adds one link. Its inverse removes one. Hence for $n\ge2$

$$
2n-m=3+F-H
$$

where $F,H$ count forward and reverse fallbacks, excluding
the singleton boundary. Do not automatically apply the exact
$10/11$ result at a measured mean degree of 3.99999.

For a more precise conditional probability let $L$ count
leaves, $A$ degree-three sites incident on one or two
triangles, and $T$ leaf links with other end of degree two.
The three neighbors of a degree-three site span zero to
three links. They have exactly two degree-one ends among
themselves if they span one or two links, and none otherwise.
The inverse test therefore gives the exact census

$$
B/n=\operatorname{Var}(k)+\bar k^2-\bar k+L/n,\qquad C=2A+T.
$$

Use population variance over sites. Only degree one needs the
extra term in the sum of $k(k-1)$. A leaf can take back its
degree-two neighbor, giving the other term in $C$.

### Replaying the two uniform cohorts

[Replay](replay_bias.cpp) tracked $H$ from the inverse choice
independently of the link count. The deficit held after every
one of 148,577,300 actions. All 768 saved crossings matched
the earlier ledgers and the two local formulas. These are
means at 1,048,576 sites with one standard error across
64 histories per row.

| First ID | Deficit | Degree variance | $A/n$ | $B/n$ | $C/n$ | Next split probability |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 576 | 6.25 ± .23 | 3.06275 ± .00087 | .382265 ± .000048 | 15.06268 | .76453 | .951695 ± .000006 |
| 640 | 6.25 ± .20 | 3.06517 ± .00101 | .382303 ± .000045 | 15.06510 | .76461 | .951698 ± .000006 |

The lowest corrected floor among these final graphs exceeded
.909089. The additional precision of the census comes from
**measuring** the degree variance and active triangle fraction.
Those numbers explain the instantaneous bias, leaving their
origin open. The observed fraction over a whole history is a
separate quantity. Test both on new starting graphs.

## Reproduction

Use Python 3 with NumPy and g++-12 from `experiments/u001`
after [U-001g.09](balanced_growth.md). The CPU replay took
22.9 s using 48 OpenMP workers with integer checks. The
[summary](analyze_bias.py) uses float64. NAS
`experiments/U-001g.10/` holds results and the executable.

~~~sh
mountpoint -q /data || exit 1
root=/data/universe/experiments
w=$root/U-001g.10
mkdir -p "$w"
python3 check_branch_bias.py
g++-12 -std=c++17 -O3 -fopenmp -Wall -Wextra replay_bias.cpp -o "$w/replay_bias"
OMP_NUM_THREADS=48 "$w/replay_bias" "$root/U-001g.09" > "$w/replay.csv"
python3 analyze_bias.py "$w/replay.csv"
~~~
