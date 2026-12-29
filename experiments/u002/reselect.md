# U-002a.14 · If we can reselect the circuit at every step

## Protocol before enumeration

Replace the [family](family_size.md) by a single
arbitrary nonzero binary assignment on any finite
connected graph. Transport it passively using the
same rule. Stop on its loss. Keep uniform distinct
moves including erasures. Allow all new choices
of detecting circuits on every snapshot. Write

- $g$ for the minimum length of any closed odd walk.
- $m$ for the number of unoriented simple odd
  circuits of length $g$.
- $U$ for all sites on any simple odd circuit of
  length **at most one longer**, and $h=|U|$.

Predict $U$ consists exactly of sites with shortest
odd return at most $g+1$. We expect an analogue of
unbounded peak size even without a chosen history.
Either some readings require arbitrarily long
walks at **every** site, or there are times with
arbitrarily many sites within one link of optimal
cost. Ask whether one link of slack can be removed.

### A price for changing multiplicity

Stop on loss or $h>M$ for any $M\ge4$. Before
exit, $4\le g\le M$ and $1\le m\le N=M!$.
For $c=M+2$, $R=(c+1)N^c$, try the score

$$
P=R^{g-4}(N/m)^c
$$

with a factor of $1/2$ if the entire graph is
a single minimum circuit, and exit value
$R^{M-3}$. Before relying on the absolute
scale, test the gain divided by the current
score. An erasure costs at most one in these
units. Predict that only erasures with removed
site in $U$ or the sole outsider of a minimum
circuit can hurt. There should be at most
$2(M+1)$ such erasure votes, including cases
of a shift to the bare graph.

For each birth let $d$ be the number of previous
minima that do not retain their length. Count
$d=m$ on a strict increase in $g$. Predict gain
at least $cd/m$ and $\sum d\ge2m$ away from
the bare cycle. Hence mean relative gain at
least $2/Z$ on $Z$ votes. Check the resulting
finite expectation and try to tighten the rate.
Record which conclusions would fail if $g$
alone were used as a score.

### Controls and holdouts

- Recompute simple circuits, all transported
  signs and all root lengths directly. Count
  votes on connected labeled graphs through
  five, then hold back six-site shapes and
  seven-site shapes. Check the claims on every
  nonzero sign class, including erasures with
  two parent choices. Use exact comparisons with
  $M=h$ and $M=n+1$ where $n$ is the current
  graph size. Test a subset of the scores if
  needed after checking the one-step conditions.
- Try one marked link with one short return
  path and many paths a link longer. Predict
  arbitrarily many erasures can create new
  minima without touching a current minimum.
  Test whether $m$ and $g$ alone then suffice
  for a uniform drift towards more expensive
  detection. Keep the earlier [equal-path
  construction](fan_repair.md) as control.
  Try to refute it using internally disjoint
  paths of lengths 3 and 4, with ears on the
  longer ones. Hold out counts 3, 8 and 32.
- Check key finite inequalities in Lean (V-024).
  If the bound holds, test which side of the
  length or multiplicity alternative accounts
  for observations in fresh worlds. Reserve the
  population, seed ranges, geometric comparisons
  and thresholds before numerical runs.

A growing number of possible reading sites is a
different observable from the size of the
smallest reading circuit. None of these static
tests provides an actual signal in flight.
