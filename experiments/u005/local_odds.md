# U-005a.18 · Can one site tell which changes count twice?

## Protocol before trials

Growth with [one vote per adjacency](../u001/distinct_growth.md)
and with [one vote per instruction](../u001/balanced_growth.md)
can look similar at a million sites. Look for a difference
that a local observer can count without knowing global size,
an event rate, the acting parent or a distance. Keep the
[contact experiment](distinct_contact.md) separate from this test.

### Observation and predictions

Fix a center $v$ with three neighbors and exactly one link
among them, say $xy$, with the third neighbor $z$ separate.
Either of the two contacts to $x,y$ can qualify. Describe a
test of $vx$. Recheck eligibility immediately before each
change. If $x$ is replaced by one neighbor $w$, the observer
can inspect which of $y,z$ is linked to $w$. Stop at the
first qualifying replacement and record one bit.

1. **Recognized transfers.** Require a birth and $w$ linked
   to exactly one of $y,z$. Predict that $y$, the common
   option, wins with probability $2/3$ under complete sampling
   and $1/2$ under distinct sampling. Test whether these
   probabilities survive selection of the first qualifying
   change, including if a signal never occurs by the deadline.
2. **Local degree test.** Drop knowledge of births. Instead
   require the departing neighbor's degree to be at least four
   before the change. Expect exactly the same odds. Show that
   replacing that neighbor by a merger is now impossible.
   Check against an independent direct test using the global
   event record on every trial. This extra observation is the
   neighbor's reported degree, with no need to see its other
   neighbors. Keep the same test on $vy$ with roles exchanged.
3. **No degree or birth observation.** Accept either local
   outcome. Test whether a merger can imitate each of these
   records on five sites. Even one such example refutes the
   inference that an observed replacement was a birth. Keep
   the frequency of false classifications. A mean near the
   predicted odds would not establish exact identification.

For the five-site check use links $01,02,03,12,14$ with
either $24$ or $34$. Let 0 absorb 1 and compare to a split
at 0 transferring 1. Reconstruct both outcomes. Independently
enumerate all possible center and replacement choices on
graphs up to five sites, with no fitted values. Require the
numerator ratio on every eligible local comparison, including
the restricted one when active. A mismatch stops interpretation.

### Population histories

Use the [same growth code and keys](../u001/distinct_growth.md),
start from one and select one center uniformly among eligible
degree-three centers at 127 using `(68, ID, 0)`. This is a
prepared detector placed in a freely grown world. Each detector
waits while the center is ineligible. Count no signal if the
initial sample is empty, the center is erased or size 16,384
is reached first. Include signals on the last step. Use the
earlier cap of eight times the final size, continuing the
graph for the ledger even after a signal. Record nonarrivals.
Use excluded IDs 3062–3065 for validation.

Run 4,096 independent histories per arm in development
(IDs 19000–23095) and again in confirmation (23096–27191).
Pair seeds by ID but never require a response in the other
arm to include a graph. Count one bit per responding graph
per test. Show censored counts and any failed cap. Use
the exact conditional binomial standard error
$\sqrt{p(1-p)/R}$ for $R$ responses under each hypothesis.
For both tests 1 and 2, in both cohorts and arms, require
at least 256 responses, agreement with the generating rule
within four of its errors, and disagreement with the other
rule by more than four of its errors. No reuse of new
responders after censoring and no change in threshold. The
test concerns repeated independent observers. One bit from
one world cannot determine a law.

### Coverage correction before history trials

A coverage assertion failed in the initial exact test. There
are **no** eligible degree-four departing neighbors through five
sites. Such a neighbor already touches the center and one of
the other two neighbors, cannot touch the remaining one and
needs two sites outside this four-site set. Keep the first
five-site tests and require zero degree-filtered roles there.
Extend the same direct-output check to every six-site input
and require positive coverage. Do not change the local rule
or response thresholds. The earlier six-site census concerned
the total number of graph changes.

## Derivation

**The same local observation distinguishes the two rules.**
A birth replacing $x$ at the center must subdivide $vx$.
Exactly two outcomes pass. Choosing $y$ uses a common
neighbor. Both $v$ and $x$ could initiate it. Choosing $z$
is possible only from $v$. Other third sites qualify for
neither. Thus the odds of the common option against the
private one are $2:1$ under complete instructions and $1:1$
under distinct outputs. This also applies to the other
contact $vy$. The two transfers remove different links.

To drop knowledge of births, require that the departing
neighbor had degree at least four. Only erasing a contact's
endpoint could remove it in a merger. The center must persist
and a neighbor of that degree cannot be erased. Thus the
restricted observations have the same odds. The detector
needs a one-bit degree report from each candidate neighbor.
It observes only changes of its own neighborhood.

Let $p$ be the predicted probability. In every history still
waiting, the conditional probability of a common response on
the next change is $p$ times the probability of any response.
This includes changes with no eligible contact. Multiply by
the indicator that the detector is still waiting, take the
expectation and sum to the deadline. First responses are
disjoint, hence $\Pr(\text{common first})=p\Pr(\text{response})$.
Censoring may depend on the past. Never select on a later result.

**A change of neighbors alone is ambiguous.** In the five-site
examples both the birth and merger leave 0 with neighbors
2, 3 and one newly visible identity. The latter links only
to 2 or only to 3 among those old neighbors. Either apparent
bit can be a merger.

## Confirmation

[Exhaustive testing](check_local_odds.py) covered 27,476
labeled graphs, 41,184 ordered tests and 11,520 eligible
high-degree cases. All exact weight checks passed. The
unfiltered test admitted 5,160 imitations of each bit.

Each row starts with 4,096 independent graphs. All had a
center at placement. Report common bits divided by responses.
Censored includes erasures before any response. Errors use
the generating probability and the number of responses.
The last column is the absolute discrepancy in standard
errors under the *other* rule.

| First ID | Rule | Observation | Common / responses | Censored | Erased before response | Fraction ± SE | Other |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 19000 | Complete | Birth | 590 / 893 | 3,203 | 327 | .661 ± .016 | 9.60 |
| 19000 | Distinct | Birth | 335 / 659 | 3,437 | 341 | .508 ± .019 | 8.62 |
| 19000 | Complete | Degree | 477 / 731 | 3,365 | 348 | .653 ± .017 | 8.25 |
| 19000 | Distinct | Degree | 270 / 536 | 3,560 | 363 | .504 ± .022 | 8.00 |
| 23096 | Complete | Birth | 552 / 826 | 3,270 | 324 | .668 ± .016 | 9.67 |
| 23096 | Distinct | Birth | 371 / 732 | 3,364 | 332 | .507 ± .018 | 9.17 |
| 23096 | Complete | Degree | 443 / 665 | 3,431 | 338 | .666 ± .018 | 8.57 |
| 23096 | Distinct | Degree | 290 / 593 | 3,503 | 350 | .489 ± .021 | 9.18 |

Both tests passed in both cohorts. Without either the
degree report or the birth observation, 32 of 913 and 18
of 675 responses were mergers in development, 27 of 847
and 22 of 753 in confirmation. The observed overall fractions
were still close. The sign of a bit does not reveal whether
its interpretation was correct.

## Reproduction

[The local view](local_odds.cpp) and the direct event test
agreed at every measured step. In the four excluded validation
IDs no eligible birth response occurred. The exact small
graph controls and direct comparisons on all production
histories therefore matter here. [The analysis](analyze_local_odds.py)
uses integers for counts and float64 for tests. From
`experiments/u005` with the [same compiler](../u001/fair.md#reproduction)
run

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-005a.18
mkdir -p "$w"/{bin,validation}
python3 check_local_odds.py
g++-12 -std=c++17 -O3 -fopenmp -Wall -Wextra -Werror local_odds.cpp -o "$w/bin/local_odds"
OMP_NUM_THREADS=4 "$w/bin/local_odds" 3062 3066 > "$w/validation/test.csv"
for first in 19000 23096; do
  time OMP_NUM_THREADS=40 "$w/bin/local_odds" "$first" "$((first+4096))" > "$w/$first.csv"
  python3 analyze_local_odds.py "$w/$first.csv" "$first" 4096
done
~~~

CPU times 4.54 and 4.04 s before analysis. Frozen code
`1918424`. All histories reached the target. The complete
arm took 74,390,856 and 74,386,108 changes with 15,290,273
and 15,300,072 redraws. Distinct took 74,545,880 and
74,538,118 changes with 23,979,053 and 23,977,032 redraws.
NAS `experiments/U-005a.18/`.
