# U-002a.16 · What repairs a genuinely lengthened square?

## Protocol before tests

Test [response to a perturbation](../../RESEARCH_PLAN.md#from-geometry-to-physical-laws).
Keep uniform distinct changes from one. Identify
an uncovered link $uv$ on an unfilled square.
Place the usual diagnostic sign on that link.
Every shortest odd circuit then goes through
it. Force both arms to lose **all** four-link
readings, and ask if an actual old reading comes
back. A different unfilled square does not
qualify. This is more demanding than using a
shortcut at any length, and different from
return to radius two.

Pick an oriented $uv$ and a neighbor $y$ of
$u$ off all current shortest odd circuits.
Introduce $w$ between $u$ and $v$, placing the
sign on $wv$. Compare two graphs differing in
one link.

- Include $wy$. This is an admitted birth.
- Leave out $wy$. This is a matched external
  subdivision, as in the [triangle
  injury](scar.md).

Each should have minimum odd length five. Keep
the old process without any restrictions or
preference for repair from then on. Count a
return at the **first** subsequent change giving
minimum length four, anywhere. Record which link
was restored and whether it came from erasing
the inserted site.

### Predictions before the exact counts

1. A birth cannot repair and loss of the sign
   is impossible before repair. A repairing
   erasure must restore a link completing a
   four-link odd circuit. Detect that closing
   path using only the two endpoint neighborhoods.
   Compare with complete parity searches.
2. In the first vote list let $H$ count all
   erasures giving repair and $Z$ all possible
   changes. Predict for every such matched pair
   $H_+\ge H_-+1$, with plus for the admitted
   intervention. Try the stronger equality
   too. The counts give the chance per unit
   **expected** nominated tick at the first
   change. They need not predict eventual
   survival or a fixed number of updates.
3. Predict that dividing by $Z$ can **reverse**
   the comparison. Prepare the marked link with
   $r$ disjoint alternative paths $u,a_i,b_i,v$,
   a triangular ear on every $a_i b_i$ and a
   single high-degree neighbor $y$ of $u$ bearing
   $2r-1$ leaves. Predict $H_-=2r$ and $H_+=2r+1$,
   $Z_-=6r^2+19r+3$ and $Z_+-Z_-=4r+3$ for
   $r\ge3$. Expect the external arm to win per
   change from $r=7$ onward.
4. Check every eligible directed case on all
   connected labeled graphs through five.
   Hold back six- and seven-site shapes, a cycle
   with an external leaf, a square with an
   alternative longer arc, and the high-degree
   construction at $r=3,6,7,8,12$. Use exact
   integer comparisons. On the larger construction
   count births by degree and triangle totals and
   enumerate erasures. Try to refute any stronger
   claim before studying natural graphs.

Only after these checks freeze a paired simulation
of the two injuries on the same natural unmarked
starts. Compare immediate cause, total repair,
persistence of recovery, actual turnover and
the number of opportunities in the initial graph.
Record interventions separately from endogenous
events. A positive contrast due solely to an
admitted inverse cannot by itself establish a
self-repairing material structure.

## Five-site outcome and proof

No four-site graph offered a third site away
from all shortest paths. All 240 pairs on five
sites had at least **two** extra votes. Equality
with just the direct inverse failed. On a square
with a leaf at $u$, only the admitted arm has
any repair. It has two in 21 votes. One erases
$w$, the other erases $u$. The external case
has zero in 15. The shared triangle can help a
neighbor disappear. Keep the larger examples
to test the lower bound and normalized reversal.

### What changes at the first vote?

In the external arm every detecting circuit
through $w$ must use both its links, so the old
minimum rises from four to five. In the admitted
arm a surviving four would require the selected
$y$ on a shortest old circuit by the
[projection rule](fan_repair.md#growth-alone).
All old minima now lift to length five. Additional
length-five circuits are possible.

A repairing erasure must contract a corner
of a length-five detecting circuit, restoring
the link between its two rim neighbors. This
follows by lifting the new four-link circuit.
The converse follows by transporting its sum.
No sign can fail at length five, since every
new triangle constraint lifts to a walk of at
most four links. Hence until the first return,
each erasure need only test the restored link
and three-link paths joining its endpoints.
A loss of the sign before return is an error.

Each external repair vote also works in the
admitted arm. All five-link circuits from the
external arm remain present. They avoid $y$.
The site $w$ cannot be erased in the external
arm since neither of its neighbors is a leaf.
Any other successful erasure removes a corner
of degree three, which must have an additional
neighbor adjacent to at least one of its two
rim neighbors. Adding $wy$ never removes this
condition and changes no degree of the candidate.
This argument counts restored link and erased
site, allowing the identity of the contracting
parent to differ. Then the direct inverse
restoring $uv$ supplies one more vote.

### An example separating denominators

For the prepared hub $r\ge3$, the junctions
and $y$ have degree above three. Each internal
pair and its ear contributes eleven distinct
births in the sum of degree weights less triangle
incidences, plus four erasures. Two of these
restore a shorter route. The external arm adds
two birth votes at $w$ and no erasure there.
Degrees $r+2,r+1,2r$ at $u,v,y$ and the $2r-1$
leaves give the remaining contribution. Thus

$$
H_-=2r,\qquad Z_-=6r^2+19r+3 .
$$

Adding $wy$ increases birth weight by $4+4r$
before subtracting three incidences of a new
triangle. It creates two erasures at $w$, only
one of which repairs. All other eligibility
counts are unchanged. Hence

$$
H_+Z_- - H_-Z_+= -2r^2+13r+3 .
$$

The sign changes between six and seven. The
example is a prediction for the held-out checker.

## Reserved results

[Exact comparison](check_stretch.py) at `e701651`
passed all inclusions of the external repair set
in the admitted one. For the 112 six-site shapes
there were 73 eligible directed examples. In 59
the gain exceeded one. There were no reversals.
The 853 seven-site shapes gave 1,018 examples.
In 776 the gain exceeded one. The square with
a leaf reproduced its initial result. The square
with a longer arc went from zero of 24 to four
of 35 repairing votes.

**The ranking already reverses at seven sites.**
Use links 03, 04, 05, 06, 12, 15, 16, 25, 26
and 34. Take $u=0$, $v=5$ and $y=3$. Recovery
has probability $6/39$ after the external change
and $7/47$ after the admitted one. Interchanging
3 and 4 or 5 and 6 gives all four reversals
among the shape representatives. Every smaller
eligible shape passed the opposite weak inequality.
The larger hub examples gave differences after
cross multiplication of 24, 9, −4, −21 and −129
at the five registered sizes, matching every
formula.

This separates opportunities at the first change
from probability at the first change. It also
motivates tracking repairs from other erasures
in the [paired histories](stretch_trials.md).

### Reproduction

Python 3.12.3, integer arithmetic, NAS
`experiments/U-002a.16/validation/`. From
`experiments/u002`, the reserved test took 6.69 s.

~~~sh
python3 check_stretch.py small
python3 check_stretch.py held
~~~
