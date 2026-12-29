# U-001g.14 · Counting distinct changes by exact enumeration

## Before development

Follow the [protocol](distinct_moves.md) with no random draws. Keep
live identities and the full link set, including a single fixed
fresh label for each split. Compare complete counts $B,C$ with
distinct counts $B',C'$ on the same inputs. The observable here
is the conditional fraction of births per change without a ceiling.
Use a ceiling only in the test of detailed balance on shapes.

Predict $(B',C')=(1,0),(1,2),(4,1)$ on a singleton, a pair and
a three-site path respectively. For larger inputs test the proposed
triangle and neighborhood corrections, including the birth formula
at three sites. Require at most two instructions per output and one
distinct reverse on restoring the erased label. For every shape
transition require balance with mass $(B'+C')/|\operatorname{Aut}G|$.
Check all connected labeled inputs through five sites, then reserve
six for a frozen replication. Stop on a mismatch and report the
first input in increasing order of sites and links.

For $n\ge3$ compare the [old density floor](branch_bias.md) to
the following two candidate inequalities.

$$
B'+14(2n-m)\ge6C',\qquad 2B'\ge5C'.
$$

The first would give at least $6/7$ births at mean degree four
or higher. The second would give at least $5/7$ at any density.
As a negative control for the old $10/11$ threshold, use the
same 20-site five-hub fixture as the earlier study. Its 15 triangles
should remove 45 births and no mergers, yielding $255/285=17/19$.
Keep this prepared case separate from the exhaustive counts.

## Additional diagnostic before confirmation

After the first development run, add an exploratory test of
$74B'+1072(2n-m)\ge453C'$ on inputs with $n\ge3$ and $C'>0$.
Count violations and retain the first witness independently of
the two original predictions. Rerun development before freezing
the program. Keep the reserved inputs at six sites unopened.

## Development through five sites

**The birth fraction can move in either direction.** On a triangle
with one leaf, the three redundant births lower the fraction from
$11/13$ to $8/10$. On a diamond (four sites with one missing
link), six redundant births and two redundant deaths raise it
from $16/20$ to $10/12$. Neither example estimates how often the
growing model visits these shapes.

Each row counts labeled inputs. The lower, equal and higher columns
compare $B'/(B'+C')$ to $B/(B+C)$ separately on each input.

| Sites | Graphs | $B$ | $C$ | $B'$ | $C'$ | Lower | Equal | Higher | Minimum distinct fraction |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 1 |
| 2 | 1 | 2 | 2 | 1 | 2 | 1 | 0 | 0 | 1/3 |
| 3 | 4 | 18 | 6 | 15 | 3 | 0 | 1 | 3 | 4/5 |
| 4 | 38 | 384 | 72 | 300 | 60 | 12 | 20 | 6 | 3/4 |
| 5 | 728 | 14,200 | 1,920 | 10,840 | 1,500 | 180 | 323 | 225 | 13/17 |

The [checker](check_distinct.py) generated every split and tried
every oriented contraction, accepting a contraction only after
an actual split recovered the links. Grouping the outputs gave
11,157 distinct births and 1,565 distinct deaths across 772
inputs. Both directions recovered exactly the same set of one
or two possible parents. At the pair only one birth remains,
but the two possible singleton survivors differ. On the three-site
path both contractions erase the center and restore the same link.
This is the smallest exception to subtracting only the
degree-three cases from $C$.

Only after grouping did the checker compact gaps in labels and
use [permutations](check_detailed_balance.py) to identify shapes.
Every labeling yielded the same counts to every destination shape.
At ceiling five the 31 shapes form 14 components, with 14 shapes
reachable from one site. All 18 adjacent pairs balanced exactly,
covering one independent cycle after excluding stays. Outward
births count as stays in the transition matrix.

Only the complete five-site graph met the density threshold.
Both proposed inequalities held throughout their stated range,
and the extra diagnostic found zero violations on 558 eligible
inputs. The independent 20-site fixture gave $(B,C)=(300,30)$
and $(B',C')=(255,30)$, confirming the failure of $10/11$.

## Held-out six-site results

**Both proposed bounds passed.** All 26,704 six-site inputs
also passed the local counts and reverse checks. The split
fraction fell on 7,560, stayed equal on 7,987 and rose on
11,157. Across the 576 inputs with mean degree at least four
the minimum was $47/48$. The additional inequality had zero
violations among 20,637 eligible inputs.

| Inputs | Graphs | $B$ | $C$ | $B'$ | $C'$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Six sites only | 26,704 | 912,240 | 85,200 | 689,640 | 65,040 |
| One through six | 27,476 | 926,845 | 87,200 | 700,797 | 66,605 |

**The triangular prism attains $5/7$.** Join two triangles by
a matching. Each site has degree three and a single link among
its neighbors. There are 30 distinct births and 12 distinct
deaths. This is the first failure of the old correction with
the new counts, since $30+28(12-9)=114<120$. Its 60 labelings
and the complete six-site graph account for all 61 failures.
The prism has mean degree three. The 20-site control above
separately rules out $10/11$ at mean degree four.

With the ceiling at six, every one of the 109 adjacent shape
pairs passed detailed balance. The 143 shapes form 51 components,
with 58 shapes reachable from a singleton. Excluding stays gives
$109-143+51=17$ independent cycles. Balance on each pair implies
equal products in both directions around every cycle.

## Reproduction

Run from the repository root with Python 3 standard library.
The CPU development run took 0.69 s with CPython 3.12.3.
The second command took 44.60 s including confirmation on
frozen code `cd5d0a2`. The NAS record is
`experiments/U-001g.14/six.txt`.

~~~sh
python3 -B experiments/u001/check_distinct.py 5
python3 -B experiments/u001/check_distinct.py 6
~~~
