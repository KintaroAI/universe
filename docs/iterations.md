# Timed research sessions

The command **iterate for the next 2 hours** invokes the
[standing instruction](../AGENTS.md#timed-iterations) in this repository.
One iteration means one timed session. It can include several experiments.
It runs once and leaves a specific next step for a future session.

## Start

1. Note the UTC start and deadline from the request. Include setup,
   verification and the final push in the two hours. Preserve the deadline
   across any context reset.
2. Run `python3 tools/iteration_usage.py start` once in the lead thread.
   Keep the timestamp for the final report. If readings are unavailable,
   continue with elapsed time, agent counts and experiment IDs.
3. Check Git status and read the [current step](../AGENTS.md#current-step),
   [latest log](../RESEARCH_LOG.md), [laws](../LAWS.md) and relevant
   [protocol](../RESEARCH_PLAN.md). Resume the recorded question. Preserve
   unrelated edits.

## Work within the quota budget

The lead directs the work, derives predictions, runs experiments and
integrates evidence. The default limit is **at most one subagent
total**, even if several experiments finish. The owner approved two
subagents in round two and three in round three. Give each agent one focused
assignment such as independently checking the strongest result against
a counterexample. Supply the assumptions and test, let it form its own
judgment, and request a concise report. No further delegation. If no
useful assignment or agent slot is available, perform the check locally.
Keep the same budget until the owner changes it after reviewing usage.

At the midpoint run `python3 tools/iteration_usage.py status` in the
lead thread. This reads the latest reported sample without replacing
the baseline or closing the run. Leave all usage numbers out of Git.
If a window has reset or a sample is stale, record that limitation in
the closing chat. No account percentage can establish a per-agent cost.

Use ordinary programs for parameter sweeps. Batch trials and summarize
results locally. Use both GPUs for suitable parallel work after checking
a small CPU reference. See the [compute notes](../AGENTS.md#running-experiments).
Avoid repeatedly reading long logs or polling busy workers.

As a rough allocation, spend 70% of research effort on the active question,
20% on criticism and simplification, and 10% on promising alternatives.
Adjust the balance to the evidence and time left.

## What we learned in round two

The [second iteration](second-iteration.md) used two bounded
assignments. The proof covered repeated returns to small
populations. The independent review supplied a graph with
negative distance drift despite positive count growth.
Both changed the interpretation of the simulation. Keep the
usual one-agent limit for future sessions pending review.

The registered [U-001g.04 comparison](../experiments/u001/fair.md)
and the separate 128-ID replication both completed. The
4090 handled 20 of 32 IDs per diffusion cohort and the 3090
handled 12. In the growth comparison the counts were 34 and
30 of 64. Benchmark each kernel before assigning work.

## What we learned in round three

The [third iteration](third-iteration.md) used four agents
including the lead. One independently grouped graph changes,
one proved the sharp counting bounds and one designed and
challenged the local observer. This division worked because
the same definition could be checked in three ways. Keep
the usual default until the owner specifies a budget.

For every observer distinguish information still present
in a final graph, information that could reach one site
over the actual history and comparisons pooled by an outside
archive. Require positive controls for rare outcomes, and
minimum coverage assertions before accepting a clean census.
Use the previous executable to verify unchanged columns when
adding a passive observer. In the loop searches the 4090
completed 147 and the 3090 completed 109 of 256 histories.

## What we learned in round four

The [fourth iteration](fourth-iteration.md) used
one bounded independent check of the signal bound.
It exposed the effect of erasures away from the
record. Restricting agent count still permitted
several linked questions and both GPUs. Keep the
default delegation budget.

For an evolving structure, record the first time
an outcome occurs and whether it is still present
at the endpoint. Also record the number of different
places and routes that could realize it. A change
in tracking policy can alter apparent survival by
tens of percentage points on identical histories.
Use replay from earlier software and slow checks
on rare successes. Check analytic denominators
before treating counts of possible events as
probabilities. On large NAS batches measure file
verification separately from the device kernels.

## Before the next sweep

Start from [the active test](../AGENTS.md#current-step).
Try the smallest counterexample before opening a new sweep.

1. Recheck [the formal statements](../verification/README.md).
   Use `python3 tools/verify.py --without paired-moves` when
   revising choice weights. Ask the reviewer to try to break
   the most consequential claim. Keep the confirmation results
   hidden until code, parameters and predictions are frozen.
2. Benchmark CPU and GPU work with separate validation IDs before
   estimating the affordable sweep. Record wall times, card, completed
   IDs, attempted and accepted counts, and any cap. Retain paired
   seeds across arms. Use a shared queue for heterogeneous workers
   when practical. In the pilot's diffusion batches the RTX 4090
   completed 40 independent IDs and the RTX 3090 completed 24. The
   [existing driver](../experiments/u001/run_diffusion.sh) shows how
   to assign work dynamically and verify completion. This division
   of work is specific to that kernel.
3. Complete the registered cohorts before widening the search.
   If extra precision matters, freeze a separate replication.
   Doubling the independent sample size reduces the standard
   error of a pooled mean by about 29% at equal variance. Show
   the original decision separately. Extra runs cannot turn
   an earlier failed decision into a pass retroactively.
4. While graphs run, verify one relevant implication or attack the
   most consequential assumption. Work from concise trial summaries
   and the current step. Reserve time for reproducing the decision
   and documenting the next unresolved test.

## What we learned in round five

The [inverse study](fifth-iteration.md) compared explicit assumptions
against observations before trying to generate a source. Keep both
the original threshold and the result when a later statistic works
better. For field measurements record fluctuations as well as means.
Check the conservation rule against the evolution grid before running
a large sweep.

## Advance and checkpoint

Follow the [research cycle](../RESEARCH_PLAN.md#how-an-attempt-advances-the-project)
one question at a time. Record predictions before running, preserve failures
and inconclusive results, and distinguish unexpected observations from
confirmed laws. Save large results, binaries and image collections on
the [NAS](../AGENTS.md#data-storage). Record the output path, generator
and reproduction command with each result. Update the log and current
step at each decision. Commit and push verified source, summaries and
selected figures embedded in Markdown so an interrupted session can
resume. Continue while the evidence and remaining time permit.

Reserve interruptions for significant discoveries or decisions requiring
the owner's scientific judgment. Handle routine failures autonomously.
If a question is blocked, work on an independent check or a simpler case.

## Finish

Allow time to finish or checkpoint jobs, collect the review, rerun relevant
checks, and leave one actionable next test. Run
`.venv/bin/python tools/verify.py --replay`, including the graph controls.
Run `bash tools/check_simulations.sh` and the [unit tests](../verification/README.md#run-the-checks).
Allow several minutes for the push and continuous integration.
Verify the pushed commit against `origin/master`. In the same
lead thread run `python3 tools/iteration_usage.py finish`
once, close to the end of the session. Include these details in the
closing chat response.

- Actual elapsed time, attempt IDs, results, failures and remaining uncertainty.
- Commit, next test, subagents used, and whether either GPU was useful.
- Observed quota change per available window, sample interval and lead
  token delta if available. Separate cached input, uncached input and
  output where available. Include any reason the comparison is incomplete.

The [usage helper](../tools/iteration_usage.py) reads the current local
Codex thread's usage events. It saves counter snapshots under the local
Git directory in `universe-usage/`. Keep personal usage data out of commits.
A sample is the most recent reported reading, so the interval may miss
setup or the closing response. Compare the sample times with the run times.

A change from 20% used to 23% used is **3 percentage points** of that
account window. Other sessions can affect the same window. Rounding can
hide a small change. Keep windows separate and report missing, stale or
reset readings as unavailable. The lead thread's token count cannot
establish an exact account charge or a per-agent cost.
