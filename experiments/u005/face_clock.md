# U-005a.20 · Can clocks continue with protected links?

## Protocol before verification

The [face restriction](../u002/face_rule.md) can make a
contact ineligible for transfer. A clock left on that
link could stall. Test instead whether every site in
the closed class with at least two sites can choose at
least one available transfer outcome. Use the one-vote
clock, silent at one. Assume the record can follow a
compatible survivor when necessary and an observer can
see the edges among its neighbors. Compare a test
outside the class on a wheel and at a four-clique.

- For each site in the class predict that its neighbors
  induce a forest. Test whether at least one unit channel
  is available at the site. Confirm that active watches
  have unbounded cumulative readings almost surely. Try
  the sum of squared counts of uncovered incident edges
  as a potential. With $Z$ the actual number of votes,
  predict an upper bound on the time average of the
  expectations of $Z/n$ from each fixed initial state.
- For two binary watches that can always choose disjoint
  votes of the same weight, predict an exact negative
  binomial law for the second reading when the first
  reaches $j$. This should require no independent clocks,
  no separation assumption and no knowledge of global
  size. Test the premise on the two ends of the prepared
  strip. Check a counterexample if the watches can coincide.
- Enumerate labeled graphs in the class through five
  sites. Freeze the argument and code before six, and
  before larger stars, books with leaves, fans and
  triangle chains. Check the drift against all accepted
  outputs. No random draws. Use the independent
  [strip histories](../u001/strip_geometry.md) to check
  finite readings separately.

## The eligible contacts

At a live site in the [closed class](../u002/face_rule.md#a-closed-class),
its neighbors induce a forest. A shortest cycle in that
neighborhood would either make a four-clique with the
site or give an induced long cycle. In this forest the
degree at a neighbor counts common neighbors of its
edge to the center. An isolated vertex gives an uncovered
link. Nominate one of the center's sharing choices or
its blank option. A leaf gives an edge with exactly one
permitted subdivision. Either vote can be recognized
from the change at the center. The instrument can
reselect before each event. Continuing a record when
the center is erased remains an assumption.

Every nonempty forest has such an option. With at least
two neighbors either an uncovered edge is present or
at least two forest leaves each give half a birth credit.
Thus every site at $n\ge3$ has symmetric birth credit
at least one. A hub in a wheel has no such contact.
This limitation depends on the preparation.

## Bounding activity without charging every degree

Write $k_i$ for the degree and $q_i$ for the number of
incident uncovered links at site $i$. Put

$$
P=\sum_i q_i^2,\quad A=\sum_i k_i q_i,\quad
U=\sum_i k_i q_i^2 .
$$

At $n\ge3$, the local ledger gives
$n\le Z$, $A\le2Z$, $Z\le A+4n$ with $Z$ total votes.
Indeed the sum of degrees is at most $4n$ by successively
removing sites with at most two remaining neighbors.
There are at most $2n$ single-face links and at most
$2n$ erasures. By Cauchy–Schwarz, $A^2\le4nU$.

An uncovered transfer from $i$ with sharing removes
at least one uncovered incidence there. It gives the
child one and cannot increase any other site's count.
Hence $\Delta P\le2-2q_i$. There are exactly
$q_i(k_i-1)$ such votes at degree at least two. A
fallback adds four. A single-face subdivision changes
no uncovered count. Sum the upper bound of four per
birth and deduct $2q_i$ on each of the above sharing
votes. This gives $\sum_{\rm births}\Delta P\le4Z-U+n$,
allowing for degree-one sites in $U$.

An erasure can raise the uncovered count only on the
former neighbors of the erased site. The restored edge
and the possible loss of a triangle on a remaining
edge give at most two new incidences at each such
neighbor. Even for a site with $q$ already, this adds at
most $4q+4$ to its square. Each site can be erased in
at most two votes. Thus the increase summed over
erasures is at most $8A+32n\le48Z$. Now

$$
Z^2\le2A^2+32n^2\le8nU+32nZ,\qquad
\mathbb E[\Delta P\mid H]\le53-U/Z\le57-Z/(8n).
$$

The last conditional bound also holds at one and two
sites by inspection. Consequently

$$
\sum_{t<T}\mathbb E[Z_t/N_t]\le456T+8P_0.
$$

For $Y_s=Z_{2s}+Z_{2s+1}$ use $N_t\le n_0+t$. Over
$s=b,\ldots,2b-1$ the sum of $\mathbb E Y_s$ is at
most $(n_0+4b)(1824b+8P_0)$. The sum of their reciprocals
is at least $b^2$ divided by this quantity. At powers
of two these disjoint blocks contribute a divergent sum.
The [finite waiting bound and square-crossing argument](unbounded.md)
therefore apply here too. Continuous renewal of eligible
channels gives unbounded readings and pairwise relative
agreement almost surely.

## Exact distribution for two disjoint channels

Suppose two binary watches have the same conditional
probability on every change, and cannot both tick on
one change. They may both be silent. Require that the
next tick of either arrives almost surely after each
history under consideration. At each step while waiting,
the probabilities of a first hit of either color are
equal. Sum over the steps of the wait. The next color
is a fair bit conditional on the entire preceding
history. Repeat after each hit. This gives independent
fair colors even though the times between hits can be
very dependent.

Let $\tau_j$ be the first reading $j$ on watch X.
For $j\ge1$ count $j-1$ hits of X and $k$ of Y before
the last X. Thus

$$
\Pr(Y_{\tau_j}=k)=\binom{j+k-1}{k}2^{-j-k},\qquad
\mathbb E Y_{\tau_j}=j,\qquad
\operatorname{Var}Y_{\tau_j}=2j.
$$

The number of Y hits before each successive X has mass
$2^{-1-k}$ at $k\ge0$. Summing the geometric series
and its first two derivatives gives mean one and
variance two. Independent blocks add the moments.

Two observers of the same vote instead have exactly
equal readings, with variance zero at the stopping time.
Likewise a graph with only one birth output cannot
supply two disjoint transfer votes there. The two
boundary choices in the [prepared strip](../u001/strip_geometry.md)
are always distinct, including separate choices on
a triangle. The model still needs a means of comparing
remote records.

## Exact checks

[Direct graph changes](check_face_clock.py) were compared
to the locally predicted observable choices, including
the no-choice cases. The gain bounds were checked per
graph. Code and proof were fixed at `bd9b8b0` before six
and the larger tests. An ordered blocked contact has
two or more common neighbors.

| Sites | Graphs in class | Votes | Visible nominations | Blocked contacts |
| --- | ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 0 | 0 |
| 2 | 1 | 3 | 2 | 0 |
| 3 | 4 | 18 | 18 | 0 |
| 4 | 34 | 264 | 264 | 12 |
| 5 | 480 | 4,940 | 5,300 | 500 |
| 6 | 9,831 | 123,840 | 139,680 | 19,350 |

At 24 sites the star, book with leaves, fan and triangle
chain gave 529, 77, 45 and 26 votes. All passed. The
hub of a wheel and a four-clique site failed the channel
premise outside the class. Use standard Python 3.
NAS `experiments/U-005a.20/`.

~~~sh
python3 experiments/u005/check_face_clock.py 6
~~~
