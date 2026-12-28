# U-001c.01 · Can a hop counter distinguish known dimensions?

**Yes on the specified controls.** All 294 integer ball counts agreed with
the independent formula. Every one of the 18 slopes landed within 0.20
of the intended dimension. The largest discrepancy was 0.1474 on the
three-dimensional grid at radius eight. The fully connected graph had
insufficient range at all six probe settings.

## How to reproduce

Use Python 3.8+ from the repository root. The two CSV files contain every
tested integer count, the exact prediction, the selected slopes and the
verdicts. The program opens fresh files to preserve previous results.
The original files live under `experiments/U-001c.01/` on the project NAS.

~~~sh
out=$(mktemp -d)
python3 -m unittest discover -s experiments/u001 -p test_dimension.py
python3 experiments/u001/dimension.py 80 "$out/side80.csv"
python3 experiments/u001/dimension.py 160 "$out/side160.csv"
~~~

The [protocol](../../RESEARCH_PLAN.md#u-001c-validate-a-dimension-measurement)
predates the runs. We froze the [estimator](dimension.py) at `c5d36cd`
after side 80 and ran side 160 unchanged. Each periodic grid uses the
origin with all coordinates zero. By translation symmetry any other
origin yields identical counts. These controls have no random seeds
or fitting parameters.

## Measurements

$B(r)$ counts distinct vertices within $r$ hops. The estimator sees only
adjacency and a starting vertex. It looks one shell past $2r$ to detect
a saturated ball and otherwise returns $\log_2[B(2r)/B(r)]$.
The last column is the known dimension used for comparison.

| Side | Radius | B(r) | B(2r) | Measured | Known |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 80 | 8 | 17 | 33 | 0.9569 | 1 |
| 80 | 12 | 25 | 49 | 0.9709 | 1 |
| 80 | 16 | 33 | 65 | 0.9780 | 1 |
| 80 | 8 | 145 | 545 | 1.9102 | 2 |
| 80 | 12 | 313 | 1201 | 1.9400 | 2 |
| 80 | 16 | 545 | 2113 | 1.9550 | 2 |
| 80 | 8 | 833 | 6017 | 2.8527 | 3 |
| 80 | 12 | 2625 | 19649 | 2.9041 | 3 |
| 80 | 16 | 6017 | 45825 | 2.9290 | 3 |
| 160 | 16 | 33 | 65 | 0.9780 | 1 |
| 160 | 24 | 49 | 97 | 0.9852 | 1 |
| 160 | 32 | 65 | 129 | 0.9889 | 1 |
| 160 | 16 | 545 | 2113 | 1.9550 | 2 |
| 160 | 24 | 1201 | 4705 | 1.9700 | 2 |
| 160 | 32 | 2113 | 8321 | 1.9775 | 2 |
| 160 | 16 | 6017 | 45825 | 2.9290 | 3 |
| 160 | 24 | 19649 | 152193 | 2.9534 | 3 |
| 160 | 32 | 45825 | 357889 | 2.9653 | 3 |

The 64-node complete graph reaches 64 at radius one. Returning a slope
of zero there would confuse a finite-size cutoff with a dimension.

## What the control permits

The exact counts have lower powers of $r$ as well as the leading term.
For instance a line has $B(r)=2r+1$, so even its slope is below one at
finite $r$. The errors here come from measuring a finite range. On an
unknown graph a single slope could also reflect branching, bottlenecks
or the approach to saturation. Check the distribution over origins and
the change across scales and system sizes. U-001d can now use the
instrument to compare measured geometries.
