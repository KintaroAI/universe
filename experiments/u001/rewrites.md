# U-001b · Do loops make space expand?

The [tree pilot](README.md) left a concrete design question. We can let the
two children of a split share a neighbor to form a loop. Is sharing a
neighbor enough to increase the separation of existing points?

## Protocol

Recorded on 2026-12-28 before running the enumeration. This is a test of
one local event. It makes no assumption about how often that event occurs.

Take a finite, connected, simple, undirected graph with unit link lengths.
Put one passive marker on each original vertex. Measure shortest-path
distance in hops. A split replaces vertex $v$ by adjacent vertices $v,w$.
The old marker stays on $v$. Independently for each old neighbor, choose
one of three assignments.

| Assignment | Attached to $v$ | Attached to $w$ |
| --- | --- | --- |
| Keep | Yes | No |
| Transfer | No | Yes |
| Share | Yes | Yes |

Leave all other links untouched. A merge contracts an existing edge,
retains both markers on the resulting vertex, drops self-links and collapses
duplicate links. Let $s$ and $t$ count shared and transferred neighbors in
a split. Let $k$ count common neighbors of the merging endpoints. Write
$N$ for vertices, $m$ for links and $b=m-N+1$ for the number of independent
cycles.

### Predictions

1. A split changes $b$ by $s$. A merge changes it by $-k$.
2. For every pre-event pair, a split changes its distance by zero or one
   hop. A merge changes it by zero or minus one hop.
3. At least one pre-event distance grows if and only if $t>0$. A split
   with sharing but no transfer adds cycles without separating any old
   pair. A split with both sharing and transfer can do both jobs.

### Decision before running

Enumerate every connected labeled graph on two through five vertices.
For each graph, try every split vertex, every assignment of its neighbors
and every edge contraction. Independently recompute all pair distances
before and after the event. Verify that contracting the child link
restores the starting graph. Include coincident markers.

One counterexample rejects the corresponding universal prediction. Keep
the graph, event and pair for diagnosis. If all cases pass, check the
argument for arbitrary sizes before recording an exact model result. The
finite enumeration alone supports only a bounded observation. If the
predictions hold, keep sharing without transfer as a negative control and
test a transfer with sharing against simple insertion in the next dynamics
experiment.

## Result

All checks passed for the predictions recorded in `ecc0848`. Run
`python3 experiments/u001/check_rewrites.py` from the repository root
with Python 3 and the standard library. The [checker](check_rewrites.py)
enumerates each labeled graph once, each labeled split with its original
marker on the retained child, and each undirected contraction once.

| Vertices | Connected graphs | Splits | Merges |
| ---: | ---: | ---: | ---: |
| 2 | 1 | 6 | 1 |
| 3 | 4 | 72 | 9 |
| 4 | 38 | 1,656 | 144 |
| 5 | 728 | 71,400 | 4,140 |
| **Total** | **771** | **73,134** | **4,294** |

## Proof for arbitrary sizes

**Cycles.** A split adds one vertex, the link between the children and
one additional link per shared neighbor. Transfers replace links one for
one. Thus $\Delta b=(1+s)-1=s$. A merge removes one vertex, the contracted
link and one duplicate per common neighbor. Thus $\Delta b=-(1+k)+1=-k$.

**Distances.** Contracting an edge projects an old path to a walk of at
most the same length. Conversely, a shortest path after contraction visits
the merged vertex at most once. Lift that path back to the original graph.
Even if the path starts or ends at the merged vertex, at most one extra
crossing of the contracted edge is needed. If both markers merged, their
old separation was one. Hence a merge shortens any old distance by at
most one hop and never lengthens it.

Contracting the link between split children restores the original graph,
so reversing the argument bounds the distance change under a split by
zero and one. If no neighbor transfers, all original links remain and
every old path still exists. All old distances are then unchanged. If a
neighbor $x$ transfers, the old pair $v,x$ loses its direct link and now
has the two-hop path $v,w,x$. This proves the criterion.

## Consequence for the next test

A triangle built on a single old link is a counterexample to the idea
that more cycles imply expansion. A minimal example that permits both
effects starts with the path $x,v,y$. Transfer $x$ and share $y$. The new
triangle $v,w,y$ adds a cycle and the distance from $v$ to $x$ doubles.

The strict increase concerns markers on **all pre-event vertices**. At
later times some vertices have no original marker. Even a transfer can
then leave the tracked pairs unchanged. These bounds establish neither
sustained expansion nor an effective dimension. We need measurements
over many events to answer those questions.
