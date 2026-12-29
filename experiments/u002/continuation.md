# U-002b.08 · Does the advancing square need the whole strip?

## Protocol before tests

Try removing the prepared [strip](weights.md)
and one of its tests. Choose **any** occurrence
of these roles in any finite graph. No label
or numerical weight enters eligibility.

1. The tip $t$ has exactly three neighbors. Two
   of them $x,y$ touch. The other, $u$, touches
   neither. Require $x$ on at least two triangles.
2. Require a common neighbor $v$ of $u,x$ other
   than $t$. Subdivide $uv$ from $u$ sharing
   $t$, giving $w$.
3. Predict that the output always contains a
   qualifying square with roles
   $(t',x',y',u',v')=(w,t,u,v,x)$.
   Try dropping the condition on $x$ too.
   Compare the number of choices at the prepared
   end with and without it.
4. The incident link $tu$ is uncovered. Mark
   only that link for a separate diagnostic.
   Predict the new square reads the same old
   response. If the indicated continuation alone
   is followed, predict complete turnover every
   four births. Check these predictions on
   connected labeled graphs through five sites,
   then six- and seven-site shapes and the
   prepared sizes 11, 32 and 256. Include
   examples from natural graphs in later work.

The intervention forbids nonmatching moves.
Existence of **some** next move is weaker than
a particular lineage surviving when several
moves compete. Test this distinction explicitly
before any comparison with the full dynamics.

## The continuation is local

No preparation of the surrounding graph is
required **once the roles exist**. In the old
graph $t,u,v,x$ are distinct. The neighbor $y$
cannot be $v$ since it misses $u$. The absence
of $tv$ and $ux$ makes this a chordless square.
No triangle covers $tu$.

After subdivision the new site $w$ has neighbors
$t,u,v$. Of their three pairs exactly $tu$ is
linked. The old triangle $txy$ is intact and
$tuw$ is new, so $t$ lies on at least two
triangles. The links $vx$ and $xt$ remain.
These are precisely the requirements for
$(w,t,u,v,x)$. The same proof works without the
two-triangle condition. Repeating this chosen
successor replaces the four corners in order.
The old and new circuits have the same response
on every old assignment by a slide across
$tuw$. In particular the test on $tu$ stays
odd. The new exposed side for the next action
can be a different link than the transported
mark.

This proves indefinite **availability** of
some action when only these actions are used,
with no preparation beyond the initial local
occurrence. Following that particular successor
is an extra choice in the presence of competition.
With a single starting site the rule offers
no first change.

### Outcomes

All matching roles passed four successive
slides with the carried sign and complete
replacement, including the weaker rule.

| Graphs | Weak roles | Strong roles | Ordered competitors | Interrupted |
| --- | ---: | ---: | ---: | ---: |
| 38 at four | 0 | 0 | 0 | 0 |
| 728 at five | 240 | 120 | 240 | 240 |
| 112 shapes at six | 86 | 59 | 200 | 172 |
| 853 shapes at seven | 953 | 793 | 2,324 | 1,685 |

Competitors are pairs of strong roles with
different tips. An interruption means the second
specific tuple is no longer eligible after the
first acts. There may be another measurement
or even another tuple with the same tip. On
links 01, 02, 03, 12, 13, 24, 34 the choice
$(2,0,1,4,3)$ removes 43. This disables
$(3,0,1,4,2)$. This is the smallest possible
graph since each tuple needs five sites.

At all three reserved strip sizes removing
the triangle count gave two distinct actions.
The new alternative uses $v=n-8$. Keeping
the count gave exactly one. This weaker test
trades a condition for the need to select a
branch even in the prepared strip.

[Reproduction](check_continuation.py) uses
Python 3.12.3, integer sets, no seeds. NAS
`experiments/U-002b.08/validation/`. From
`experiments/u002` run

~~~sh
python3 check_continuation.py small
python3 check_continuation.py held
~~~

Next [test natural formation and competing updates](competition.md).
