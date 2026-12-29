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
