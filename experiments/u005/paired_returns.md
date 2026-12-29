# U-005a.25 · Matching readout opportunity and length

## Protocol after the overlap study and before histories

The [survey](return_length.md#measured-overlap) found
a distinct match in only 4% of worlds at delay 64.
Cover delays 4, 16 and 64 on the same streams. Check
whether the old deficit persists on these matched
subsets. Do not extend the results to sites with no
equal-length match.

At launch choose uniformly among uncovered incident
fresh links with finite return length equal to the old
length $L$ and **inequivalent** to the old sign. Sort
by opposite endpoint ID. Use `(80, ID, delay)`.
Each world contributes at most one comparison per
launch multiple. Reset all probe flags. Start both
probes from the same carrier and use identical handoff
choices. For a control, on validation histories also
follow an equivalent sign if present. Check that it
gives the same outcomes and is lost at the same event.
Compare an additional label, the sum modulo two of old
and fresh. All instruments are passive. The graph
search and matching procedure are external diagnostics.

### Windows

Each pair shares three deadlines.

1. The first quadrupling after the launch.
2. The fourth local interaction of the carried record
   since launch. Count a change in its immediate list
   of neighbors or an erasure requiring handoff. This
   includes being a shared site and receiving a restored
   link. This clock has an activity-dependent rate.
3. The first tick of the [one-vote calibrated watch](distinct_contact.md).
   Before each change nominate the smallest-ID current
   neighbor and the second smallest as the extra neighbor
   or a blank when the first is alone. Count only a
   subdivision of the nominated link joining the nominated
   extra site or using that blank. This is a diagnostic
   tie rule. Nothing depends on a microscopic duration.

Continue each matched pair to eight times launch size,
record all missing readings separately and never replace
a lost pair. For the first two comparisons include pairs
with both assignments intact at the respective deadline
and the reading present. Also report a denominator
including all matches with missing and lost as failures.
The third comparison tests coverage at the calibrated
reading and is descriptive. Keep mean interaction counts
and receipt by arm. A receipt is a nonzero parity
difference at the same carrier by the deadline.

### Predictions

- In each group and at each delay require at least 800
  distinct matches, 500 intact measured pairs at each
  of the first two deadlines and at least 90% of the
  matched lengths above four at delay 64. Require
  every size crossing and every exact control.
- Test the conjecture that **length alone suffices to
  within five percentage points** on the broadcast
  response in both primary windows at all three delays.
  Let $p$ be the paired mean of fresh minus old indicators.
  Require $|p|+3\,\mathrm{SE}<.05$. Call a clear miss
  only if $|p|-3\,\mathrm{SE}>.05$. Everything between
  is inconclusive. This is an absolute tolerance,
  chosen before outcome data. A pass where almost no
  messages return says little about relative rates.
  Keep observations from the selected relay as controls.
- Check the subset with equal numbers of shortest routes
  at delay four with the same equivalence margin and at
  least 500 pairs. Predict more frequent receipt on the
  assignment with **more** shortest walks, for unequal
  counts at delay four and size quadrupling. Require the
  paired difference to exceed three errors. Inspect
  agreement as a function of shared shortest walks.
  Report rather than pool other delays.
- Validate and time on IDs 3396–3459. Reserve 3460–3587
  for a second control set. Production groups are
  70000–102767 and 102768–135535, 32,768 independent
  histories per group. Detect the first opportunity
  after 63 as before. At each size allow up to eight
  times that target in changes since placement. Graph
  keys and the 512-change detection cap are unchanged.
  If validation makes the run unaffordable record that
  before inspecting any production results.

### Checks before the reserved histories

[The driver](paired_returns.cpp) copies each matched
history at launch and advances the copy through the
eightfold cap. This leaves one main trajectory shared
by all three delays and avoids altering any draws.
For every individual signal the selected response
implies broadcast response. As long as both signs
survive, so does their sum. For either relay, exactly
one response among the three is impossible. A pair
of returning routes witnessing one of the signs also
witnesses one of the others, by addition modulo two.
The same reasoning applies to survival equations.
Each copied probe uses the old route rule, with no
flags retained from before the launch.

Let $A$ and $B$ be the sets of shortest odd walks when
the finite lengths agree. For their summed assignment
the shortest odd length $D$ is at least $L$ because
every shorter walk was even on both. If $D>L$, the
two sets coincide. Otherwise the number of shortest
walks for the sum is $|A|+|B|-2|A\cap B|$ since only
walks in exactly one set contribute. This count uses
oriented walks. Opposite directions come in pairs.
Thus the overlap is known without listing paths.

ID groups in the validation range are small timing
checks only. The first 64 cases took .285 s on eight
workers with controls, .199 s on four without.
Output files matched exactly. Validate every election
of the two nominated neighbors against sorting the
entire current list. Independently check changed
neighbors and handoff, one-vote clock hits and all
equivalent label controls through the entire window.
The [analysis](analyze_paired_returns.py) reports
paired standard errors across independent histories.
The descriptive three-error rule does not produce
a simultaneous confidence guarantee or resolve very
small differences near zero. Retain raw counts.
