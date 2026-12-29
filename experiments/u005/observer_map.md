# U-005a.26 · Which observers can detect an old loop?

## Protocol before checks and trials

The [equal-length experiment](paired_returns.md) placed
every source at the old record. A low return rate there
could miss a region where the sign remains easy to read.
Start a separate probe at **every** site on an identical
graph history. Distinguish a static distance from delivery
on a changing graph.

Use one new unfilled square detected as in [the one-bit
study](loop_bit.md). Observe at 1, 4, 16, 64 and 256
times detection size. Call the number of sites $n$.
For each source $h$, find the shortest odd closed walk
length $L_h$ and the number of such directed walks $W_h$.
Call $g=\min_h L_h$ and let $C$ be the sites attaining
that minimum. Find which original sites are in $C$
and how far other sites are from $C$. Predict

$$
g\le L_h\le g+2d(h,C).
$$

Check if equality on the right is required. Try several
odd cycles on one graph. Determine exactly what membership
in $C$ means. For a fast calculation derive a way to
count $W_h$ from the middle vertex or middle link using
ordinary shortest paths and the two parities at each
site. Check against the direct doubled graph for every
source and every valid assignment up to flips through
five sites. Hold out size six and special fixtures.

### Delivery and replication

At each observation with an intact sign launch the two
[passive probes](loop_read.md) freshly at every site.
Evaluate return separately for every original sender
at the first quadrupling after that observation, including
handoff and coalescence, with the same sign. Use simultaneous
bit sets to run many observers. No messages pass *between*
probes. If the assignment is lost, count every receipt
in that window as failed. Report losses. Use the previous
512-change detector cap and eight times each crossing
target since detection. Require all crossings.

1. On separate validation histories require CPU and
   both GPUs to match on every source's $L_h,W_h$,
   distances to $C$ and delivery flags. Require an
   independent direct replay of flags including both
   positive and negative controls. Confirm that changing
   the traversal order preserves the observations.
   Stop on any count overflow or mismatch.
2. Use IDs 3588–3591 for checks through delay 64.
   Test full sizes on IDs 3592–3593. Use the benchmark
   to freeze production counts starting at 136000 with
   two consecutive groups. Split independent worlds
   across cards. Use one observation per world for
   uncertainty, even when testing every site. Report
   coverage by observation. No replanted sign after loss.
3. Compare delays 4 and 256 among assignments alive at
   both launches. Predict rising mean $g$, decreasing
   fraction $|C|/n$, increasing absolute $|C|$, and over
   50% of $C$ at the last launch born after detection.
   Test whether at least half the sites of a typical
   world attain the upper distance bound, using the
   mean fraction within each world. Test this at 256.
4. At delay four predict a broadcast advantage of $C$
   over its complement, and broadcast over selected
   within $C$. By delay 256 predict fewer than 1% of
   all observers receive by broadcast in the subsequent
   quadrupling. Ask whether **any** broadcast receipt
   remains possible in typical finite trials then.
   Forecast over half the worlds with at least one.
   Use all live launches for delivery means, including
   failures on subsequent loss. Compare the complement
   only when nonempty. Require each numerical prediction
   by three standard errors in both groups, at least
   80% of worlds eligible for each, and preserve failures.
   Zero receipts can only give a finite sample limit.

### Additional exact question before inspection

At $h$ remove every shortest walk that comes back along
its initial link. Predict the remaining count is

$$
J_h=W_h-\sum_{u\sim h:\ L_u+2=L_h}W_u\ge0.
$$

Test whether some sites have both types of shortest
walk. Try to reconstruct the counts from the remaining
values and distances. Include the ear of a triangle
attached to one link of an odd square, a pair of cycles
of different sizes, a long stem and many parallel paths
in the reserved set. These are static questions.

## Middle of a shortest return

For one source, compute ordinary shortest distances
$d_v$ and numbers $p_v,q_v$ of shortest paths with
even and odd sum. Propagate the two counts along
links from one depth to the next, exchanging them
on a marked link. There is one empty even path at
the root. Check two kinds of meeting at each depth $j$.

- At a vertex with $d_v=j$ count $2p_vq_v$ directed
  returns of length $2j$.
- On a **directed** link $uv$ whose endpoints both
  have depth $j$, count $p_u q_v+q_u p_v$ when
  unmarked, $p_u p_v+q_u q_v$ when marked. The
  resulting length is $2j+1$.

The first length with positive total gives $L_h$.
Its total gives $W_h$. Each construction joins two
actual paths, reversing the second. Any odd return at
a least length has shortest base paths on both sides
of its middle. Otherwise shorten one half to its middle
endpoint. If the parity is unchanged this shortens the
odd return. If it changes, the shortened path and
the old half alone give an even shorter odd return.
Each walk has exactly one middle of the indicated
kind. This identifies the count at the minimum. The
formula at later lengths can omit nonshortest pieces.

### Reading the distance field

The [cycle formula](return_length.md#cycles-tails-and-one-marked-link)
implies that $g$ is the least length of an odd simple
cycle. The set $C$ is exactly the union of all such
minimum cycles. Walking to one and back proves the
upper bound. It can be strict. Add an ear to an odd
square by joining a fifth site to the ends of one
unmarked link. Give just one other link the one.
The fifth site can go around the outside in five
steps. The bound from $C$ is six. The enumeration
through five sites gave 60 strict inequalities.

For finite returns at adjacent sites the two lengths
can differ by at most two. A shortest walk from $h$
starting and ending via $u$ leaves a shortest odd
return from $u$ when the outer two links are removed.
Any shortcut there would shorten the original walk.
Conversely if $L_h=L_u+2$ then every shortest return
from $u$ can be prefixed and suffixed by the link to
$h$. This is a bijection for that choice of $u$.
The residual $J_h$ counts exactly the other walks.

Repeatedly stripping the outer links gives a unique
path of drops by two, ending with a walk counted by
some $J_v$. This path must itself be shortest. If
$d(h,v)$ denotes ordinary distance and $P(h,v)$ the
number of shortest paths, then

$$
L_h=\min_{v:\ J_v>0}(2d(h,v)+L_v),\qquad
W_h=\sum_{v:\ 2d(h,v)+L_v=L_h}P(h,v)J_v .
$$

Indeed every shortest path to such a $v$ drops by two
at each step by the adjacent bound, and reversing the
stripping procedure gives a distinct shortest walk.
A site with $J_v>0$ need not have a simple odd cycle
through it. The two approaches can part and later
rejoin before reaching a cycle.

### Small checks

[Independent enumeration](check_observer_map.py) compares
against shortest paths in the graph of sites and
parities and against simple cycles. Every length,
count and stripping identity passed through five sites.
Among 960 finite cases at five, 120 had odd length,
60 lost walks to stripping, and none had both types.
Add a square and hexagon meeting at one site as a
positive control. At a neighbor of the meeting site
on the hexagon both circuits cost six if both are odd.

### Reserved checks and production choice

All 256,164 rooted queries on six sites passed. Of
95,940 finite queries, 77,220 attained the minimum,
16,560 gave odd lengths, 10,800 missed the upper
bound, 8,280 allowed stripping and **1,800** had
both types. The ear, two cycles, mixed lengths, stem
and parallel paths passed as well.

[Simultaneous probes](parallel_probes.hpp) pack each
source into a different bit with separate words for
each sign and transmission rule. The bits move through
the actual events. Handoffs follow the erasure forest.
For launches through 300 sites replay all sources with
the earlier scalar detector. Above this use the old
record and eight independent sites sampled without
replacement (key 81, history ID, launch size). Check
every change at the affected surviving sites. The
[cycle controls](test_parallel_probes.cpp) passed
across word boundaries with five double receipts and
315 double misses.

The [CUDA version](observer_map.cu) checks overflow
in each unsigned 64-bit sum and product. It uses one
thread block per root, with an atomic queue for each
layer. The CPU comparison uses a parity lift and
reversed neighbor order. Files for 3588–3591 were
byte identical across all three runs (22,015 sites).
Times were 1.62 s on CPU, 0.53 on the RTX 3090 and
0.45 on the RTX 4090. The separate full-size test
matched again (44,330 sites). Times were 20.37,
1.89 and 1.54 s respectively. Both checks included
success and failure of both kinds of delivery.

Freeze 512 histories per group, 136000–136511 and
136512–137023. Use five host workers per card. Report
the [paired contrasts](analyze_observer_map.py)
in the predicted direction. For an all-zero sample
of worlds with a receipt, quote a one-sided 95%
binomial upper bound assuming independent worlds.
Give no precision claim from a zero standard error.
All static and delivery means are over live launches.

## Results

**Only five of 978 worlds with a surviving sign at 256
had even one reader** during the following quadrupling.
The least possible static return length had increased
to about 17 links, and the original record was still
within three links of this minimum on average. Moving
the detector could sometimes help, but the much larger
problem in these trials was the lack of a timely
response anywhere.

![Survival remains near 95% as the chance of anyone reading drops from about 65% to below 1%. Even the shortest available odd circuit length rises from 4 to about 17.](observer_map.png)

Here and below the two group names are their first IDs.
Age means the launch size relative to detection. Live
counts eligibility at launch and at receipt. Sites
counts launches. Readers counts successful broadcasts
on those sites, Worlds counts the worlds with at least
one, and Home counts successes at the carried record.

| Group | Age | Live | Sites | Readers | Worlds | Home |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 136000 | 1 | 512 → 485 | 33,282 | 1,697 | 329 | 204 |
| | 4 | 485 → 485 | 126,060 | 1,064 | 248 | 80 |
| | 16 | 485 → 485 | 504,240 | 297 | 93 | 19 |
| | 64 | 485 → 485 | 2,016,960 | 47 | 17 | 1 |
| | 256 | 485 → 485 | 8,067,840 | 13 | 4 | 0 |
| 136512 | 1 | 512 → 495 | 33,243 | 1,938 | 334 | 210 |
| | 4 | 495 → 493 | 128,552 | 1,219 | 269 | 97 |
| | 16 | 493 → 493 | 512,096 | 321 | 101 | 16 |
| | 64 | 493 → 493 | 2,048,384 | 71 | 24 | 4 |
| | 256 | 493 → 493 | 8,193,536 | 7 | 1 | 0 |

### Predictions

Use ± one standard error across eligible worlds.
All nine checks exceeded 80% coverage. Seven passed
both times. Two failed in the opposite direction.

| Outcome | 136000 | 136512 |
| --- | ---: | ---: |
| Rise in minimum length, 4 to 256 | 11.45 ± .17 | 11.59 ± .17 |
| Increase in sites on minimum cycles | 19.25 ± .70 | 20.42 ± .77 |
| Drop in their share, percentage points | 2.82 ± .07 | 2.77 ± .06 |
| Their fraction born after detection at 256 | 95.21 ± .21% | 95.21 ± .20% |
| Sites attaining distance bound at 256, failed | 6.30 ± .39% | 6.40 ± .43% |
| Broadcast advantage inside vs outside at 4, points | 16.73 ± 1.12 | 18.25 ± 1.18 |
| Broadcast over selected inside at 4, points | 16.19 ± 1.11 | 17.58 ± 1.12 |
| Broadcast at 256, readers per million launches | 1.60 ± .97 | .84 ± .84 |
| Worlds with any receipt at 256, failed | .82 ± .41% | .20 ± .20% |

The inside group is $C$. At four its broadcast mean
was 17.19% and 18.76%, compared with .46% and .51%
outside. At 256 the mean sizes of $C$ were 26.99 and
28.05. Only .162% and .169% of the graph was on those
cycles. The mean shortest lengths from the record were
19.68 and 19.77, versus 44.65 and 44.55 from a uniform
site. All other sites need not take a round trip to
the **globally shortest** cycle. The severe failure
of distance-bound equality illustrates the effect.

The standard errors for rare readers should not be
used as symmetric confidence intervals. As an extra
check, invert the binomial probability of at most
the observed count at .05. The one-sided 95% upper
limits on a world with any receipt are 1.88% and
.96%, assuming independent eligible worlds. All 20
late positive probes and the five corresponding home
misses passed [separate scalar replay](replay_readers.cpp)
with new vertex flips (key 82, ID, source). Neither
group had a selected-link receipt at 256.

These results concern a finite deadline and this
particular transported sign. They leave open
eventual receipt and return on **other** circuits.
The [next test](../u002/parts.md) removes the chosen
sign entirely.

### Audit and reproduction

In the first batch an analysis check incorrectly
required at least 63 sites at detection. ID 136488
had 62 after first reaching 63 and then shrinking.
Its whole CPU replay matched. Fixed the **check**
to require arming before detection, parity and size
bounds. No history, outcome or deadline was replaced.
All 1,024 histories hit all targets. Using the distinct
streams and detector from [U-005a.23](loop_bit.md),
total changes, erasures and extra internal redraws
were 37,825,856 / 1,872,800 / 12,105,912 and
37,771,864 / 1,865,772 / 12,091,825. The RTX 3090
handled 205 then 208, the RTX 4090 307 then 304.
Joint simulation times were 65.85 and 64.11 s.

Code `554ee85` plus analysis check above. CUDA 12.0,
g++-12, Python 3.12.3 with double precision for
summaries and optional matplotlib 3.11.2 for the
plot. NAS `experiments/U-005a.26/`. From
`experiments/u005` use fresh output directories.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-005a.26
b=$w/bin; v=$w/validation
mkdir -p "$b" "$v"
python3 check_observer_map.py 6
g++-12 -std=c++17 -Wall -Wextra -Werror -O3 test_parallel_probes.cpp -o "$b/pack"
"$b/pack"
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra observer_map.cu -o "$b/observer_map"
for opts in '3588 3592 12' '3592 3594 14'; do
  for card in cpu 3090 4090; do
    out="$v/$opts-$card"
    mkdir "$out"
    if [ "$card" = cpu ]; then
      OMP_NUM_THREADS=4 "$b/observer_map" $opts "$out" cpu
    else
      uuid=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader | awk -F, -v c="$card" '$2 ~ c {print $1}')
      CUDA_VISIBLE_DEVICES=$uuid OMP_NUM_THREADS=4 "$b/observer_map" $opts "$out" gpu
      diff -rq "$v/$opts-cpu" "$out"
    fi
  done
done
for first in 136000 136512; do
  OMP_NUM_THREADS=5 bash ../u001/run_fair.sh "$b/observer_map" "$w/$first" "$first" 512 14
  python3 analyze_observer_map.py "$w/$first" "$first" 512
done
g++-12 -std=c++17 -O3 -Wall -Wextra -Werror -fopenmp replay_readers.cpp -o "$b/replay_readers"
for f in "$w"/136000/{136054,136197,136279,136429} "$w"/136512/136756; do
  awk -F, -v i="$(basename "$f")" '$1==256 && ($10 || $3){print i,$2,$6,$7,$10}' "$f/sites.csv"
done | "$b/replay_readers"
python3 plot_observer_map.py "$w" observer_map.png
~~~
