# U-002b.02 · Can a triangle protect another without a label?

## Protocol before enumeration

The [loss calculation](descendants.md) singles out one cause
of failure. A split inside one triangle can break other
triangles on the same edge. Try one neighbor restriction on
the [distinct change rule](../u001/distinct_moves.md). When
transferring $uv$ with third choice $y$, require **every
common neighbor of $u,v$ to be $y$**. With no common neighbor
all previous options remain. A blank requires none. Require
exactly the same test on the recovered smaller graph for
each inverse. Retain both boundary actions. There is no
marker, field, fitted probability or new site type.

Enumerate connected labeled graphs through five sites. Freeze
the code and argument before six. Compare to distinct changes
without this restriction. Use direct link outputs, forward and
backward. No seeds. Check all of these predictions.

1. For a connected input let $n,m,T$ count sites, edges and
   triangles. The new test should be equivalent to conserving
   $T-(m-n+1)$ on every move. One direction of exact local
   growth then has a fast inverse test. Expect all original
   inverses on graphs with no induced cycles longer than
   three and no four-clique to pass.
2. Check closure of that class, starting from one. Predict
   that beyond the singleton at least one bridge remains
   in this component. Try to reach a bare triangle. Check
   separately a prepared triangulated polygon, starting
   from the three-cycle. Predict exact survival of at least
   one member of the initial triangle family after every
   finite number of changes there. This initial condition
   supplies the protection if the singleton cannot enter it.
   Reserve larger fan, strip, ring, book and four-clique
   controls. Report absorbing graphs even outside the class.
3. Count birth and death votes in the closed class. At
   $n\ge3$ predict nonnegative drift including at each
   individual site with symmetric parent credit. Test a
   stronger uniform positive fraction and look for equality
   cases before fixing a time budget. Check compatibility
   of the old one-channel watch on a protected edge. A
   single violation defeats the corresponding statement.

Compare the two dynamics numerically from one and from
the prepared triangle only after establishing the controls.
A constructed immortal example in a disconnected class
cannot explain persistence from one quantum.

## Additional predictions from the local cases

Write $B,C$ for restricted votes and $D=B-C$. Before any
enumeration, sharpen the test.

- Expect $D\ge0$ at three or more even outside the proposed
  class. Within it expect $D\ge2$ and $nD\ge2C$. A fixed
  positive drift in size should fail. Test a fan with one
  hub and $k\ge4$ sites on an open path. Predict $B=k+1$,
  $C=k-2$.
- Close the path into a rim, keeping that hub. Predict an
  exactly fair walk on rim lengths $k\ge5$ with forced
  reflection at four. All descendants of a marked triangle
  in this preparation should keep the hub forever. It is a
  negative control for turnover despite absolute protection.
- Check whether the first crossing of a size above two in
  the unrestricted process always leaves at least one
  allowed birth. If so, run the intervention in U-002a.06.
  Use the same eight-times-final-size diagnostic cap. Report
  all misses. Unlike the unrestricted test, a miss need
  not be a program error. Predict positive family survival
  and turnover differences against the unrestricted copy
  by three paired errors at the two primary endpoints.
  Any cap miss withholds a pass on that comparison.

## What the restriction conserves

Set $J=T-m+n-1$. On an ordinary birth across $uv$ let
$c=|N(u)\cap N(v)|$ on the old graph. The change in triangles
is $1+\mathbf 1_{\text{common }y}-c$. The child makes one
triangle with its acting parent and $y$, and a second one
exactly for a common $y$. Every old triangle through $uv$
is gone. The change in $m-n+1$ is one. Thus $\Delta J=0$
exactly for $c=0$ or $c=1$ with that unique common choice.
Fallback and singleton births have no common neighbor
and leave both counts fixed. For an erasure of $w$ restoring
$uv$, check that every member of
$(N(u)\cap N(v))\setminus\{w\}$ also touches $w$. Any such
member can only be the shared $y$ in the reverse split.
This is the same test on the smaller graph.

Both compatible instructions on an ambiguous change
pass together or fail together. Each allowed move has
the reverse with the same edge test. In particular a vote
exists on every state reached from one, and after even
one move from any active state. A first arrival from below
at a larger size in the unrestricted process also guarantees
activity. The new child has at least one incident edge with
at most one common neighbor. The complete graph on four
sites has no moves, so some preparations have to be excluded.

## A closed class

Consider connected graphs with neither a four-clique nor
an induced cycle of length at least four. Induced means
there is no edge between nonconsecutive vertices of the
cycle. Call this class $\mathcal C$.

- An edge with no common neighbor is a bridge. Otherwise
  a shortest alternate path would give an induced long
  cycle. If the common neighbor $y$ is unique, every
  alternate path must use it, by the same shortest-path
  test with $y$ removed.
- Splitting a bridge leaves a bridge at the transferred
  end. The other two new links, if sharing occurs, form
  a triangle on an existing edge. A split with common
  $y$ replaces a single face by two. Any new long cycle
  through the child has a chord to $y$ or between an
  endpoint and $y$. Nor can removing $uv$ expose a long
  induced cycle elsewhere. That would require two internally
  disjoint alternate paths between $u,v$. No four-clique
  can contain the child because its two endpoints are
  no longer linked.
- When erasing $w$ restores $uv$, any other common neighbor
  besides $w$ must touch $w$. Otherwise these four vertices
  gave an induced four-cycle. Thus every unrestricted
  erasure in $\mathcal C$ passes. The restored link can
  have at most one common neighbor, so creates no four-clique.
  If it completed an induced long cycle, insert $w$ back
  between $u,v$. Its possible third neighbor on the cycle
  would be adjacent to at least one of $u,v$. If it lies
  next to that endpoint in the cycle and is adjacent to
  just that endpoint, bypass the endpoint using its link
  to $w$. This leaves an induced cycle of the original
  length. In every other case either there is already a
  chord of the proposed cycle or reinsertion gives a
  longer induced cycle. All cases contradict the hypothesis.

Hence $\mathcal C$ is closed. A birth in this class
preserves the **presence** of a bridge above one site.
Splitting a bridge may cover a second bridge with a
triangle but leaves at least one. Splitting a single
face affects no bridges. By the reverse test the same
is true of erasures above two sites. The boundary pair
has a bridge. A bare triangle is therefore unreachable
from one, even with unlimited temporary growth. Both
preparations have $J=0$. The conserved integer alone
does not classify components.

## Population and local activity

On an arbitrary input at $n\ge3$ give site $i$ of degree
$k$ the birth credit

$$
b_i=\max(1,k-1)\#\{\text{incident edges with }c=0\}
 +\tfrac12\#\{\text{incident edges with }c=1\}.
$$

Let $r_i$ count distinct erasures of $i$. Degree two with
a leaf neighbor gives two uncovered edges and at most one
erasure. A degree-three site with one link among neighbors
has two edges with one common neighbor each, one uncovered
edge and at most two erasures. With two links among neighbors
it has two single edges and one double edge in this count,
giving one vote against at most one erasure. No other
site can be erased. Consequently $b_i-r_i\ge0$ on **all**
inputs. A site charged with two erasures has surplus at
least one. A link with two common neighbors may never
transfer. The old nominated transfer clock on such a link
has zero rate while that configuration lasts.

In $\mathcal C$, at least two sites have a clique of
neighbors when $n\ge2$. Here is a direct argument. In a
complete graph choose any two. Otherwise take two
nonadjacent sites and a minimal separating set between
them. Each member of the separator has a neighbor on
both of their sides by minimality. The separator is
a clique, since two nonadjacent members would have
shortest connecting paths through each side making an
induced long cycle. Recurse on each of these two components
together with the separator. If such a graph is complete,
choose any site outside the separator. Otherwise induction
supplies two **nonadjacent** sites with clique neighborhoods,
at most one inside the separator. The chosen outside sites
keep the same neighborhoods in the full graph and are
nonadjacent to each other. This proves the strengthened
induction for noncomplete inputs. Since four-cliques are
absent, each selected site has degree at most two. Both
give surplus at least one and neither can be erased at
$n\ge3$. This argument also justifies testing membership
by repeatedly removing a site with a clique of at most two
remaining neighbors. Restoring such a site can create
neither forbidden configuration.

Thus in $\mathcal C$, $D\ge2$ and $C\le n-2+D$, counting
one potential loss per remaining site and charging each
second loss to the surplus. This gives $nD\ge2C$.
A fan with $k$ vertices on the path and one central hub
has $k+1$ outer birth edges. Its $k-2$ internal path
vertices have one erasure each. At $k\ge4$ nothing else
qualifies. Drift $3/(2k-1)$ tends to zero. Uniform positive
drift across shapes fails.

## Reaching high populations

On any active state the function $V(n)=n^2$ for $n\ge2$
with $V(1)=3$ has conditional gain at least one. This
follows from $1+2nD/(B+C)$ above two. At the pair the
probabilities $1/3,2/3$ give exactly one and a singleton
also gains one. Sum up to arrival at $h$ or a finite
cutoff to obtain $\mathbb E\tau_h\le h^2-V(n)$ from
any smaller active start. In $\mathcal C$ the function
$1/(n+1)$ has nonpositive drift above two by $nD\ge2C$.
The probability of returning to $k\ge2$ from $h>k$ is
at most $(k+1)/(h+1)$. Applying this after increasingly
high crossings proves escape from every fixed size almost
surely in this class. No fixed linear simulation cap
follows.

## Two protected controls

A triangulated polygon starting from the bare triangle
stays in that class. A birth subdivides a boundary edge
and joins the new site to the third corner of the adjacent
face. An interior edge has two common neighbors. The only
erasures are boundary sites of degree three incident to
two triangles. They undo exactly such a subdivision.
There are always boundary edges.

Every internal split of a tracked face must share its third
corner. A legal corner erasure with two links among its
neighbors always leaves a compatible replacement in the
other face. Thus every family has at least one continuation
at every step. This protection is a direct consequence of
the restriction and preparation.

Connect the ends of the fan's path into a rim. At $k\ge4$
each spoke lies in two faces and each rim edge has one
possible birth. Each rim vertex has one potential erasure,
allowed for $k\ge5$. At four its two rim neighbors share a
second site opposite the erased vertex, blocking recovery.
Hence the rim length follows a symmetric nearest-neighbor
walk with forced reflection at four. Every tracked family
survives, yet no descendant can ever lose the hub. Perfect
survival here fails even the weakest full turnover test.

## Direct checks

[Every labeled output](check_face.py) satisfied the local
criterion, invariant, activity after unrestricted births
and component tests. Zero $J$ outside $\mathcal C$ and
absorbing states were both observed. Equal positive counts
first appeared at six sites, including the five-site rim
with one hub. The extra cost of the restriction is thus
substantial even when the integer agrees.

| Sites | Inputs | In class | Zero $J$ outside | Old votes | Births kept | Deaths kept | Stuck | $B=C>0$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 0 |
| 2 | 1 | 1 | 0 | 3 | 1 | 2 | 0 | 0 |
| 3 | 4 | 4 | 0 | 18 | 15 | 3 | 0 | 0 |
| 4 | 38 | 34 | 0 | 360 | 228 | 60 | 1 | 0 |
| 5 | 728 | 480 | 15 | 12,340 | 6,160 | 1,140 | 11 | 0 |
| 6 | 26,704 | 9,831 | 2,112 | 754,680 | 293,640 | 36,960 | 381 | 72 |

Fans and wheels of rim lengths 4, 5, 7, 16 and 31 matched
the counts. At 17 sites the book had 30 births and zero
deaths, the strip had 17 and two, and the unfilled ring
had 34 and zero. The four-clique was stuck.

~~~sh
python3 experiments/u002/check_face.py 6
~~~

Python 3 standard library, code and argument frozen at
`ed7b878`. NAS `experiments/U-002b.02/`. Continue with the
[same starting worlds under two rules](family_trials.md)
and a [separate test from the beginning](prepared.md).

[V-014](../../verification/Universe/Faces.lean) checks
the scalar conservation test, surplus reduction, finite
budget and return inequality. Identifying eligible graph
votes, the closed class, protected continuations and
passage to infinite time are written arguments. Run
`.venv/bin/python tools/verify.py` from the project root.
