# U-005b.02 · Does a conserved charge imply a bounded flux on links?

## Protocol before the field test

On a snapshot of the [neutral ordinary model](../u001/ordinary.md)
write $q_v=4-k_v$ and $\sum q_v=0$. Ask if the state itself
can support an antisymmetric real number $F_{uv}=-F_{vu}$ on
each link, with $\sum_{v\sim u} F_{uv}=q_u$ at all sites.
This is a diagnostic divergence equation. The [event current](charge.md)
has a different role, explaining **changes** of $q$. Neither
a long-range force nor a specific field is included in the
graph rule. No field influences sampling.

1. Let $\lambda$ be the minimum possible maximum absolute
   flux on any link. Predict it equals the maximum, over
   nonempty proper sets of sites $S$, of
   $|\sum_{v\in S}q_v|/|\partial S|$, where the denominator
   counts links leaving $S$. Require a feasible flow and
   an attaining cut for every answer, with a special case
   for zero charges. Check against every cut of every
   connected labeled neutral graph through seven vertices.
2. Test the natural unit choice, $|F|\le1$. Predict this is
   equivalent to an orientation with exactly two outgoing
   links from every site. Compare to independent orientations
   on small graphs. Predict a split can preserve this property
   starting at the complete graph of five sites, but its
   reverse need not. Seek the smallest obstruction and test
   whether any fixed larger ceiling survives across shapes
   without leaves.
3. Compare growing neutral graphs from the complete five-site
   seed with a pure split control. Under pure splitting retain
   uniform selection of the complete ordinary splits. Use
   fresh graph IDs and determine an affordable scale after
   exact small checks and timing. Expect unit flux failures
   in growing ordinary graphs even in some without leaves.
   The first two [validation graphs](../u001/ordinary.md)
   already had zero and one leaf at 65,536, respectively.
   Never condition the primary test on absence of leaves.

Use integer residual capacities and compare exact rational
answers. Any mismatched primal or cut certificate halts
production. If unit flux holds only for the control, explain
the loss on a specific legal inverse before adding new rules.

### Validation and frozen trials

[The cut and orientation controls](test_flux.cpp) passed.
Two independent validation IDs 3020–3021, with pure and
mixed continuations, took 11.33 s on two CPU workers through
65,536. Both ordinary graphs required more than unit capacity
there, including one without leaves. The pure cases stayed
below one. These cases are excluded from outcomes.

Use two cohorts of 64 histories per arm, IDs 7200–7263 and
7264–7327. Sample at 127, 4,096, 16,384 and 65,536. The mixed
sampler has [the original keys](../u001/ordinary.md) and a
cap of eight times final size. The pure arm always splits,
drawing from the same streams for parent, transferred neighbor
and sharing choice, with no event draw. Require all arrivals,
both certificates, and no unit failure in any pure control.
Predict more than half the mixed histories will require above
unit capacity at 65,536, by three graph standard errors in
both cohorts. Require at least one such example with no leaf
in each cohort. Report the exact capacity distribution and
all smaller crossings. No fit or force law is part of the test.

## The exact capacity test

Write $b(S)$ for the number of links crossing the boundary
of $S$. Summing the divergence equation cancels every
internal link. Therefore any feasible capacity $c$ must obey

$$
c\ge\lambda_*=\max_{\varnothing\ne S\subsetneq V}
\frac{|Q(S)|}{b(S)},\qquad
Q(S)=\sum_{v\in S}(4-k_v).
$$

Connectedness makes all these denominators positive. For
sufficiency, put capacity $c$ on each link in each direction.
Attach a source to positive sites and negative sites to a
sink, with capacities equal to the respective magnitudes.
Try to send the full positive total. A saturated supply
gives a solution by taking the net flow on each link.
Otherwise, take the sites reachable from the source via
unsaturated forward or cancellable reverse flow, after
no further augmenting path exists. At this cut all outgoing
capacity is exhausted and no incoming flow can be cancelled.
The shortfall is exactly $Q(S)-c\,b(S)>0$. This contradicts
$c\ge\lambda_*$. With rational capacities multiply through
by a common denominator. Each augmentation increases an
integer, so the finite procedure terminates. This suffices
since $\lambda_*$ itself is rational.

The [solver](flux.hpp) starts at zero capacity. After each
shortfall it takes the new ratio of the witnessing cut.
Ratios strictly increase through a finite set. At the final
capacity both the feasible signed flow and the previous cut
are checked by integer arithmetic against the original graph.
When every site is neutral, zero flow suffices immediately.
This computes the optimum over **all** fields on that graph.
It does not prescribe how a physical field would be selected.

### When are unit links sufficient?

An orientation with outdegree two solves the equation by
unit signs, since outdegree minus indegree is $4-k$. Conversely
if $|F|\le1$, on each link assign fractions $(1+F_{uv})/2$
to endpoint $u$ and $(1-F_{uv})/2$ to $v$. Each link assigns
a total of one and each site receives two. In the bipartite
incidence graph of links and sites, edges carrying noninteger
fractions cannot have degree one in the fractional subgraph,
since all sums are integers. If any remain, there is an even
cycle. Adjust alternate entries by opposite amounts until one
more entry becomes integral. This preserves all sums. Repeating
gives a unique owner **on each link of the resulting assignment**.
Orient away from each owner. Many such assignments can exist.

Pure splitting from $K_5$ preserves this property. Initially
orient links from $i$ to $i+1,i+2$ modulo five. Replace the
transferred directed link by a directed two-link path in the
same direction and point the new shared link from the child
to the shared neighbor. All old outdegrees are unchanged and
the child has exactly two outgoing links.

### A single inverse breaks the representation

For a neutral graph $Q(S)=4|S|-2m(S)-b(S)$, where $m(S)$
counts internal links. By complement symmetry the unit
criterion is equivalent to $m(S)\le2|S|$ for every subset.
It holds automatically through six sites, since every
proper subset has at most five sites.

Take the complete graph on 0–5 without links 1–2 and 3–4.
Attach leaf 6 to 0. The cut of that leaf requires capacity
three. Split 0, transferring 5 and sharing 6. In this
eight-site graph a unit orientation exists. The inverse
turns the optimal capacity **from one to three** in one
move. Both shapes are reachable under [ordinary neutral moves](charge.md).
A single orientation for all possible continuations was
never assumed.

There is no universal upper bound even in graphs with no
leaves. Attach a cycle of length $l\ge3$ by one bridge to a
core on $r=l+5$ sites with $2r+l-1$ links. A cycle on the core
plus enough distinct chords suffices. The graph has $2(r+l)$
links. The outer cycle has total charge $2l-1$ and just one
exit. Tested examples at lengths 3, 8, 32 and 128 required
capacities 5, 15, 63 and 255 exactly.

## What happens under growth?

The exhaustive controls covered 116,631 connected labeled
neutral graphs of sizes five through seven and 14,666,290
nontrivial cuts. At seven, 4,410 of 116,175 connected graphs
rejected a unit field. Independent orientation enumeration
agreed in every case. The two larger cohorts used code
`c0ba258`. The denominators below are whole graphs.

| Sites | Mixed failures / 64, first 7200 | Of leafless cases | Mixed failures / 64, first 7264 | Of leafless cases |
| ---: | ---: | ---: | ---: | ---: |
| 127 | 1 | 0 / 63 | 0 | 0 / 64 |
| 4,096 | 8 | 5 / 61 | 4 | 2 / 62 |
| 16,384 | 33 | 16 / 47 | 22 | 10 / 52 |
| 65,536 | 53 | 13 / 24 | 53 | 11 / 22 |

Both final proportions were 82.81%, with lower three-error
scores of 68.55%. The frequencies of exact capacities
$1,3/2,5/3,2,3$ were respectively 11, 1, 4, 8, 40 and
11, 2, 2, 7, 42. No pure control failed. Final pure median
capacities were .926 and .925. The observed maximum of
three under mixed growth does not override the unbounded
family above. The simultaneous event current remains one
unit even when no unit field represents the state.

### Reproduction and cost

From `experiments/u005` with g++-12, Python 3.12.3 and
NumPy 2.4.2. [Simulations](flux.cpp) and certificates use
integer counts, [analysis](analyze_flux.py) uses exact
ratios and float64 summaries. NAS `experiments/U-005b.02/`.
Both cohorts reached every crossing in 28.17 and 28.58 s
on 40 workers. Mixed histories took 4,643,560 and 4,642,696
actions plus 949,423 and 949,532 internal redraws. Pure
histories took 4,193,984 actions per cohort.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-005b.02
b=$w/bin
mkdir -p "$b"
for exe in test_flux flux; do
  g++-12 -std=c++17 -O3 -Wall -Wextra -fopenmp "$exe.cpp" -o "$b/$exe"
done
"$b/test_flux"
OMP_NUM_THREADS=2 "$b/flux" 3020 3022 16 > "$w/validation.csv"
for first in 7200 7264; do
  time OMP_NUM_THREADS=40 "$b/flux" "$first" "$((first+64))" 16 > "$w/$first.csv"
  python3 analyze_flux.py "$w/$first.csv" "$first" 64
done
~~~
