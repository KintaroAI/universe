# U-002a.15 · How small a region could reveal the old distinction?

## Protocol before tests

Even an extensive [family of circuits](fan_trials.md)
might have a shortcut through sites it never used.
Allow **any** region in the current graph. Keep
the same passive binary tests, counting a positive
response on any consistent old assignment when
several are considered. Let a ball be all sites
within $r$ ordinary links of a center and all links
between those sites. It reads the distinction if
it contains **some** closed walk giving a positive
response. The center can be off that walk.

1. Predict a ball at $x$ reads at radius $r$ exactly
   when $L(x)\le2r+1$, with $L$ the shortest odd
   return to its actual center. Predict the minimum
   possible radius **and** the minimum possible
   whole-graph diameter of any reading set of
   vertices both equal $\lfloor g/2\rfloor$, for
   global minimum length $g$. A shortest circuit
   should have the same pair distances as a bare
   polygon. Try both parities and long tails.
2. A faster exact calculation may be possible than
   searching from every root. In the two-copy graph
   let $D(u,x)$ be the distance from copy zero of
   $u$ to copy zero of $x$. Predict

$$
L(x)=1+\min_{uv\ {\rm marked}} (D(u,x)+D(v,x)).
$$

   Test this for arbitrary vertex flips and when
   all signs are pooled one assignment at a time.
   Check both characterizations in Lean (V-025).
   Prove a consequence for where observations can
   be localized in the full process using the
   [near-minimum argument](reselect.md).
3. Check every connected labeled graph through
   five, six- and seven-site shapes and prepared
   cycles with tails at lengths 4, 5, 12 and 13.
   Exhaustively minimize diameter on subsets of
   the small graphs. Try cases with the center
   off a shortest circuit. Use a cycle of length
   five sharing one link with a square. Mark the
   shared link. Predict radius two works everywhere
   on their union, including the length-five arc.
4. Use a fresh study of one chosen sign on the
   [previous detector](fan_trials.md) only after
   the exact checks. Compare the theoretical
   minimum with the actual radius from the original
   record and the diameter of the whole family.
   Count near-optimal sites and test whether a
   local instrument of fixed size can still find
   old information at the final crossing. Keep
   static access separate from receipt of a message.
   Freeze thresholds and allocation before starting.

## Small checks

The reused distance table indexes roots by site,
with starting copy zero implicit. Corrected a
key error in the new reader and repeated. At
four and five sites there were 1,844 checks of
the rooted prediction, 820 readable sets and
3,024 changes with all old responses at once.
No partial losses in that last test, so require
a positive control at six.

## Geometry of a reading

If the center has an odd return within $2r+1$
links, every site on it is at most $r$ links
away along the shorter side. Conversely take
a shortest-path tree from the center. Every
site in the ball is accessible inside the ball.
If the sign on every internal link agreed with
the difference of the two tree path sums, all
closed walks there would be even. A disagreement
gives an odd tree walk with at most $2r+1$
links. This proves the test including centers
off the circuit. It is [formalized in
Lean](../../verification/Universe/Ball.lean).

The least possible radius over all centers is
therefore $\lfloor g/2\rfloor$. Any reading set
of diameter $D$ lies in the ball of radius $D$
about any of its members. A shortest odd
circuit attains the lower bound. More precisely,
a shortcut between two of its vertices strictly
shorter than both arcs would create two shorter
closed walks of opposite parity. Hence that
circuit preserves **all** its intrinsic polygon
distances as ordinary graph distances.

The endpoints formula follows by cutting at the
first marked edge. Everything before it and the
remaining suffix have even parity. Conversely
joining two even paths through the mark gives
an odd return, allowing repetition. One search
per endpoint suffices to recover every return
length, regardless of the number of observing
sites. With many marks the cost advantage
can disappear. The [Lean factorization](../../verification/Universe/Ball.lean)
does not require a triangle condition.

### Implication for a fixed instrument

These results hold for a list of old assignments
by taking the best length over the list. The
[unbounded peak result](reselect.md) now has
a precise local interpretation. Fix a radius
$r$. If a reading of surviving old information
is always possible **somewhere** with that radius,
then $g\le2r+1$ always. All $h$ sites with
$L(x)\le g+1$ can read inside radius $r+1$.
Therefore, almost surely on indefinite survival,
**either there are times when no radius-$r$
instrument can read, or arbitrarily many centers
can read at once with one extra layer.** These
centers need not be widely separated. The
statement also applies after any finite start,
by conditioning and taking a countable union.
The instrument is allowed a complete static
snapshot of its ball. Message delivery requires
a different experiment.

## Reserved results

The [checker](check_ball.py) at `d89416c` found
792 root tests and 881 readable sets among six-site
shapes. Seven-site shapes gave 10,906 root tests
and 24,559 readable sets. Isometry passed for
334 and 5,089 shortest circuits, with repeated
tests under different sign classes. The prepared
cases passed 57 root checks. All three sites on
the longer arc of the length-five control gave
the same optimal radius two as the four sites on
the square. The endpoint formula matched every
root, including after the deterministic vertex
flips. See also the [pooled dynamic checks](reselect.md#extension-to-any-surviving-old-response).

Python 3.12.3, integer arithmetic and exact
fractions. NAS `experiments/U-002a.15/validation/`.
The reserved test took 4.17 s from `experiments/u002`.

~~~sh
python3 check_ball.py small
python3 check_ball.py held
~~~

Next [test the actual radius and replacement of all old sites](ball_trials.md).
