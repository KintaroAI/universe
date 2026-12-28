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
