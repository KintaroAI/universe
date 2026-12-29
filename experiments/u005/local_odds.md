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
