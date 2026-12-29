# U-002b.05 · Can a protected family repair a missing link?

## Protocol before search

[Lifetime and turnover](prepared.md) give different answers.
Disturb one marked triangle in a graph grown from one under
[the local restriction](face_rule.md). Replace one of its
edges by two links through a new degree-two site, without
a third neighbor. The same [earlier damage](inverse_support.md)
is an external intervention. Reachability tests in this
note use integer counts and no random seeds.

1. Predict irreversible change of $J$ by minus the number
   of triangles on the damaged edge. Try a stronger invariant.
   Take even subgraphs over binary edge arithmetic, with
   triangles available as fillings. Let $b$ be the dimension
   of this cycle space modulo triangle boundaries. Predict
   $b$ is preserved on every permitted split and inverse,
   and a damaged link with $c$ common neighbors raises $b$
   by exactly $c$ in the closed class. Check all labeled
   inputs through five sites. Freeze code and reasoning
   before six, a book, a wheel and a four-clique.
2. Separately follow three role records as in the earlier
   repair test. On a split keep them still. On erasure
   follow a compatible survivor, exploring both when
   ambiguous. Coalescing two roles is a failure. Stop
   on first recovery of all three links. This is a
   **local** recovery test. The global change of $J$
   does not by itself defeat it. Starting on the square
   obtained from a damaged bare triangle, search for
   repair through a ceiling of seven. Order the live
   vertices as the three distinct marks plus freely
   permutable others. Retain a shortest witness if one
   exists. Check a second preparation made by damaging
   a boundary edge of the diamond. Extend only after
   reporting the smaller ceilings. Predict that local
   records can recover while a global defect remains.
3. For numerical growth require a matched control for the
   same initial triangle and the same missing edge. Keep
   a separate intervention that has an admitted direct
   inverse. Decide what counts as recovery, how the
   records move, the deadline, sample and validation
   before any random trials. Compare a locally equivalent
   detection with restoration of the original global
   structure. If exact constraints preclude recovery under
   the measurement, stop that arm at the proof.

## A hole count that every protected move preserves

Treat subsets of edges as binary vectors. Addition toggles
membership. Those with even degree at every site form
the cycle space. In a connected graph its dimension is
$\mu=m-n+1$. Fix a spanning tree. Each link outside it
has a unique fundamental cycle in that tree plus the link.
These cycles are independent on the extra links. Cancel
those links from any even subgraph and the remaining even
forest is empty, so the cycles span.

Triangle boundaries are even. Let $R$ be the rank of
their vectors. Then

$$
b=\mu-R,\qquad J=T-\mu=(T-R)-b.
$$

The first counts independent cycles after allowing sums
of triangular faces to fill them. The second does not
generally determine the first because the $T$ faces
can have dependencies.

Consider a permitted split. No sharing leaves both
$\mu$ and $R$ unchanged. An uncovered transfer with
sharing introduces a new face with an edge at the new
site and loses none. Both $\mu$ and $R$ grow by one.
With one common neighbor the sole face on the transferred
edge was independent of all the others, by that edge.
The two new faces are independent modulo the remaining
ones, by the two new links to the endpoints. Net rank
gain is again one. The reverse statements follow
immediately. Thus **every protected move preserves $b$**
and also preserves the number $T-R$ of independent
relations among the faces.

In the closed class, repeatedly remove a simplicial
vertex with at most two remaining neighbors. Removing
an ear takes one independent triangle with it and
lowers $\mu$ by one. Removing a leaf leaves both
unchanged. Consequently $R=T=\mu$ throughout the class.
The external damage keeps $\mu$ fixed and removes
exactly the $c$ faces on the chosen edge. Their
independence gives the claimed rise of $b$ by $c$.
Outside the class at least one rank is still lost,
since the removed edge had a nonzero coordinate only
on those $c$ rows. On the four-clique the loss is just
one even though two faces disappear. The defect changes
$J$ by $-c$ on all inputs. A protected evolution cannot
repair either global count after this damage.

## A local repair with a surviving hole

For fixed roles 0, 1, 2 and an extra site 3 replacing
link 02 by 03 and 23, the search found a four-change
repair. Use permanent names in this description.

1. Subdivide 01 with site 4 and share 2.
2. Subdivide 03 with site 5 and share 4.
3. Subdivide 35 with site 6 and share 0.
4. Erase 0, restore 46 and carry its role on 4.

The roles at 4, 1, 2 now form a triangle. The cycle
2–3–6–4–2 remains unfilled. The last choice of carrier
matters. Carrier 6 would fail. In the diamond preparation
first erase 0 into the additional site on 01, restoring
its link to 3. This gives the starting square with that
site in the role of 0.

[The search](check_scar.py) tried all distinct outputs
by constructing forward and reverse moves. It assigned
each allowed carrier to an erased role and dropped
coalescences. It then sorted the unmarked sites by
degree and contacts with the three roles and tried
every order within ties. Exhaustion at ceilings four,
five and six visited 1, 24 and 213 states from the square.
From the diamond the counts were 25 and 213 at five
and six. Both needed at least seven sites. Breadth-first
search there found shortest repairs of four and five
changes respectively. Shorter routes cannot leave the
ceiling for the square. The length-five diamond claim
is restricted to that ceiling.

### Reproduction

Standard Python 3 from the root. The search prints
each change followed by the old names in their new
canonical order. The rank check uses bit-vector row
reduction. NAS `experiments/U-002b.05/`.

~~~sh
python3 experiments/u002/check_scar.py search
python3 experiments/u002/check_scar.py 6
~~~

The held-out check at six sites, frozen at `38528ce`,
agreed on 330,600 permitted changes. Among 150,120
deletions of a link incident to at least one triangle,
34,545 raised $b$ by less than $c$ and none left it
unchanged. All 49,035 cases in the closed class raised
it by exactly $c$. The 16-site book and wheel passed,
as did the six damage cases on a four-clique. The next
test measures [actual rates of local repair](repair.md).
