# U-001g.12 · Can every finite world grow from one site?

## Protocol before the constructive tests

[L-018](inverse.md) leaves graphs with no allowed direct
contraction. In [the probability audit](balance.md) a population
ceiling isolated many states. Ask whether any finite **unmarked
shape** is actually unreachable from a singleton if extra splits
are permitted. Use the same transfer, sharing, inverse and small
boundary rules. Every legal move has positive probability under
all three measures. Ignore history labels and instruments.

### Predictions

1. An ordinary split and a different legal inverse can move
   one end of a link to an adjacent vertex, provided the new
   link is absent. Use these slides to connect all connected
   graphs on the same vertex set with the same number of links.
2. Allow temporary growth. Predict every connected simple
   graph on $n\ge3$ sites has a path from one site with at most
   **$n+4$ simultaneous sites**. Try ordinary expansions to
   $N=n+2$, then change the link count using the no-sharing
   action and its inverse. The complete graph should require
   all four spare sites. Consider the first time the deficit
   $2n-m$ reaches the required value after the final three-site
   path. Check whether an ordinary split can create a new leaf
   adjacent to a degree-two vertex.
3. Construct actual paths to every connected labeled target
   through five sites and all complete graphs through twelve.
   Independently check every consecutive pair by direct
   forward generation in the smaller graph. Test all slides
   on connected labeled graphs through five. Compare with
   the finite unmarked component counts through a ceiling of
   seven. Reserve larger stress cases after the small tests.
   A failed construction is a failed algorithm. A path to
   a complete graph at a smaller ceiling defeats sharpness.

A path means a positive probability for a finite sequence.
It gives no guarantee of typicality, practical arrival or
recurrence. In particular, it does not rescue fitted geometry.
If the construction holds, assess the consequences for
conserved quantities defined solely by instantaneous graph
shape and for interpretations of the prepared starting tests.

## Small tests and reserved cases

The small test passed. [The construction](reachability.py)
reached all 772 labeled targets through five, including
the singleton, in 62,957 total transitions. Every transition
passed an independent search over forward actions. All 6,894
possible slides passed. Every complete target of size 3–12
required a peak of $n+4$ in the constructed history.
[The independent component search](check_reachability.py)
obtained the following counts, from all forward splits
quotiented by isomorphism with reverse arcs added.

| Ceiling | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Reachable shapes | 1 | 2 | 3 | 5 | 14 | 58 | 470 |
| All connected shapes | 1 | 2 | 3 | 10 | 31 | 143 | 996 |

The three-site triangle first became accessible at seven.
Before stress testing, reserve [the five 127-site starts](starts.md)
and the [20-site extremal graphs](branch_bias.md). Check
every step by a separate split implementation, considering
all orderings of the new child's neighbors as possible parent,
transferred and shared site. This avoids iterating over
irrelevant choices at a hub. Record maximum size and length
of the constructed paths. There is no claim of shortest length.

### Reserved results

[The separate verifier](stress_reachability.py) accepted
each step. The 20-site hubs and degree-four ring took 475
and 403 moves, each with peak 24. For the five 127-site starts
the peak was 131 and the counts were 3,890 (path), 3,894
(tree), 3,886 (cycle), 3,628 (star) and 2,222 (ring).
These examples are reachable at a later visit to the target
population. Only the path among those five can occur at
**first** arrival. A first crossing must end in a split, so
there must be at least one legal contraction. The [initial
counts](starts.md) are zero for the other four. The path
itself grows from one site by repeated fallback splits.

## Construction for arbitrary size

**One component contains every finite connected shape.**
Use graph isomorphism to name the sites at each step. Names
can be reused after removal. Each forward operation below
has its legal directed inverse. Thus a reversed path of
shapes is an allowed path under each sampler.

### 1. Move one end of a link

![A split adds w and moves x to w. Absorbing w into y leaves x linked to y and the original star becomes a path.](slide.png)

Each site shows its [local signed count](../u005/charge.md).
[Rebuild the example](plot_slide.py) with Matplotlib 3.11.2
by running `python3 plot_slide.py slide.png` in this directory.

If links $vx,vy$ exist but $yx$ is absent, split at $v$,
moving $x$ and sharing $y$. The new site $w$ has neighbors
$v,x,y$. It can be erased into $y$ because their only common
neighbor is $v$. The two steps exchange $vx$ for $yx$. This
is a slide along $vy$ and needs one spare site.

### 2. Connect graphs at equal site and link counts

Choose the same center in both graphs. While a site is missing
from its neighborhood, some site is at distance two, by
connectivity. Slide that site to the center, preserving earlier
center links. Both graphs can now be represented by the full
central star plus equal numbers of extra links.

Any replacement $vx\to yx$ between outer sites is possible.
If $vy$ is absent, first slide the spoke from $v$ to the
center along the center–$y$ link to give $vy$. Perform the
replacement. Slide $vy$ back to restore the missing spoke.
The three outer sites are distinct.

Choose a surplus extra link $vx$ and a missing one $uy$.
If they meet, perform one replacement. If disjoint and
$xu$ is absent, use $vx\to xu\to uy$. If $xu$ exists, use
$xu\to uy$ first, then $vx\to xu$. Either way the intermediate
status of $xu$ is restored and the mismatch decreases by one.
Finally reverse the slides that put the target into star form.

### 3. Change the link count at a fixed population

At $N\ge3$ sites and $N-1\le m\le\binom{N-1}{2}$ links,
some vertex has two neighbors. Perform an ordinary split.
There are now $N+1$ sites and $m+2$ links. By step 2 arrange
them as any connected core on $N-1$ sites and $m$ links
with a two-link tail attached. The core exists because a
tree needs only $N-2$ links and we have at most the complete
graph count. Let the leaf absorb its degree-two neighbor.
This is a legal reverse fallback. The result has $N$ sites
and $m+1$ links. Peak population is at most $N+2$ since
the slides at $N+1$ need one spare.

### 4. Meet in the middle

From the singleton grow to a pair, then a path of three.
Expand that path and separately the desired $n$-site target
to $N=n+2$ with ordinary splits. The two link counts are
$2n$ and $m_{\rm target}+4$. Both are at most

$$
\binom{N-1}{2}+1=\binom{n+1}{2}+1,
$$

since $n\ge3$ and $m_{\rm target}\le\binom n2$. Use step 3
on the sparser side until counts agree. Connect by step 2,
then reverse the target side. No stage needs more than
$N+2=n+4$ sites. The singleton and pair are immediate.

## Why four spare sites are necessary

For $K_n$, $n\ge3$, let $D_*=2n-\binom n2$. The deficit of a
state with $s$ sites and $m$ links is $D=2s-m$. Begin at the
last three-site path after leaving the pair. Here $D=4>D_*$.
Every successful path to $K_n$ has such a start. A stay cannot
help. By [the link ledger](branch_bias.md), only a reverse
fallback can first lower $D$ to $D_*$ in this part of the path.

After that step the graph has a leaf. At size $s$ it can
have at most $\binom{s-1}{2}+1$ links. Thus
$D\ge 2s-\binom{s-1}{2}-1$. This lower bound is nonincreasing
for $s\ge3$ and equals $D_*+1$ at $s=n+1$. We must therefore
have $s\ge n+2$. The preceding size was $s+1\ge n+3$.

Suppose the peak were only $n+3$. At that peak we need a leaf
adjacent to a degree-two site, ready for the reverse fallback.
Entry to the peak must have been a split from $n+2$. It cannot
have been a fallback, which would have required the deficit
to equal $D_*$ already.

An ordinary split cannot create that tail if none existed.
The new site has degree three. Old degrees are unchanged
except the shared neighbor gaining one. There are no new leaves.
If the shared neighbor used to be a leaf, its two neighbors
now have degrees at least two and three. Any new link touches
the new site, so an old degree-two site cannot acquire a new
leaf neighbor. Consequently the tail already existed at $n+2$.
Deleting it leaves at most $\binom n2$ links in the core.
With the tail the count was at most $\binom n2+2$. But entry
by ordinary split requires the previous deficit to be $D_*+1$,
hence the count was $\binom n2+3$. This contradiction proves
the matching lower bound.

[Lean](../../verification/Universe/Ceiling.lean) proves the
obstruction for a larger family of count histories satisfying
the two deletion bounds and the tail implication. In its
notation $j=s-3$. The peak with a removable tail has deficit
at least $D_*+2$. The reduction of graph moves, the upper
construction and its corollaries are written arguments.

## Consequences and limits

- A shape with no immediate contraction can still reach one
  site by first growing. A hard ceiling changes the components.
- Every shape occurs with positive probability along a finite
  history. The proof makes no claim of appreciable frequency.
  The [infinite mass argument](balance.md) now applies to the
  entire unrestricted state space of finite connected shapes.
- If a function of the present unmarked graph is unchanged
  on **every** legal move, following the constructed path
  shows its value is that of the singleton. It is constant.
  This covers arbitrary shape functions. A quantity conserved
  only in expectation, a local continuity relation with
  boundary sources, a history record or a new state variable
  requires its own test. No physical energy conclusion follows.

## Reproduction

From `experiments/u001` with the Python 3 standard library.
The small suite and the reserved suite took about 5.4 and
1.2 seconds. NAS `experiments/U-001g.12/` holds text results.
Run the [formal checks](../../verification/README.md) from
the repository root.

~~~sh
python3 check_reachability.py
python3 stress_reachability.py
~~~
