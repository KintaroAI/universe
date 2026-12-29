# U-001g.15 · Are the duplicate choices visible in expansion?

## Protocol before sampling

Compare [complete choices](balanced_growth.md) to the
[parent-free rule](distinct_moves.md) from the identical
singleton. Draw the previous complete instruction, rejecting
half the copies of each doubled result before it takes effect.
Redraw the entire proposal after a rejection. Keep those
draws outside the count of changes. Both ways of arriving
at an identical outcome have the same acceptance probability.
Thus the discarded parent label, when ambiguous, is a fair
choice conditional on the immediate outcome. No past label
enters a later probability.

At 127 sites mark all live identities. Continue to 4,096,
16,384, 65,536, 262,144 and 1,048,576. Keep two observations.

- Use **only pairs of original identities still present**
  at the measured crossing. Divide their summed distance by
  their summed initial distance. Report the surviving fraction
  too. This avoids guessing a parent. It conditions on survival
  and changes the sample between crossings.
- As an explicit transport convention follow the drawn
  parent on removal, as in the complete control. Use all
  8,001 original pairs including coincidences. Also report
  distances among 256 current sites, independently of marks.
  Keep the [same radius test](scale.md#dimension).

### Checks and budgets

Use complete-choice keys, `(60, ID, 0/4/8)`, an independent
thinning draw `(60, ID, 16)` and the [earlier probe keys](balanced_growth.md).
Use integer rejection sampling and the cap of eight times
the final size in changes. Every graph must arrive with
at least two surviving marks. Keep any failures and withhold
a pass. Compare every duplicate test to grouped transitions
on small states. Require both GPUs to match the CPU on IDs
3060–3061 through 65,536. Compare the complete control with
an earlier validation history before production. Keep these
IDs out of the results.

For production use IDs 17000–17063, then 17064–17127. Use
one observation per graph or paired difference per ID and
report standard errors over IDs. Check each prediction in
both cohorts, counting a miss in either as failure. Keep
the original [95.17% prediction](starts.md) for both arms.

1. Expect the complete control to pass and the distinct arm
   to miss .9517 ± .0005 in realized fraction at the final
   crossing. For a pass require absolute error plus three
   errors of the mean inside the band. For a clear miss
   require absolute error minus three errors outside it.
   Compare the sign to the two conditional split probabilities
   on each *same* final graph, using the exact census.
2. Expect growth by either mark convention, using a final
   ratio above one by three errors. For each arm expect the
   difference in means between conventions to fit within
   5% of its inherited mean, including three errors of the
   within-graph contrast. Test the old inherited multiplier
   1.486 ± .03 for the last quadrupling and keep both
   outcomes. Compare inherited and current distances between
   dynamics using that same 5% test relative to complete.
3. Expect no qualifying three-radius interval and no common
   scale across separations. Test that the inherited ratio
   for adjacent sites exceeds that for sites initially 8–15
   hops apart by more than three errors on graphs with both
   bins. Require both bins in at least 90% of the graphs.
   No threshold here establishes asymptotic behavior.

## Results

**Counting each output once changed how often the graph split.
The long-range expansion test survived.** All 256 histories
reached 1,048,576 sites. The realized .9517 forecast passed
for complete choices and clearly missed in both distinct
cohorts. The last quadrupling passed the 1.486 test in all
four groups. Entries are graph means ± one standard error
over 64 IDs each. Old distance factors start at 127 sites.

| First ID | Sampling | Split fraction | Surviving pairs' factor | Inherited factor | Last multiplier | Current hops |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 17000 | Complete | .951701 ± .000029 | 12.843 ± .049 | 12.768 ± .049 | 1.4860 ± .0016 | 69.62 ± .47 |
| 17000 | Distinct | .950817 ± .000025 | 12.821 ± .062 | 12.755 ± .060 | 1.4841 ± .0014 | 67.55 ± .42 |
| 17064 | Complete | .951634 ± .000022 | 12.801 ± .060 | 12.710 ± .059 | 1.4880 ± .0014 | 69.47 ± .42 |
| 17064 | Distinct | .950821 ± .000028 | 12.844 ± .053 | 12.762 ± .053 | 1.4819 ± .0012 | 68.40 ± .48 |

At the final crossing about 95% of **individual** original
identities survived. Censoring produced slightly larger
factors in all four groups, within 1% after including three
errors. For inherited distance the between-rule 5% scores
were 1.78% and 2.11%. For current hops the scores were **5.78%**
and 4.17%, so a claim of agreement on that metric failed.
The paired differences were −2.06 ± .65 and −1.07 ± .61 hops.
The miss in one cohort establishes neither equivalence nor
a difference greater than 5%.

The contrast of initially adjacent and 8–15 hop separations
was positive on average in both rules. All graphs supplied
both bins. In confirmation the difference in multipliers was
14.39 ± .10 for complete and 15.26 ± .10 for distinct.
No radius qualified at any crossing.

### A direct comparison on the same graph

In confirmation, reevaluating a complete-sampling graph
with the distinct rule removed 8.783% of birth choices
but only 7.792% of death choices on average. This changed
the next-split probability by −.000499 ± .000002. On graphs
grown by distinct sampling the respective reductions were
8.605% and 5.442%, shifting that probability by
−.001567 ± .000002. Both have the direction of the realized
difference, which was −.000812 ± .000038. The change in
probability depends on which shapes the rule produced.

### Controls and reproduction

The [sampler](distinct.hpp) thins before committing a change
and checks the [local count](distinct_moves.md) separately.
[Direct grouping](test_distinct.cpp) covered 1,040 states,
64,259 distinct births and 7,152 deaths, with 70 returns
to one site. After refactoring the neighbor draw, all
earlier complete files matched the reference on ID 3000.
The [growth run](distinct_growth.cu) reproduced IDs 3060
and 3061 exactly on CPU and both GPUs in 2.90, .90 and
.76 seconds respectively. These IDs are outside production.
Use [the usual environment](fair.md#reproduction), with
[analysis](analyze_distinct.py) in float64 and the recorded
integer histories. From `experiments/u001` run

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-001g.15
b=$w/bin
v=$w/validation
mkdir -p "$b" "$v"/{cpu,3090,4090,reference}
g++-12 -std=c++17 -O3 -fopenmp -Wall -Wextra -Werror test_distinct.cpp -o "$b/test_distinct"
"$b/test_distinct"
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
  distinct_growth.cu -o "$b/distinct_growth"
OMP_NUM_THREADS=1 "$b/distinct_growth" 3000 3001 16 "$v/reference" cpu
for name in counts markers stats balls; do
  cmp "$v/reference/3000/complete/$name.csv" \
    "/data/universe/experiments/U-001g.09/validation/cpu/3000/uniform/$name.csv"
done
OMP_NUM_THREADS=2 "$b/distinct_growth" 3060 3062 16 "$v/cpu" cpu
for card in 3090 4090; do
  export CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
    awk -F, -v card="$card" '$2 ~ card {print $1}')
  OMP_NUM_THREADS=2 "$b/distinct_growth" 3060 3062 16 "$v/$card" gpu
  diff -rq "$v/cpu" "$v/$card"
done
for first in 17000 17064; do
  time bash run_fair.sh "$b/distinct_growth" "$w/$first" "$first" 64 20
  python3 analyze_distinct.py "$w/$first" "$first" 64 20
done
~~~

Code `ecf7ae4`. NAS `experiments/U-001g.15/`. Both cohorts
assigned 30 IDs to the RTX 3090 and 34 to the RTX 4090.
Wall times were 114.56 and 112.56 s before analysis. The
development shell ended with status 143 after producing the
device logs. All 64 completion markers and the exact assigned
ID set were present. The unchanged analysis ran separately
on those records, without replacing any graph.

| First ID | Rule | Changes | Internal redraws | Redraws for doubled births / deaths |
| --- | --- | ---: | ---: | ---: |
| 17000 | Complete | 74,284,534 | 15,182,508 | 0 / 0 |
| 17000 | Distinct | 74,430,294 | 23,754,606 | 6,660,736 / 210,764 |
| 17064 | Complete | 74,295,650 | 15,188,875 | 0 / 0 |
| 17064 | Distinct | 74,429,500 | 23,755,717 | 6,664,300 / 210,697 |
