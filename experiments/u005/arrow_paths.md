# U-005a.15 · Can the arrows carry signals in both directions?

## Protocol before trials

[Storing a local orientation](orientation.md) guarantees two
outgoing links per site. Suppose an observer could send a
message only along those arrows. On a **frozen** graph allow
unlimited hops. Two sites could then exchange signals exactly
when they lie in the same strongly connected component.
This is a topology test. A time-dependent world and the
earlier message relay require separate measurements.

1. Predict that pure splitting from the five-site seed keeps
   every pair mutually reachable. Try to destroy the property
   with two directed splits and one directed inverse. The
   first child has one incoming and two outgoing links.
   Transfer its incoming link and share its other neighbor
   across the original gap. If a second inverse is legal,
   it could remove its last incoming link. Verify every
   directed transition. Check the smallest peak needed.
2. Run independent mixed and pure histories from the regular
   five-site seed. Use IDs 7600–7631 and 7632–7663, same
   graph keys, cap and sizes as [the orientation test](orientation.md).
   For pure histories use the [split-only draw](flux.md).
   Audit the directed links at each crossing. Cross-check
   component membership against explicit reachability from
   every site at 127 in every graph. A cap or mismatch prevents
   a pass.
3. At a million sites estimate the exact fraction of distinct
   ordered pairs with mutual reachability, giving each graph
   equal weight. Predict every mixed history has some lost
   pairs. Test whether even after excluding degree-two sites
   some pairs still fail in every graph. Require no failures
   of any kind under pure splitting. Measure the fraction of
   all sites of degree two, the largest component and both
   fractions of affected pairs, with one graph standard error.
   If the result is restricted to small defects, quantify it
   before discarding or adding a propagation mechanism.

## Exact result

**Splits preserve mutual reachability.** Replace each use of
the transferred arrow in an old route by its two-step path
through the new site. Every old vertex can reach that site
via the tail and can be reached from it via the head. This
argument needs an initially strongly connected graph.

**An inverse can break it.** Label the regular seed from 0 to
4 as in [the orientation test](orientation.md). Write each
split as (parent, transferred neighbor, shared neighbor).

1. Split (0, 1, 2). Site 5 receives $0\to5$ and points to
   1 and 2.
2. Split (5, 0, 1). The route is now $0\to6\to5$ with
   $6\to1$ as well.
3. Let 1 absorb 6, sharing 5. This restores $0\to1$ and
   erases the only arrow into 5. The resulting graph is the
   original seed plus $5\to1,5\to2$. Its reverse split is
   (1, 0, 5).

[Re-expansion](check_arrow_paths.py) verifies the witness.
A peak of seven is minimal. There must be $2n$ distinct links,
which requires $n\ge5$. A sink component of size $s$ must
hold $2s$ links internally, so $s\ge5$ too. Every five-site
state is therefore strongly connected. With a ceiling of
six, every arrival at six would be by a split from five.

## Measured loss

For component sizes $s_i$, the fraction of distinct ordered
pairs with paths both ways is $\sum_i s_i(s_i-1)/(n(n-1))$.
Sites of degree two have zero incoming arrows, hence form
singleton components. To exclude those sites from the **pair
sample**, change only the denominator to $(n-z)(n-z-1)$ for
$z$ such sites. They cannot lie inside a directed path either.

Every one of the 64 mixed histories failed full mutual
reachability at every crossing from 4,096 on, even after
excluding those endpoints. At 127 the two failure counts
were 15 and 7 in development, 11 and 8 in confirmation.
All 64 split-only controls retained all pairs at every size.
These are graph means ± one graph standard error at 1,048,576.

| First ID | Zero incoming | Largest component | Lost pairs | Lost among positive indegrees |
| --- | ---: | ---: | ---: | ---: |
| 7600 | .27215% ± .00071% | 99.3472% ± .0032% | 1.3013% ± .0063% | .7619% ± .0060% |
| 7632 | .27175% ± .00087% | 99.3449% ± .0027% | 1.3059% ± .0054% | .7673% ± .0044% |

Most pairs remain connected. The small loss matters for a
claim of universal communication, even before assigning a
travel time. An evolving graph may restore access or prevent
the use of an existing route. The earlier [relay](size_echo.md)
did not use these arrows.

## Reproduction

[CPU code](arrow_paths.cpp) shares the [orientation update](orientation.hpp)
and [split-only draw](pure.hpp) with the earlier tests.
Two iterative depth-first traversals cover the graph and
its transpose. Every ordered pair at 127 was cross-checked
by a direct search, in both arms of all 64 trials. IDs
3050–3051 were reserved for validation to 65,536. The
previous orientation CPU records reproduced exactly after
the code extraction. Use the [toolchain](../u001/fair.md#reproduction)
in `experiments/u005` with assertions enabled. The [analysis](analyze_arrow_paths.py)
uses float64 for summaries of 64-bit integer records.

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-005a.15
mkdir -p "$w"/{bin,validation}
python3 check_arrow_paths.py
g++-12 -std=c++17 -O3 -fopenmp -Wall -Wextra arrow_paths.cpp -o "$w/bin/arrow_paths"
OMP_NUM_THREADS=2 "$w/bin/arrow_paths" 3050 3052 16 > "$w/validation/cpu.csv"
python3 analyze_arrow_paths.py "$w/validation/cpu.csv" 3050 2 16
for first in 7600 7632; do
  time OMP_NUM_THREADS=32 "$w/bin/arrow_paths" "$first" "$((first+32))" 20 > "$w/$first.csv"
  python3 analyze_arrow_paths.py "$w/$first.csv" "$first" 32 20
done
~~~

Frozen code `7d1442e`. CPU wall times were 15.85 and 16.09 s
before analysis. Mixed cohorts used 36,393,960 / 36,391,448
legal moves and 7,882,411 / 7,886,909 redraws. Each control
cohort used 33,554,272 splits. All histories reached the cap
on size within the action budget. NAS `experiments/U-005a.15/`.
